#!/usr/bin/env bash
# Installs the SIEM node: Elasticsearch, Kibana and Filebeat 8.x plus Suricata.
# Debian-based Linux (the lab used a Kali WSL2 node). Run as root.
set -euo pipefail

[[ ${EUID} -eq 0 ]] || { echo "Run as root." >&2; exit 1; }
REPO_CFG="$(cd "$(dirname "${BASH_SOURCE[0]}")/../config" && pwd)"
IFACE="${IFACE:-docker0}"   # interface that carries traffic to the target

echo "[1/6] Packages"
apt-get update
apt-get install -y apt-transport-https ca-certificates curl gnupg openssl suricata
curl -fsSL https://artifacts.elastic.co/GPG-KEY-elasticsearch \
  | gpg --dearmor -o /usr/share/keyrings/elastic-archive-keyring.gpg
echo "deb [signed-by=/usr/share/keyrings/elastic-archive-keyring.gpg] https://artifacts.elastic.co/packages/8.x/apt stable main" \
  > /etc/apt/sources.list.d/elastic-8.x.list
apt-get update
apt-get install -y elasticsearch kibana filebeat

echo "[2/6] Elasticsearch (security is enabled by the package auto-configuration)"
systemctl enable --now elasticsearch
echo "Choose the elastic and kibana_system passwords. Keep them in a password manager."
/usr/share/elasticsearch/bin/elasticsearch-reset-password -u elastic -i
/usr/share/elasticsearch/bin/elasticsearch-reset-password -u kibana_system -i

echo "[3/6] Kibana: config from the repo, secrets in the keystore"
install -m 0660 -o root -g kibana "${REPO_CFG}/kibana/kibana.yml" /etc/kibana/kibana.yml
[[ -f /etc/kibana/kibana.keystore ]] || /usr/share/kibana/bin/kibana-keystore create
echo "Enter the kibana_system password:"
/usr/share/kibana/bin/kibana-keystore add elasticsearch.password --force
openssl rand -hex 32 | /usr/share/kibana/bin/kibana-keystore add xpack.encryptedSavedObjects.encryptionKey --stdin --force
systemctl enable --now kibana

echo "[4/6] Suricata: ET Open plus the lab signatures"
suricata-update
install -m 0644 "${REPO_CFG}/suricata/local.rules" /var/lib/suricata/rules/local.rules
if ! grep -qE '^\s*-\s*local\.rules' /etc/suricata/suricata.yaml; then
  echo "Add 'local.rules' under rule-files in /etc/suricata/suricata.yaml (see config/suricata/suricata-excerpt.yaml)." >&2
fi
echo "Set af-packet interface to ${IFACE} and HOME_NET to the target network in /etc/suricata/suricata.yaml."
suricata -T -c /etc/suricata/suricata.yaml

echo "[5/6] Filebeat: config from the repo, password in the keystore"
install -m 0600 "${REPO_CFG}/filebeat/filebeat.yml" /etc/filebeat/filebeat.yml
filebeat keystore create --force
echo "Enter the elastic password for Filebeat:"
filebeat keystore add ES_PWD --force
filebeat test config
systemctl enable --now filebeat

echo "[6/6] Done. Open Kibana at http://localhost:5601 and import detection-rules/*.json."
