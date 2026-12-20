# Troubleshooting

Problems met while building this lab, and what fixed them.

## Two custom signatures never fire

**Symptom:** `LAB XSS script tag` (sid 9100001) and `LAB RCE semicolon` (sid 9100006) record no hits, while `LAB XSS alert` fires.

**Cause:** both match URL-encoded text (`%3Cscript%3E`, `127.0.0.1%3B`) with `http_uri`. That buffer holds the normalized URI, which Suricata has already percent-decoded, so the encoded bytes are never there. The command-injection payload is also sent by DVWA in a POST body, which a URI rule does not inspect.

**Fix:** match decoded text in the normalized URI, or encoded text where it really sits. The request body is inspected as sent, so the original encoded content works once it moves to the body buffer:

```
alert http any any -> $HOME_NET any (msg:"LAB XSS script tag"; flow:to_server; http.uri; content:"<script"; nocase; sid:9100001; rev:3;)
alert http any any -> $HOME_NET any (msg:"LAB RCE semicolon"; flow:to_server; http.request_body; content:"127.0.0.1%3B"; nocase; sid:9100006; rev:2;)
```

Verified offline on Suricata 8.0.3: `tests/check_signatures.sh` replays `tests/lab_requests.pcap` (five lab requests) through the original signatures, the fixes and a control rule, and checks which ones fire. The original 9100001 and 9100006 stay silent, all three fixes fire, and matching the decoded `127.0.0.1;` in the body does not, which confirms the body is inspected as sent.

## A broad content match fires on harmless requests

`content:"alert"; nocase;` also matches a search for "Alerta". Narrow it with a second content (`content:"alert("`) or anchor it to a parameter.

## Kibana or Elasticsearch refuses to start after editing YAML

Appending settings again and again (for example with `tee -a`) leaves duplicate keys, and both services stop on a duplicated key. Rewrite the file in one go and read the service log first:

```
journalctl -u kibana -n 50 --no-pager
journalctl -u elasticsearch -n 50 --no-pager
```

Elasticsearch exits with code 78 on a configuration error.

## Security Solution says permissions are required

Kibana Security needs `xpack.security.enabled: true` on Elasticsearch. Version 8.x enables it by default; set the passwords with `elasticsearch-reset-password` (the older `elasticsearch-setup-passwords` tool is gone).

## Security alerts stay empty although events are indexed

Detection rules are not enabled by default. Install the prebuilt rules through the Detection Engine API and enable the custom rules, then check that the rule's index pattern matches the Filebeat index (`siem-lab-*`).

## A Wazuh rule never matches on the attacker address

Wazuh stores the source address in `data.srcip`, not the ECS field `source.ip`. Query the field the data actually has.

## Wazuh agent will not install next to the manager

The agent and manager packages conflict on the same host. Run the agent on the monitored machine, not on the manager node.

## Cluster health is yellow

Expected on a single node: replica shards have nowhere to go. Primary shards are what matters.

## Kibana shows 400 errors about Fleet in an offline lab

Fleet tries to reach Elastic's cloud services. Harmless offline; open Security directly at `http://localhost:5601/app/security`.
