# SecureBank SOC: SIEM lab

A SIEM deployment for SecureBank SA, a fictional bank's SOC. Suricata watches the traffic to a deliberately vulnerable web application, Filebeat ships every event to Elasticsearch, and Kibana Security turns matches into prioritised alerts. Built in a two-node WSL2 lab.

Open `project/index.html` for the interactive presentation (Story, Explore and Analyst modes).

## Project at a glance

- **Stack:** Elasticsearch, Kibana and Filebeat 8.19.15 · Suricata 8.0.3 · Wazuh 4.14.5 · DVWA as the target
- **Result:** 1,321 Kibana Security alerts (2 critical SQL injection, 184 high XSS, 1,135 Suricata detections) from more than 9,080 indexed events; 1,644 prebuilt and 4 custom detection rules; 50,154 Suricata rules enabled
- **Finding:** two of the five custom Suricata signatures matched URL-encoded text against an already decoded buffer and never fired; the fix is documented in [troubleshooting](project/docs/troubleshooting.md)

## Layout

```
project/index.html          the project page
project/config/             Elasticsearch, Kibana, Filebeat, Suricata and Wazuh configuration
project/detection-rules/    Kibana Security rules (JSON)
project/scripts/            install, attack simulation and pipeline checks
project/tests/              offline Suricata replay that checks which signatures fire
project/docs/               architecture, troubleshooting, screenshots
```

The full module, with the course, is on the `main` branch and live at https://4ngel0-bit.github.io/siem/

Passwords and keys are not in this repository; the configs read them from the Kibana and Filebeat keystores. Identifiers from the lab environment were renamed for publication.

Signed G.M.I · MIT licence
