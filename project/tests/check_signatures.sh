#!/usr/bin/env bash
# Replays five lab requests through Suricata offline and checks which signatures fire.
# Requests in lab_requests.pcap: encoded XSS, UNION SQLi, encoded LFI, command injection in a POST body,
# and a harmless search for "Alerta".
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="$(mktemp -d)"
trap 'rm -rf "${OUT}"' EXIT

suricata -r "${HERE}/lab_requests.pcap" -S "${HERE}/signature_check.rules" -k none \
  -l "${OUT}" --runmode single --set unix-command.enabled=no > "${OUT}/run.log" 2>&1

count() { grep -c "\[1:$1:" "${OUT}/fast.log" || true; }
fail=0
expect() {
  local sid="$1" want="$2" why="$3" got
  got="$(count "${sid}")"
  if [[ ${got} == "${want}" ]]; then echo "  ok    sid ${sid}: ${got}  ${why}"
  else echo "  FAIL  sid ${sid}: got ${got}, want ${want}  ${why}"; fail=1; fi
}

echo "Original signatures"
expect 9100001 0 "encoded <script> never reaches the decoded http_uri buffer"
expect 9100005 2 "fires on the XSS request and on the harmless 'Alerta' search"
expect 9100002 1 "UNION injection"
expect 9100004 1 "encoded ../ is decoded before matching"
expect 9100006 0 "payload is in the POST body, not the URI"
echo "Fixes"
expect 9200001 1 "decoded <script in http.uri"
expect 9200002 1 "encoded %3Cscript%3E in http.uri.raw"
expect 9200003 1 "encoded 127.0.0.1%3B in http.request_body"
echo "Control"
expect 9200004 0 "the body is matched as sent, so the decoded form does not match"
exit "${fail}"
