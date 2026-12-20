# Architecture

SecureBank SA is a fictional bank. Its SOC lab deploys a SIEM that watches a deliberately vulnerable web application, turns attacks into Suricata alerts, ships them into Elasticsearch and promotes them to prioritised alerts in Kibana Security.

## Nodes

| Node | Address | Runs |
|---|---|---|
| Kali WSL2 node | 172.22.157.20 | Elasticsearch 8.19.15, Kibana 8.19.15, Filebeat 8.19.15, Suricata 8.0.3 on `docker0` |
| DVWA container (on the Kali node) | 172.17.0.2 | Damn Vulnerable Web Application, security level low |
| Debian WSL2 node | 172.22.157.21 | Wazuh manager 4.14.5, Suricata on `eth0` (49,838 rules) |

## Data flow

```
attacker (Kali) --HTTP--> DVWA 172.17.0.2
                    |
          docker0 capture
                    v
   Suricata 8.0.3  --alert-->  eve.json  --Filebeat-->  Elasticsearch (siem-lab-*)
                                                              |
                                                   Kibana Security rules (every 1 min)
                                                              v
                                                     prioritised alerts
```

## Ports

| Port | Service |
|---|---|
| 9200/tcp | Elasticsearch API (HTTPS, authenticated) |
| 5601/tcp | Kibana |
| 1514/tcp | Wazuh agent events |
| 1515/tcp | Wazuh agent enrolment |

## Detection content

- **Suricata:** ET Open through `suricata-update` (66,057 rules downloaded, 50,154 enabled after filtering) plus five lab signatures in `config/suricata/local.rules`.
- **Kibana Security:** 1,644 Elastic prebuilt rules installed through the Detection Engine API, plus four custom rules: Suricata Attack Detected (high), XSS Attack (high), SQL Injection (critical), RCE Attempt (critical). Three are in `detection-rules/`, rebuilt from the deployment report; the Suricata Attack rule's query was not recorded and is not reproduced.

## Results

1,321 alerts in Kibana Security on 18 May 2026: 1,135 from Suricata Attack Detected, 184 from XSS Attack and 2 critical from SQL Injection. Kibana counts one alert per rule match. Filebeat indexed more than 9,080 events.

## Deviations from the specification

The specification called for four VMware VMs. WSL2 cannot host a FreeBSD VM, so the lab rebuilt the same logical design:

| Specification | As built | Effect |
|---|---|---|
| pfSense (FreeBSD) with Suricata | Suricata on `docker0` | Same IDS coverage of all traffic to the target |
| VM-SIEM (Ubuntu 20.04) | Kali WSL2 node | Same packages, same configuration |
| VM-WEB (Ubuntu + DVWA) | DVWA container | Same application |
| Kali VM | Kali WSL2 node | Same tooling |

## Lab shortcuts (not for production)

- Kibana and Filebeat skip TLS verification of the node's self-signed certificate. Production would pin the CA with `certificateAuthorities` / `ssl.certificate_authorities`.
- Kibana and Elasticsearch listen on `0.0.0.0` inside an isolated lab network.
- Filebeat uses the `log` input, which still works in 8.x but is deprecated in favour of `filestream`.
- Index lifecycle management is off; production needs a retention policy.
- In the lab the secrets sat in the config files. The published configs read them from the Kibana and Filebeat keystores instead.

## Known limits

- **Cluster status yellow:** a single node cannot place replica shards. All 40 primary shards are active (97.56%).
- **Wazuh agent on the target:** the agent package conflicted with the manager on the Debian node, so agent 001 is registered but the agent link was not completed. Suricata covers the network side.
- **Wazuh dashboards:** the Wazuh Kibana plugin was not installed; Wazuh alerts are reachable through a `wazuh-alerts-*` data view.
