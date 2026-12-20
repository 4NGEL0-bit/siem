#!/usr/bin/env bash
# Walks the detection pipeline hop by hop and reports the first one that fails.
#   ES_PWD=... ./verify_pipeline.sh        (prompts for the elastic password if ES_PWD is unset)
set -uo pipefail

EVE="${EVE:-/tmp/suricata_kali/eve.json}"
ES="${ES:-https://localhost:9200}"
KB="${KB:-http://localhost:5601}"
INDEX="${INDEX:-siem-lab-*}"
if [[ -z ${ES_PWD:-} ]]; then read -rsp "elastic password: " ES_PWD; echo; fi

fail=0
check() { if eval "$2" >/dev/null 2>&1; then echo "  ok    $1"; else echo "  FAIL  $1"; fail=1; fi; }

echo "Services"
for svc in suricata elasticsearch kibana filebeat; do
  check "${svc} active" "systemctl is-active --quiet ${svc}"
done
echo "Pipeline"
check "eve.json exists"                "test -s '${EVE}'"
check "eve.json holds alert events"    "grep -q '\"event_type\":\"alert\"' '${EVE}'"
check "Filebeat reaches Elasticsearch" "filebeat test output"
check "cluster answers (self-signed, -k)" "curl -sfk -u 'elastic:${ES_PWD}' '${ES}/_cluster/health'"
count=$(curl -sk -u "elastic:${ES_PWD}" "${ES}/${INDEX}/_count" | sed -n 's/.*"count":\([0-9]*\).*/\1/p')
echo "  info  documents in ${INDEX}: ${count:-unknown}"
check "Kibana status available"        "curl -sf '${KB}/api/status' | grep -q available"

exit "${fail}"
