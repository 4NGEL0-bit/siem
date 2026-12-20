#!/usr/bin/env bash
# Installs the Wazuh manager on the second node (the lab used a Debian WSL2 node). Run as root.
set -euo pipefail

[[ ${EUID} -eq 0 ]] || { echo "Run as root." >&2; exit 1; }
AGENT_NAME="${AGENT_NAME:-dvwa-target}"
AGENT_IP="${AGENT_IP:-172.17.0.2}"

apt-get update
apt-get install -y curl gnupg apt-transport-https
curl -fsSL https://packages.wazuh.com/key/GPG-KEY-WAZUH \
  | gpg --dearmor -o /usr/share/keyrings/wazuh.gpg
echo "deb [signed-by=/usr/share/keyrings/wazuh.gpg] https://packages.wazuh.com/4.x/apt/ stable main" \
  > /etc/apt/sources.list.d/wazuh.list
apt-get update
apt-get install -y wazuh-manager
systemctl enable --now wazuh-manager

# Register the target as an agent (the lab registered agent 001, dvwa-target).
/var/ossec/bin/manage_agents -a "${AGENT_IP}" -n "${AGENT_NAME}"
/var/ossec/bin/agent_control -l
echo "Manager listening on 1514/tcp (events) and 1515/tcp (enrolment)."
