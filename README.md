# SIEM

A SIEM module in three parts: a course that teaches security monitoring from first principles, a project that deploys and validates a detection pipeline, and the configuration, rules and scripts behind it.

**Live:** https://4ngel0-bit.github.io/siem/

| Part | What it is |
|---|---|
| [Course](course/index.html) | *SIEM: from logs to detections.* 13 lessons from log sources and ECS to Wazuh, Suricata, detection engineering and triage, with interactive practice, a cheat sheet and a tiered quiz. |
| [Project](project/index.html) | *SecureBank SOC.* A SIEM deployment for a fictional bank: Suricata, Filebeat, Elasticsearch, Kibana Security and Wazuh in a two-node WSL2 lab. Story, Explore and Analyst modes. |
| [Source](project/) | The lab's configuration, detection rules, scripts and documentation. |

## Project at a glance

- **Stack:** Elasticsearch, Kibana and Filebeat 8.19.15 · Suricata 8.0.3 · Wazuh 4.14.5 · DVWA as the target
- **Result:** 1,321 Kibana Security alerts (2 critical SQL injection, 184 high XSS, 1,135 Suricata detections) from more than 9,080 indexed events; 1,644 prebuilt and 4 custom detection rules; 50,154 Suricata rules enabled
- **Finding:** two of the five custom Suricata signatures matched URL-encoded text against an already decoded buffer and never fired; the fix is documented in [troubleshooting](project/docs/troubleshooting.md)

## Layout

```
index.html                  landing page
course/index.html           the course
project/index.html          the project page
project/config/             Elasticsearch, Kibana, Filebeat, Suricata and Wazuh configuration
project/detection-rules/    Kibana Security rules (JSON)
project/scripts/            install, attack simulation and pipeline checks
project/tests/              offline Suricata replay that checks which signatures fire
project/docs/               architecture, troubleshooting, screenshots
build/                      generators for the course and project pages
```

## Viewing offline

Every page is a single self-contained HTML file with its fonts embedded. Open `index.html` in a browser; nothing is fetched from the network.

## Notes

- SecureBank SA is fictional. All test traffic targeted a deliberately vulnerable application on an isolated lab network.
- Passwords and keys are not in this repository. The published configs read them from the Kibana and Filebeat keystores.
- Identifiers from the lab environment were renamed for publication.

Signed G.M.I · MIT licence
