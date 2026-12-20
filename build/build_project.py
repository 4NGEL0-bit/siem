#!/usr/bin/env python3
"""Builds project/index.html: the SecureBank SOC SIEM project page (self-contained, offline)."""
import base64, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = ROOT / "assets" / "fonts"
S = ROOT / "project" / "docs" / "screenshots"
def b64(p): return base64.b64encode(p.read_bytes()).decode()

BRI, GEI, GMO = b64(F / "bricolage.woff2"), b64(F / "geist.woff2"), b64(F / "geist-mono.woff2")
IMG_ALERTS, IMG_RULES = b64(S / "alerts.png"), b64(S / "rules.png")

# ---- real lab content (identifiers renamed for publication) ----
LOCAL_RULES = """# Custom signatures loaded by Suricata 8.0.3 on the Kali node (docker0).
# Source: /var/lib/suricata/rules/local.rules. Identifiers renamed for publication.
alert http any any -> 172.17.0.2 any (msg:"LAB XSS script tag"; flow:to_server; content:"%3Cscript%3E"; nocase; http_uri; sid:9100001; rev:2;)
alert http any any -> 172.17.0.2 any (msg:"LAB XSS alert"; flow:to_server; content:"alert"; nocase; http_uri; sid:9100005; rev:1;)
alert http any any -> 172.17.0.2 any (msg:"LAB SQLi UNION"; flow:to_server; content:"UNION"; nocase; http_uri; sid:9100002; rev:2;)
alert http any any -> 172.17.0.2 any (msg:"LAB LFI traversal"; flow:to_server; content:"../"; http_uri; sid:9100004; rev:2;)
alert http any any -> 172.17.0.2 any (msg:"LAB RCE semicolon"; flow:to_server; content:"127.0.0.1%3B"; nocase; http_uri; sid:9100006; rev:1;)
"""

def krule(name, query, sev, risk):
    return json.dumps({"name": name, "description": "SecureBank SOC lab detection on Suricata alerts shipped by Filebeat.",
                       "type": "query", "language": "kuery", "index": ["siem-lab-*"], "query": query,
                       "severity": sev, "risk_score": risk, "interval": "1m", "from": "now-6m", "enabled": True}, indent=2, ensure_ascii=False)

GENERATED = {
    "config/suricata/local.rules": LOCAL_RULES,
    "detection-rules/xss-attack.json": krule("SecureBank \u2014 XSS Attack", "alert.signature:*XSS*", "high", 73),
    "detection-rules/sql-injection.json": krule("SecureBank \u2014 SQL Injection", "alert.signature:*SQLi*", "critical", 99),
    "detection-rules/rce-attempt.json": krule("SecureBank \u2014 RCE Attempt", "alert.signature:*RCE*", "critical", 99),
}
for rel, body in GENERATED.items():
    fp = ROOT / "project" / rel
    fp.parent.mkdir(parents=True, exist_ok=True)
    fp.write_text(body if body.endswith("\n") else body + "\n")

RULE_NOTE = ("Rebuilt from the report: name, query, severity and 1-minute schedule as documented; "
             "risk score is Kibana's default for that severity.")
NOTES = {
    "config/suricata/local.rules": "Real file from the Kali node (/var/lib/suricata/rules/local.rules), identifiers renamed for publication.",
    "config/elasticsearch/elasticsearch.yml": "Real file from the Kali node: active settings only, host name replaced.",
    "config/kibana/kibana.yml": "Real file from the Kali node; the password and encryption key moved to the Kibana keystore.",
    "config/filebeat/filebeat.yml": "Real file from the Kali node; the password moved to the Filebeat keystore, index renamed.",
    "config/suricata/suricata-excerpt.yaml": "Excerpt of the real suricata.yaml: only the settings the lab relies on.",
    "config/wazuh/ossec-excerpt.conf": "Excerpt of the real ossec.conf on the Debian node.",
    "detection-rules/xss-attack.json": RULE_NOTE, "detection-rules/sql-injection.json": RULE_NOTE, "detection-rules/rce-attempt.json": RULE_NOTE,
}
LANG = {".json": "json", ".rules": "rules"}
FILES = {}
for sub in ("config", "detection-rules", "scripts", "tests", "docs"):
    for fp in sorted((ROOT / "project" / sub).rglob("*")):
        if fp.is_file() and fp.suffix not in (".png", ".pcap"):
            rel = fp.relative_to(ROOT / "project").as_posix()
            FILES[rel] = {"lang": LANG.get(fp.suffix, "text"), "body": fp.read_text(), "note": NOTES.get(rel, "")}
FILES["detection-rules/suricata-attack.json"] = {"pending": True}


CSS = r"""
@font-face{font-family:"Bricolage Grotesque";src:url(data:font/woff2;base64,__BRI__) format("woff2");font-weight:200 800;font-display:swap}
@font-face{font-family:"Geist";src:url(data:font/woff2;base64,__GEI__) format("woff2");font-weight:100 900;font-display:swap}
@font-face{font-family:"Geist Mono";src:url(data:font/woff2;base64,__GMO__) format("woff2");font-weight:100 900;font-display:swap}
:root{
  --c-void:oklch(13.5% 0.025 262);--c-deep:oklch(16% 0.028 262);
  --c-panel:oklch(19% 0.03 262);--c-panel2:oklch(23% 0.032 262);--c-panel3:oklch(27% 0.034 262);
  --c-line:oklch(32% 0.035 262);--c-rail:oklch(38% 0.035 262);
  --c-ink:oklch(96% 0.01 250);--c-ink2:oklch(81% 0.02 255);--c-mut:oklch(64% 0.03 258);
  --c-coral:oklch(71% 0.17 32);--c-coral-s:oklch(71% 0.17 32 / .14);
  --c-ice:oklch(84% 0.07 236);--c-ice-s:oklch(84% 0.07 236 / .12);
  --c-amber:oklch(82% 0.13 78);--c-good:oklch(79% 0.15 155);--c-good-s:oklch(79% 0.15 155 / .14);
  --c-crit:oklch(64% 0.22 25);
  --c-code:oklch(11.5% 0.022 262);--c-shadow:oklch(0% 0 0 / .55);
  --f-disp:"Bricolage Grotesque",system-ui,sans-serif;--f-body:"Geist",system-ui,sans-serif;--f-mono:"Geist Mono",ui-monospace,monospace;
  --top:60px;--r:12px;
}
*{box-sizing:border-box}
html,body{margin:0;height:100%;overflow:clip}
body{background:var(--c-void);color:var(--c-ink);font:15.5px/1.65 var(--f-body);-webkit-font-smoothing:antialiased}
#bg{position:fixed;inset:0;z-index:0;pointer-events:none}
.shell{position:relative;z-index:1;height:100%;display:flex;flex-direction:column}
::selection{background:var(--c-coral);color:var(--c-void)}
::-webkit-scrollbar{width:10px;height:10px}::-webkit-scrollbar-thumb{background:var(--c-rail);border:3px solid var(--c-void);border-radius:10px}::-webkit-scrollbar-track{background:transparent}
svg.ic{width:1em;height:1em;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;vertical-align:-.12em}
button{font-family:inherit}
code,pre,.mono{font-family:var(--f-mono)}

/* topbar */
.top{height:var(--top);flex-shrink:0;display:flex;align-items:center;gap:14px;padding:0 18px;background:var(--c-void);border-bottom:1px solid var(--c-line);position:relative;z-index:30}
.ib{width:36px;height:36px;display:grid;place-items:center;border:1px solid var(--c-line);background:transparent;color:var(--c-ink2);border-radius:10px;cursor:pointer;flex-shrink:0;text-decoration:none}
.ib:hover,.ib.on{color:var(--c-coral);border-color:var(--c-coral)}
.ib:focus-visible{outline:2px solid var(--c-ice);outline-offset:2px}
#menu path{transition:transform .25s,opacity .2s;transform-origin:12px 12px}
#menu.on .l1{transform:translateY(6px) rotate(45deg)}#menu.on .l2{opacity:0}#menu.on .l3{transform:translateY(-6px) rotate(-45deg)}
.brand{display:flex;align-items:center;gap:10px;flex-shrink:0}
.brand .logo{width:32px;height:32px;border-radius:9px;background:linear-gradient(135deg,var(--c-coral),oklch(60% 0.19 18));display:grid;place-items:center;color:var(--c-void);font:800 13px/1 var(--f-disp)}
.brand b{display:block;font:700 15px/1.1 var(--f-disp);letter-spacing:-.01em}
.brand small{display:block;font:400 11px/1.3 var(--f-mono);color:var(--c-mut);margin-top:2px}
.modes{display:flex;gap:4px;padding:4px;border:1px solid var(--c-line);border-radius:12px;background:var(--c-deep);margin-left:8px}
.mode{border:0;background:transparent;color:var(--c-mut);font:600 13px/1 var(--f-body);padding:8px 14px;border-radius:8px;cursor:pointer;display:flex;align-items:center;gap:7px}
.mode kbd{font:500 10px/1 var(--f-mono);color:var(--c-mut);border:1px solid var(--c-line);border-radius:4px;padding:2px 5px}
.mode:hover{color:var(--c-ink)}
.mode.on{background:var(--c-panel3);color:var(--c-ink);box-shadow:inset 0 -2px 0 var(--c-coral)}
.mode:focus-visible{outline:2px solid var(--c-ice);outline-offset:1px}
.tr{margin-left:auto;display:flex;align-items:center;gap:10px;position:relative}
.ach{display:flex;align-items:center;gap:8px;padding:6px 10px;border:1px solid var(--c-line);border-radius:10px;cursor:pointer;background:transparent;color:var(--c-ink2);font:600 12px/1 var(--f-mono)}
.ach:hover{border-color:var(--c-amber)}
.ach .st{color:var(--c-amber)}
.achpop{position:absolute;top:48px;right:46px;width:min(340px,88vw);background:var(--c-panel);border:1px solid var(--c-line);border-radius:14px;box-shadow:0 26px 60px -20px var(--c-shadow);padding:14px;z-index:50;opacity:0;visibility:hidden;transform:translateY(-6px);transition:.18s}
.achpop.show{opacity:1;visibility:visible;transform:none}
.achpop h4{margin:0 0 10px;font:700 13px/1 var(--f-disp);color:var(--c-amber)}
.achpop .a{display:grid;grid-template-columns:26px 1fr;gap:8px;padding:7px 4px;border-top:1px solid var(--c-line);font-size:13px;color:var(--c-mut)}
.achpop .a b{display:block;color:var(--c-ink2);font-weight:600}
.achpop .a .m{width:22px;height:22px;border-radius:50%;border:1.5px dashed var(--c-rail);display:grid;place-items:center;font-size:11px}
.achpop .a.got{color:var(--c-ink2)}.achpop .a.got b{color:var(--c-ink)}
.achpop .a.got .m{border:0;background:var(--c-amber);color:var(--c-void)}
.toast{position:fixed;right:22px;bottom:22px;z-index:70;background:var(--c-panel2);border:1px solid var(--c-amber);border-radius:12px;padding:12px 16px;display:flex;gap:12px;align-items:center;box-shadow:0 20px 50px -18px var(--c-shadow);transform:translateY(20px);opacity:0;transition:.35s;pointer-events:none;max-width:360px}
.toast.show{transform:none;opacity:1}
.toast .m{width:30px;height:30px;border-radius:50%;background:var(--c-amber);color:var(--c-void);display:grid;place-items:center;font-weight:800;flex-shrink:0}
.toast b{display:block;font:700 13.5px/1.2 var(--f-disp)}.toast span{font-size:12.5px;color:var(--c-ink2)}
@media(max-width:1100px){.brand small{display:none}.mode kbd{display:none}}
@media(max-width:820px){.brand div{display:none}.modes{margin-left:0}.mode{padding:8px 10px;font-size:12px}.ach .lbl{display:none}}
@media(max-width:480px){.top{gap:8px;padding:0 10px}.mode{padding:7px 8px}.home{display:none}}

/* side menu (three ways in) */
.scrim{position:fixed;inset:0;background:oklch(0% 0 0 / .45);z-index:38;opacity:0;visibility:hidden;transition:opacity .3s}
.scrim.show{opacity:1;visibility:visible}
.rail{position:fixed;top:var(--top);left:0;bottom:0;width:min(330px,88vw);z-index:40;overflow-y:auto;padding:18px 14px 40px;background:var(--c-panel);border-right:1px solid var(--c-line);transform:translateX(-102%);transition:transform .32s cubic-bezier(.4,0,.2,1)}
.rail.open{transform:none;box-shadow:30px 0 70px var(--c-shadow)}
.rail h5{margin:18px 10px 8px;font:600 10.5px/1 var(--f-mono);color:var(--c-coral);letter-spacing:.08em}
.rail h5:first-child{margin-top:4px}
.rail button{display:flex;align-items:center;gap:10px;width:100%;text-align:left;border:0;background:transparent;color:var(--c-ink2);font:500 14px/1.3 var(--f-body);padding:9px 10px;border-radius:9px;cursor:pointer}
.rail button:hover{background:var(--c-panel2);color:var(--c-ink)}
.rail button.on{background:var(--c-coral-s);color:var(--c-ink)}
.rail button .d{width:7px;height:7px;border-radius:50%;background:var(--c-rail);flex-shrink:0}
.rail button.on .d{background:var(--c-coral)}
.rail button kbd{margin-left:auto;font:500 10px/1 var(--f-mono);color:var(--c-mut);border:1px solid var(--c-line);border-radius:4px;padding:2px 5px}
.rail button:focus-visible{outline:2px solid var(--c-ice);outline-offset:-2px}
.edge,.ehint{display:none}
@media(min-width:1000px){
.edge{display:block;position:fixed;top:var(--top);left:0;bottom:0;width:16px;z-index:41;cursor:pointer;outline:none}
.edge .sp{position:absolute;left:0;top:0;bottom:0;width:3px;background:var(--c-line);transition:width .2s}
.edge .sp i{position:absolute;inset:0;background:linear-gradient(var(--c-coral),var(--c-amber));transform-origin:top;transform:scaleY(0);transition:transform .12s linear}
.edge:hover .sp,.edge:focus-visible .sp{width:5px}
.ehint{display:flex;align-items:center;gap:6px;position:fixed;left:22px;top:calc(var(--top) + 18px);z-index:42;padding:8px 12px;background:var(--c-panel2);border:1px solid var(--c-line);border-left:2px solid var(--c-coral);font:500 11.5px/1.3 var(--f-mono);color:var(--c-ink2);border-radius:0 8px 8px 0;transition:opacity .5s,transform .5s}
.ehint kbd{font:600 10.5px/1 var(--f-mono);color:var(--c-amber);border:1px solid var(--c-rail);padding:3px 6px;border-radius:4px}
.ehint.hide{opacity:0;transform:translateX(-8px);pointer-events:none}}

/* stage */
.stage{flex:1;min-height:0;position:relative}
.view{position:absolute;inset:0;overflow-y:auto;padding:34px 34px 90px;display:none}
.view.on{display:block}
.wrap{max-width:1640px;margin:0 auto}
.panel{background:var(--c-panel);border:1px solid var(--c-line);border-radius:18px;box-shadow:0 40px 90px -50px var(--c-shadow)}
.sec{padding:56px clamp(22px,4vw,72px);border-top:1px solid var(--c-line)}
.sec:first-child{border-top:0}
.kick{font:600 11px/1 var(--f-mono);color:var(--c-coral);letter-spacing:.1em;margin-bottom:12px;display:flex;gap:10px;align-items:center}
.kick::before{content:"";width:18px;height:2px;background:var(--c-coral)}
.sec h2{font:700 clamp(26px,3.2vw,40px)/1.08 var(--f-disp);letter-spacing:-.02em;margin:0 0 14px;text-wrap:balance}
.lede{color:var(--c-ink2);font-size:17px;max-width:72ch;margin:0 0 26px}
.sec p{color:var(--c-ink2)}
.sec b{color:var(--c-ink)}
.note{border:1px solid var(--c-line);border-left:3px solid var(--c-amber);background:oklch(82% 0.13 78 / .07);padding:14px 18px;border-radius:0 10px 10px 0;margin:18px 0;color:var(--c-ink2)}
.note b{color:var(--c-ink)}

/* hero */
.hero{padding:70px clamp(22px,4vw,72px) 60px;position:relative;overflow:hidden}
.hero .tag{display:inline-flex;gap:8px;align-items:center;font:600 11.5px/1 var(--f-mono);color:var(--c-ink2);border:1px solid var(--c-line);border-radius:30px;padding:7px 12px;margin-bottom:24px}
.hero .tag i{width:8px;height:8px;border-radius:50%;background:var(--c-coral);box-shadow:0 0 12px var(--c-coral)}
.hero h1{font:800 clamp(40px,6.4vw,92px)/.95 var(--f-disp);letter-spacing:-.035em;margin:0 0 20px;max-width:15ch}
.hero h1 em{font-style:normal;color:var(--c-coral)}
.hero .sub{font-size:18px;color:var(--c-ink2);max-width:66ch;margin:0 0 34px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:0 0 34px}
.stat{background:var(--c-deep);border:1px solid var(--c-line);border-radius:14px;padding:18px 20px}
.stat b{display:block;font:700 clamp(28px,3vw,40px)/1 var(--f-disp);letter-spacing:-.02em}
.stat b.co{color:var(--c-coral)}
.stat span{display:block;margin-top:8px;font:500 12.5px/1.35 var(--f-mono);color:var(--c-mut)}
.meta{display:flex;flex-wrap:wrap;gap:8px 22px;font:500 12px/1 var(--f-mono);color:var(--c-mut)}
.meta b{color:var(--c-ink2);font-weight:500}
.picker{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:38px}
.pick{text-align:left;background:var(--c-deep);border:1px solid var(--c-line);border-radius:16px;padding:20px;cursor:pointer;color:var(--c-ink);transition:border-color .2s,transform .2s}
.pick:hover{border-color:var(--c-coral);transform:translateY(-2px)}
.pick:focus-visible{outline:2px solid var(--c-ice);outline-offset:2px}
.pick .ph{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}
.pick b{font:700 19px/1 var(--f-disp)}
.pick kbd{font:500 10.5px/1 var(--f-mono);color:var(--c-mut);border:1px solid var(--c-line);border-radius:5px;padding:3px 6px}
.pick p{margin:0;font-size:14px;color:var(--c-mut)}
@media(max-width:900px){.stats{grid-template-columns:repeat(2,1fr)}.picker{grid-template-columns:1fr}}

/* architecture */
.archbar{display:flex;gap:10px;align-items:center;margin-bottom:18px;flex-wrap:wrap}
.seg{display:inline-flex;border:1px solid var(--c-line);border-radius:10px;padding:3px;background:var(--c-deep)}
.seg button{border:0;background:transparent;color:var(--c-mut);font:600 12.5px/1 var(--f-body);padding:8px 12px;border-radius:7px;cursor:pointer}
.seg button.on{background:var(--c-panel3);color:var(--c-ink)}
.seg button:focus-visible{outline:2px solid var(--c-ice)}
.arch{display:grid;grid-template-columns:1.25fr 1fr;gap:18px}
.map{position:relative;background:var(--c-deep);border:1px solid var(--c-line);border-radius:16px;min-height:420px;padding:18px;overflow:hidden}
.zone{border:1px dashed var(--c-rail);border-radius:14px;padding:12px;margin-bottom:12px;position:relative}
.zone .zl{font:600 10.5px/1 var(--f-mono);color:var(--c-mut);letter-spacing:.06em;margin-bottom:10px;display:flex;justify-content:space-between}
.nodes{display:flex;flex-wrap:wrap;gap:8px}
.node{border:1px solid var(--c-line);background:var(--c-panel);color:var(--c-ink2);border-radius:10px;padding:9px 12px;font:600 12.5px/1.2 var(--f-body);cursor:pointer;text-align:left;transition:.2s}
.node small{display:block;font:500 10.5px/1.3 var(--f-mono);color:var(--c-mut);margin-top:3px}
.node:hover,.node.on{border-color:var(--c-coral);color:var(--c-ink);background:var(--c-coral-s)}
.node:focus-visible{outline:2px solid var(--c-ice)}
.node.gone{opacity:.35;text-decoration:line-through}
.info{background:var(--c-deep);border:1px solid var(--c-line);border-radius:16px;padding:22px}
.info h3{margin:0 0 6px;font:700 20px/1.2 var(--f-disp)}
.info .v{font:500 12px/1 var(--f-mono);color:var(--c-coral);margin-bottom:14px}
.info p{margin:0 0 12px;font-size:14.5px}
.info dl{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;margin:14px 0 0;font:12.5px/1.45 var(--f-mono)}
.info dt{color:var(--c-mut)}.info dd{margin:0;color:var(--c-ink2)}
@media(max-width:1000px){.arch{grid-template-columns:1fr}}

/* pipeline replay */
.atk{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px}
.atk button{border:1px solid var(--c-line);background:var(--c-deep);color:var(--c-ink2);border-radius:10px;padding:10px 14px;font:600 13px/1 var(--f-body);cursor:pointer}
.atk button:hover{border-color:var(--c-coral)}
.atk button.on{border-color:var(--c-coral);color:var(--c-ink);background:var(--c-coral-s)}
.atk button:focus-visible{outline:2px solid var(--c-ice)}
.req{font:12.5px/1.6 var(--f-mono);background:var(--c-code);border:1px solid var(--c-line);border-radius:10px;padding:12px 14px;color:var(--c-ink2);word-break:break-all;margin-bottom:16px}
.req b{color:var(--c-coral);font-weight:600}
.lane{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;position:relative}
.hop{background:var(--c-deep);border:1px solid var(--c-line);border-radius:12px;padding:14px;min-height:138px;transition:border-color .3s,background .3s,opacity .3s;opacity:.55}
.hop h4{margin:0 0 4px;font:700 14px/1.2 var(--f-disp)}
.hop .w{font:500 10.5px/1.3 var(--f-mono);color:var(--c-mut)}
.hop .o{margin-top:10px;font:11.5px/1.5 var(--f-mono);color:var(--c-ink2);min-height:34px}
.hop.on{opacity:1;border-color:var(--c-ice);background:var(--c-ice-s)}
.hop.ok{opacity:1;border-color:var(--c-good)}
.hop.miss{opacity:1;border-color:var(--c-amber);background:oklch(82% 0.13 78 / .08)}
.hop.al{opacity:1;border-color:var(--c-coral);background:var(--c-coral-s)}
.verdict{margin-top:16px;padding:14px 16px;border-radius:12px;border:1px solid var(--c-line);background:var(--c-deep);font-size:14.5px;color:var(--c-ink2);min-height:52px}
.verdict b{color:var(--c-ink)}
.eve{margin-top:12px}
@media(max-width:1100px){.lane{grid-template-columns:repeat(3,1fr)}}
@media(max-width:600px){.lane{grid-template-columns:1fr}.hop{min-height:0}}

/* code */
.code{background:var(--c-code);border:1px solid var(--c-line);border-radius:12px;overflow:hidden;margin:14px 0}
.code .ch{display:flex;justify-content:space-between;align-items:center;padding:8px 14px;border-bottom:1px solid var(--c-line);font:500 11px/1 var(--f-mono);color:var(--c-mut);background:var(--c-panel2)}
.code pre{margin:0;padding:14px 16px;font:12.5px/1.7 var(--f-mono);color:var(--c-ink2);overflow:auto;white-space:pre}
.t-k{color:var(--c-coral)}.t-s{color:var(--c-amber)}.t-n{color:var(--c-ice)}.t-c{color:var(--c-mut);font-style:italic}
.cpy{border:1px solid var(--c-line);background:transparent;color:var(--c-mut);font:500 10.5px/1 var(--f-mono);border-radius:6px;padding:4px 8px;cursor:pointer}
.cpy:hover{color:var(--c-ink);border-color:var(--c-ice)}

/* evidence */
.shots{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.shot{background:var(--c-deep);border:1px solid var(--c-line);border-radius:16px;overflow:hidden}
.shot .fr{position:relative;cursor:zoom-in;background:#fff}
.shot img{display:block;width:100%;height:auto}
.hs{position:absolute;width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;background:var(--c-coral);color:var(--c-void);font:800 12px/26px var(--f-mono);text-align:center;border:2px solid var(--c-void);box-shadow:0 0 0 4px var(--c-coral-s);cursor:pointer;animation:hp 2.4s infinite}
@keyframes hp{50%{box-shadow:0 0 0 9px oklch(71% 0.17 32 / 0)}}
.hs:focus-visible{outline:2px solid var(--c-ice)}
.shot .cap{padding:14px 18px;font-size:14px;color:var(--c-ink2)}
.shot .cap b{display:block;font:700 15px/1.2 var(--f-disp);color:var(--c-ink);margin-bottom:4px}
.hsnote{margin:0 18px 16px;padding:10px 12px;border-radius:10px;background:var(--c-panel2);font-size:13.5px;color:var(--c-ink2);min-height:44px}
.hsnote b{color:var(--c-coral);font-family:var(--f-mono);font-size:12px;margin-right:6px}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:18px}
.fact{background:var(--c-deep);border:1px solid var(--c-line);border-radius:12px;padding:14px 16px;font:12.5px/1.5 var(--f-mono);color:var(--c-mut)}
.fact b{display:block;font:700 22px/1.1 var(--f-disp);color:var(--c-ink);margin-bottom:4px}
.lb{position:fixed;inset:0;z-index:80;background:oklch(0% 0 0 / .85);display:none;place-items:center;padding:30px;cursor:zoom-out}
.lb.show{display:grid}
.lb img{max-width:min(1400px,96vw);max-height:90vh;border-radius:10px;box-shadow:0 30px 80px #000}
@media(max-width:900px){.shots{grid-template-columns:1fr}.facts{grid-template-columns:repeat(2,1fr)}}

/* detections */
.sigs{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}
.sig{background:var(--c-deep);border:1px solid var(--c-line);border-radius:14px;padding:16px}
.sig .sh{display:flex;justify-content:space-between;gap:10px;align-items:start;margin-bottom:8px}
.sig b{font:700 15px/1.25 var(--f-disp)}
.sig .hits{font:700 12px/1 var(--f-mono);padding:5px 8px;border-radius:6px;white-space:nowrap}
.hits.hot{background:var(--c-coral-s);color:var(--c-coral)}.hits.zero{background:var(--c-panel3);color:var(--c-mut)}
.sig code{display:block;font-size:11.5px;color:var(--c-ink2);background:var(--c-code);border-radius:8px;padding:8px 10px;word-break:break-all;margin:8px 0}
.sig p{margin:0;font-size:13.5px;color:var(--c-mut)}
.sig.blind{border-color:oklch(82% 0.13 78 / .5)}
.krs{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:14px}
.kr{background:var(--c-deep);border:1px solid var(--c-line);border-radius:14px;padding:16px}
.kr .sev{font:700 10.5px/1 var(--f-mono);letter-spacing:.06em}
.kr .sev.c{color:var(--c-crit)}.kr .sev.h{color:var(--c-coral)}
.kr b{display:block;font:700 15px/1.25 var(--f-disp);margin:8px 0}
.kr code{font-size:11.5px;color:var(--c-amber)}
.kr .n{display:block;margin-top:10px;font:700 24px/1 var(--f-disp)}
.kr .n small{font:500 11px/1 var(--f-mono);color:var(--c-mut);margin-left:6px}
.math{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:16px;font:600 14px/1 var(--f-mono);color:var(--c-ink2)}
.math span{background:var(--c-deep);border:1px solid var(--c-line);border-radius:10px;padding:10px 12px}
.math .eq{background:var(--c-coral-s);border-color:var(--c-coral);color:var(--c-ink)}
@media(max-width:1100px){.krs{grid-template-columns:repeat(2,1fr)}}
@media(max-width:560px){.krs{grid-template-columns:1fr}}

/* tables */
.tbl{width:100%;border-collapse:collapse;font-size:14px;border:1px solid var(--c-line);border-radius:12px;overflow:hidden}
.tbl th,.tbl td{padding:12px 14px;border-bottom:1px solid var(--c-line);text-align:left;vertical-align:top}
.tbl th{background:var(--c-panel2);font:600 11px/1.3 var(--f-mono);color:var(--c-ice);letter-spacing:.04em}
.tbl tr:last-child td{border-bottom:0}
.tbl td{color:var(--c-ink2)}.tbl td b{color:var(--c-ink)}
.tw{overflow-x:auto}
.issues{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.iss{background:var(--c-deep);border:1px solid var(--c-line);border-radius:14px;padding:18px}
.iss .k{font:700 10.5px/1 var(--f-mono);color:var(--c-amber);letter-spacing:.06em}
.iss b{display:block;font:700 16px/1.25 var(--f-disp);margin:8px 0}
.iss p{margin:0;font-size:14px}
@media(max-width:900px){.issues{grid-template-columns:1fr}}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
.step{background:var(--c-deep);border:1px solid var(--c-line);border-radius:14px;padding:16px 18px 16px 58px;position:relative}
.step::before{counter-increment:s;content:counter(s);position:absolute;left:16px;top:16px;width:28px;height:28px;border-radius:8px;background:var(--c-panel3);display:grid;place-items:center;font:700 13px/1 var(--f-mono);color:var(--c-coral)}
.step b{display:block;font:700 15px/1.25 var(--f-disp);margin-bottom:4px}
.step p{margin:0;font-size:14px}.step code{font-size:12px;color:var(--c-amber)}
@media(max-width:900px){.steps{grid-template-columns:1fr}}
.foot{padding:30px clamp(22px,4vw,72px);border-top:1px solid var(--c-line);display:flex;flex-wrap:wrap;gap:10px 24px;justify-content:space-between;font:500 12px/1.5 var(--f-mono);color:var(--c-mut)}
.foot a{color:var(--c-ice)}

/* explore */
.exgrid{display:grid;grid-template-columns:300px 1fr;min-height:640px}
.tree{border-right:1px solid var(--c-line);padding:18px 10px;background:var(--c-deep);border-radius:18px 0 0 18px}
.tree .dir{font:600 11px/1 var(--f-mono);color:var(--c-mut);margin:14px 10px 6px;letter-spacing:.04em}
.tree .dir:first-child{margin-top:2px}
.tree button{display:flex;gap:8px;align-items:center;width:100%;text-align:left;border:0;background:transparent;color:var(--c-ink2);font:500 12.5px/1.3 var(--f-mono);padding:7px 10px;border-radius:8px;cursor:pointer}
.tree button:hover{background:var(--c-panel2)}
.tree button.on{background:var(--c-coral-s);color:var(--c-ink)}
.tree button.pend{color:var(--c-mut)}
.tree button .tg{margin-left:auto;font-size:9.5px;color:var(--c-amber)}
.tree button:focus-visible{outline:2px solid var(--c-ice);outline-offset:-2px}
.viewer{padding:22px 26px;min-width:0}
.viewer h3{margin:0 0 4px;font:700 18px/1.2 var(--f-mono)}
.viewer .vm{font:500 12px/1.4 var(--f-mono);color:var(--c-mut);margin-bottom:10px}
.pendbox{border:1px dashed var(--c-rail);border-radius:14px;padding:30px;text-align:center;color:var(--c-mut);margin-top:20px}
@media(max-width:860px){.exgrid{grid-template-columns:1fr}.tree{border-right:0;border-bottom:1px solid var(--c-line);border-radius:18px 18px 0 0}}

/* analyst */
.agrid{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.card{background:var(--c-deep);border:1px solid var(--c-line);border-radius:16px;padding:20px}
.card h3{margin:0 0 6px;font:700 20px/1.2 var(--f-disp)}
.card .cm{font-size:14px;color:var(--c-mut);margin:0 0 14px}
.lab{display:grid;grid-template-columns:1fr 160px auto auto;gap:8px;align-items:center}
.lab input[type=text],.kq input{min-width:0;background:var(--c-code);border:1px solid var(--c-line);color:var(--c-ink);font:13px/1 var(--f-mono);padding:11px 12px;border-radius:9px;outline:none}
.lab input[type=text]:focus,.kq input:focus{border-color:var(--c-ice)}
.lab select{background:var(--c-code);border:1px solid var(--c-line);color:var(--c-ink);font:12.5px/1 var(--f-mono);padding:10px;border-radius:9px}
.lab label{font:12.5px/1 var(--f-mono);color:var(--c-ink2);display:flex;gap:6px;align-items:center;cursor:pointer;white-space:nowrap}
.btn{border:1px solid var(--c-rail);background:transparent;color:var(--c-ink);font:600 13px/1 var(--f-body);padding:10px 14px;border-radius:9px;cursor:pointer}
.btn:hover{border-color:var(--c-ice);color:var(--c-ice)}
.btn.p{background:var(--c-coral);border-color:var(--c-coral);color:var(--c-void)}
.btn.p:hover{background:oklch(76% 0.15 35);color:var(--c-void)}
.btn:focus-visible{outline:2px solid var(--c-ice);outline-offset:2px}
.live{font:12px/1.6 var(--f-mono);color:var(--c-ink2);background:var(--c-code);border:1px solid var(--c-line);border-radius:9px;padding:10px 12px;margin-top:10px;word-break:break-all}
.score{display:flex;gap:10px;margin:12px 0;flex-wrap:wrap}
.score span{font:600 12.5px/1 var(--f-mono);padding:8px 10px;border-radius:8px;background:var(--c-panel2)}
.score .g{color:var(--c-good)}.score .b{color:var(--c-coral)}
.corp{display:flex;flex-direction:column;gap:5px;max-height:330px;overflow:auto}
.cr{display:grid;grid-template-columns:92px 1fr 62px;gap:8px;align-items:center;font:11.5px/1.45 var(--f-mono);padding:7px 9px;border:1px solid var(--c-line);border-radius:8px;color:var(--c-ink2)}
.cr .ty{font-size:10px;color:var(--c-mut)}
.cr .r{text-align:right;font-weight:700;font-size:10.5px;color:var(--c-mut)}
.cr.tp{border-color:var(--c-good)}.cr.tp .r{color:var(--c-good)}
.cr.fp{border-color:var(--c-coral)}.cr.fp .r{color:var(--c-coral)}
.cr.fn .r{color:var(--c-amber)}
.cr span{word-break:break-all}
.chal{display:flex;flex-direction:column;gap:6px;margin-top:12px}
.ch{display:grid;grid-template-columns:22px 1fr;gap:8px;font-size:13.5px;color:var(--c-ink2);align-items:start}
.ch i{width:18px;height:18px;border-radius:50%;border:1.5px dashed var(--c-rail);margin-top:2px}
.ch.done i{border:0;background:var(--c-good)}
.ch.done{color:var(--c-ink)}
.kq{display:flex;gap:8px}
.kq input{flex:1}
.hunts{display:flex;gap:6px;flex-wrap:wrap;margin:12px 0}
.hunts button{border:1px solid var(--c-line);background:var(--c-panel);color:var(--c-ink2);font:600 12px/1 var(--f-body);padding:8px 10px;border-radius:8px;cursor:pointer}
.hunts button.on{border-color:var(--c-ice);color:var(--c-ink)}
.hunts button.done{border-color:var(--c-good);color:var(--c-good)}
.task{font-size:14px;color:var(--c-ink2);background:var(--c-panel);border:1px solid var(--c-line);border-radius:10px;padding:10px 12px;margin-bottom:10px}
.task b{color:var(--c-ink)}
.ev{width:100%;border-collapse:collapse;font:11px/1.45 var(--f-mono);margin-top:10px}
.ev th,.ev td{padding:6px 8px;border-bottom:1px solid var(--c-line);text-align:left;white-space:nowrap}
.ev th{color:var(--c-mut);font-weight:500}
.ev tr.m td{opacity:.25}
.ev td.sv1{color:var(--c-crit)}.ev td.sv2{color:var(--c-coral)}.ev td.sv3{color:var(--c-amber)}
.hmsg{font:12px/1.5 var(--f-mono);margin-top:10px;min-height:18px}
.hmsg.ok{color:var(--c-good)}.hmsg.bad{color:var(--c-coral)}
.queue{display:flex;flex-direction:column;gap:8px}
.qa{display:grid;grid-template-columns:auto 1fr;gap:12px;background:var(--c-panel);border:1px solid var(--c-line);border-radius:12px;padding:12px}
.qa .sv{font:700 10px/1 var(--f-mono);padding:6px 7px;border-radius:6px;border:1px solid currentColor;align-self:start}
.qa .sv.c{color:var(--c-crit)}.qa .sv.h{color:var(--c-coral)}.qa .sv.m{color:var(--c-amber)}
.qa h5{margin:0 0 3px;font:700 14px/1.3 var(--f-disp)}
.qa p{margin:0;font:11.5px/1.5 var(--f-mono);color:var(--c-mut);word-break:break-all}
.qa .ac{display:flex;gap:6px;margin-top:8px;flex-wrap:wrap;align-items:center}
.qa .ac .btn{padding:7px 10px;font-size:12px}
.qa .fb{font:11.5px/1.45 var(--f-mono)}
.qa.closed{opacity:.6}
.agrid .wide{grid-column:1/-1}
.agrid>*,.lab>*{min-width:0}
@media(max-width:1100px){.agrid{grid-template-columns:1fr}.lab{grid-template-columns:1fr 1fr}}

/* gate */
.no-js #gate{display:none}
#gate{position:fixed;inset:0;z-index:90;background:var(--c-void);display:grid;place-items:center}
.js #gate.gone{opacity:0;transition:opacity .6s ease;pointer-events:none}
.gw{text-align:center}
.gw .gt{font:600 12px/1 var(--f-mono);color:var(--c-mut);letter-spacing:.2em;margin-bottom:18px}
.gw .gn{font:800 clamp(80px,16vw,180px)/.9 var(--f-disp);letter-spacing:-.04em;color:var(--c-ink);font-variant-numeric:tabular-nums}
.gw .gl{font:600 13px/1 var(--f-mono);color:var(--c-coral);letter-spacing:.24em;margin-top:14px}
.gw .gs{display:flex;gap:16px;justify-content:center;margin-top:28px;font:500 11.5px/1 var(--f-mono);color:var(--c-mut)}
.gw .gs span.on{color:var(--c-ink2)}
.gw .gs span::before{content:"\25CF ";color:var(--c-rail)}
.gw .gs span.on::before{color:var(--c-good)}
.gw .gk{margin-top:26px;font:500 10.5px/1 var(--f-mono);color:var(--c-mut)}
@media(prefers-reduced-motion:reduce){#gate{display:none}}
"""

BODY = r"""
<canvas id="bg" aria-hidden="true"></canvas>
<div class="shell">
<div class="scrim" id="scrim"></div>
<header class="top">
  <button class="ib" id="menu" type="button" aria-label="Menu (S)" title="Menu (S)" aria-expanded="false"><svg class="ic" viewBox="0 0 24 24"><path class="l1" d="M3 6h18"/><path class="l2" d="M3 12h18"/><path class="l3" d="M3 18h18"/></svg></button>
  <div class="brand"><span class="logo">SB</span><div><b>SecureBank SOC</b><small>SIEM lab · project · G.M.I</small></div></div>
  <nav class="modes" id="modes" aria-label="Modes">
    <button class="mode on" type="button" data-m="story">Story <kbd>1</kbd></button>
    <button class="mode" type="button" data-m="explore">Explore <kbd>2</kbd></button>
    <button class="mode" type="button" data-m="analyst">Analyst <kbd>3</kbd></button>
  </nav>
  <div class="tr">
    <button class="ach" id="achbtn" type="button" aria-label="Achievements"><span class="st">\u2605</span><span id="achn">0/8</span><span class="lbl">found</span></button>
    <div class="achpop" id="achpop"></div>
    <a class="ib home" href="../index.html" title="SIEM home" aria-label="SIEM home"><svg class="ic" viewBox="0 0 24 24"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/></svg></a>
  </div>
</header>
<div class="edge" id="edge" tabindex="0" role="button" aria-label="Show menu"><div class="sp"><i id="spf"></i></div></div>
<div class="ehint hide" id="ehint" aria-hidden="true">menu: hover the left edge, click <kbd>\u2630</kbd> or press <kbd>S</kbd> · modes <kbd>1</kbd><kbd>2</kbd><kbd>3</kbd></div>
<nav class="rail" id="rail" aria-label="Menu"></nav>
<div class="stage">
<!-- STORY -->
<main class="view on" id="v-story"><div class="wrap"><div class="panel">
 <section class="hero" id="s-top">
  <span class="tag"><i></i>Detection pipeline · validated end to end · May 2026</span>
  <h1>Attack in, <em>alert</em> out.</h1>
  <p class="sub">A SIEM deployment for SecureBank SA, a fictional bank\u2019s SOC: Suricata watches the traffic to a deliberately vulnerable web app, Filebeat ships every event to Elasticsearch, and Kibana Security turns matches into prioritised alerts. Built and run in a two-node WSL2 lab.</p>
  <div class="stats">
   <div class="stat"><b class="co" data-count="1321">1,321</b><span>Kibana Security alerts</span></div>
   <div class="stat"><b data-count="9080" data-plus="1">9,080+</b><span>events indexed</span></div>
   <div class="stat"><b data-count="1644">1,644</b><span>prebuilt detection rules</span></div>
   <div class="stat"><b data-count="50154">50,154</b><span>Suricata rules enabled</span></div>
  </div>
  <div class="meta"><span>Elastic <b>8.19.15</b></span><span>Wazuh <b>4.14.5</b></span><span>Suricata <b>8.0.3</b></span><span>Target <b>DVWA · 172.17.0.2</b></span><span>Scope <b>academic lab · authorised</b></span></div>
  <div class="picker">
   <button class="pick" type="button" data-go="story-arch"><div class="ph"><b>Story</b><kbd>1</kbd></div><p>Scroll the lab from architecture to evidence. Replay four attacks through the pipeline.</p></button>
   <button class="pick" type="button" data-go="explore"><div class="ph"><b>Explore</b><kbd>2</kbd></div><p>Click through the architecture map and read the real config and rule files.</p></button>
   <button class="pick" type="button" data-go="analyst"><div class="ph"><b>Analyst</b><kbd>3</kbd></div><p>Work the console: triage alerts, hunt with KQL, and try to slip payloads past the rules.</p></button>
  </div>
 </section>

 <section class="sec" id="s-arch">
  <div class="kick">01 · ARCHITECTURE</div><h2>Two Linux nodes, one target, one pipeline.</h2>
  <p class="lede">The original SecureBank specification called for four VMware VMs. The lab rebuilds the same logical design on two WSL2 nodes and a Docker container. Switch views and click any component.</p>
  <div class="archbar"><div class="seg" id="archseg"><button type="button" class="on" data-a="built">As built (WSL2)</button><button type="button" data-a="spec">Original spec (4 VMs)</button></div></div>
  <div class="arch"><div class="map" id="map"></div><div class="info" id="info"></div></div>
 </section>

 <section class="sec" id="s-pipe">
  <div class="kick">02 · PIPELINE REPLAY</div><h2>Follow one request from attacker to alert.</h2>
  <p class="lede">Pick an attack that was run against DVWA. The replay applies the five real Suricata signatures to the request exactly as Suricata sees it, then follows the event through Filebeat, Elasticsearch and the Kibana rules.</p>
  <div class="atk" id="atk"></div>
  <div class="req" id="reqline"></div>
  <div class="lane" id="lane"></div>
  <div class="verdict" id="pverdict">Pick an attack, then press <b>Replay</b>.</div>
  <div style="margin-top:12px;display:flex;gap:10px;flex-wrap:wrap"><button class="btn p" id="replay" type="button">Replay</button><button class="btn" id="seeeve" type="button">Show the eve.json event</button></div>
  <div class="eve" id="evebox"></div>
 </section>

 <section class="sec" id="s-evid">
  <div class="kick">03 · EVIDENCE</div><h2>Captured live from the running Kibana.</h2>
  <p class="lede">Click a numbered marker to read what it shows, or the image to enlarge it.</p>
  <div class="shots">
   <figure class="shot" style="margin:0"><div class="fr" data-img="a"><img alt="Kibana Security alerts view: 1,321 alerts, 2 critical, over 1,000 high" src="data:image/png;base64,__IMGA__"></div><div class="hsnote" id="hsn-a"><b>\u2192</b>Four markers on this capture.</div><figcaption class="cap"><b>Security \u2192 Alerts</b>1,321 open alerts from the four custom rules, 18 May 2026.</figcaption></figure>
   <figure class="shot" style="margin:0"><div class="fr" data-img="r"><img alt="Kibana detection rules: 1,644 installed Elastic rules" src="data:image/png;base64,__IMGR__"></div><div class="hsnote" id="hsn-r"><b>\u2192</b>Two markers on this capture.</div><figcaption class="cap"><b>Security \u2192 Rules</b>1,644 Elastic prebuilt rules installed through the Detection Engine API.</figcaption></figure>
  </div>
  <div class="facts">
   <div class="fact"><b>yellow</b>cluster status: one node, so replicas stay unassigned (expected)</div>
   <div class="fact"><b>40</b>active shards</div>
   <div class="fact"><b>97.56%</b>active shards percent</div>
   <div class="fact"><b>66,057</b>ET Open rules downloaded, 50,154 enabled after filtering</div>
  </div>
 </section>

 <section class="sec" id="s-det">
  <div class="kick">04 · DETECTIONS</div><h2>Five signatures, four rules, and two that never fired.</h2>
  <p class="lede">Suricata runs the ET Open ruleset plus five custom signatures aimed at DVWA. Kibana Security runs four custom rules over the indexed alerts.</p>
  <div class="sigs" id="sigs"></div>
  <div class="note"><b>Why two signatures stayed silent.</b> The script-tag and semicolon signatures look for URL-encoded text (<code>%3Cscript%3E</code>, <code>127.0.0.1%3B</code>) in <code>http_uri</code>. Suricata decodes the URI before that buffer is inspected, so the encoded bytes never appear there. The fix is to match the decoded text (<code>&lt;script</code>) in <code>http.uri</code>, or the encoded text in <code>http.uri.raw</code>. The command-injection request is also a POST, so its payload sits in the request body, which a URI rule never sees; the body is inspected as sent, so the original encoded <code>127.0.0.1%3B</code> works there. Verified by replaying a capture of the lab requests through Suricata 8.0.3 (<code>tests/check_signatures.sh</code>). Try the fixes in Analyst mode.</div>
  <div class="krs" id="krs"></div>
  <div class="math"><span>1,135 Suricata Attack</span>+<span>184 XSS</span>+<span>2 SQL Injection</span>=<span class="eq">1,321 alerts</span></div>
  <p style="margin-top:14px;font-size:14.5px">Kibana counts one alert per rule match, so the totals add up per rule.</p>
 </section>

 <section class="sec" id="s-dev">
  <div class="kick">05 · DEVIATIONS</div><h2>What changed from the specification, and why.</h2>
  <div class="tw"><table class="tbl"><tr><th>ORIGINAL</th><th>AS BUILT</th><th>REASON</th></tr>
   <tr><td><b>pfSense</b> (FreeBSD VM)</td><td>Suricata on <code>docker0</code></td><td>pfSense needs a hypervisor VM, which WSL2 does not provide. Suricata on the Docker bridge sees all traffic to the target.</td></tr>
   <tr><td><b>VM-SIEM</b> (Ubuntu 20.04)</td><td>Kali WSL2 node</td><td>Same Linux userland; Elasticsearch, Kibana and Filebeat install from the same APT repositories.</td></tr>
   <tr><td><b>VM-WEB</b> (Ubuntu + DVWA)</td><td>DVWA Docker container</td><td>Same PHP/MySQL application with a simpler lifecycle, at 172.17.0.2.</td></tr>
   <tr><td><b>Kali VM</b> (attacker)</td><td>Kali WSL2 node</td><td>Same toolset, no functional difference for the lab.</td></tr>
   <tr><td><b>netplan</b> interfaces</td><td>WSL2 virtual networking</td><td>WSL2 manages addressing; <code>eth0</code> stands in for <code>ens33</code>/<code>ens38</code>.</td></tr>
  </table></div>
 </section>

 <section class="sec" id="s-iss">
  <div class="kick">06 · KNOWN ISSUES</div><h2>Limits, stated plainly.</h2>
  <div class="issues">
   <div class="iss"><span class="k">EXPECTED</span><b>Cluster status yellow</b><p>A single-node cluster cannot place replica shards. All primaries are active; functionality is unaffected.</p></div>
   <div class="iss"><span class="k">PARTIAL</span><b>Wazuh agent on the target</b><p>The agent package conflicted with the manager on the Debian node. Agent 001 is registered, but agent-to-manager traffic was not completed. Suricata covers the network side.</p></div>
   <div class="iss"><span class="k">NOT INSTALLED</span><b>Wazuh Kibana plugin</b><p>Wazuh alerts remain reachable through a standard <code>wazuh-alerts-*</code> data view; the dedicated dashboards are left for the next iteration.</p></div>
  </div>
 </section>

 <section class="sec" id="s-rep">
  <div class="kick">07 · REPRODUCE</div><h2>Rebuild the lab.</h2>
  <p class="lede">The configuration, rules and scripts live next to this page in the repository, with every password and key replaced by a placeholder.</p>
  <div class="steps">
   <div class="step"><b>Elasticsearch</b><p>Install 8.19 from the Elastic APT repository, then set passwords with <code>elasticsearch-reset-password -u elastic</code> and <code>-u kibana_system</code>.</p></div>
   <div class="step"><b>Kibana</b><p>Point <code>kibana.yml</code> at Elasticsearch as <code>kibana_system</code>, set the saved-objects encryption key, disable telemetry.</p></div>
   <div class="step"><b>Suricata</b><p>Run <code>suricata-update</code> for ET Open, add <code>local.rules</code>, capture on <code>docker0</code>, validate with <code>suricata -T</code>.</p></div>
   <div class="step"><b>Filebeat</b><p>Read <code>eve.json</code> and ship to the <code>siem-lab-*</code> index; confirm with <code>filebeat test output</code>.</p></div>
   <div class="step"><b>Kibana Security</b><p>Install prebuilt rules through the Detection Engine API, then import the four rules from <code>detection-rules/</code>.</p></div>
   <div class="step"><b>Wazuh</b><p>Install the manager on the second node and register the target as an agent.</p></div>
  </div>
 </section>
 <footer class="foot"><span>SecureBank SA is a fictional organisation used for an academic lab. All traffic targeted a deliberately vulnerable app in an isolated lab.</span><span>Signed G.M.I · <a href="../course/index.html">SIEM course</a></span></footer>
</div></div></main>

<!-- EXPLORE -->
<main class="view" id="v-explore"><div class="wrap">
 <div class="panel" style="margin-bottom:22px"><section class="sec" style="border:0">
  <div class="kick">EXPLORE · MAP</div><h2>The lab, component by component.</h2>
  <div class="archbar"><div class="seg" id="archseg2"><button type="button" class="on" data-a="built">As built (WSL2)</button><button type="button" data-a="spec">Original spec (4 VMs)</button></div></div>
  <div class="arch"><div class="map" id="map2"></div><div class="info" id="info2"></div></div>
 </section></div>
 <div class="panel"><div class="exgrid"><div class="tree" id="tree"></div><div class="viewer" id="viewer"></div></div></div>
</div></main>

<!-- ANALYST -->
<main class="view" id="v-analyst"><div class="wrap"><div class="panel"><section class="sec" style="border:0">
 <div class="kick">ANALYST CONSOLE</div><h2>Sit in the SOC chair.</h2>
 <p class="lede">Three exercises built on the lab. The rule lab applies Suricata-style matching to real DVWA payloads; the queue and the hunt use a replay sample shaped like the lab\u2019s alerts.</p>
 <div class="agrid">
  <div class="card wide"><h3>Rule lab: beat the blind spots</h3><p class="cm">Write one content match, choose the buffer Suricata inspects, and run it against nine attacks and six harmless requests.</p>
   <div class="lab"><input type="text" id="lc" spellcheck="false" aria-label="content" value="%3Cscript%3E"><select id="lbuf" aria-label="buffer"><option value="uri">http.uri</option><option value="raw">http.uri.raw</option><option value="body">http.request_body</option></select><label><input type="checkbox" id="lnc" checked style="accent-color:oklch(71% 0.17 32)"> nocase</label><button class="btn p" id="lrun" type="button">Run</button></div>
   <div class="live" id="lrule"></div>
   <div class="score" id="lscore"></div>
   <div class="agrid" style="gap:14px"><div class="corp" id="lcorp"></div><div><div class="chal" id="lchal"></div></div></div>
  </div>
  <div class="card"><h3>Alert queue</h3><p class="cm">Decide each alert: real attack, or noise to close and tune.</p><div class="queue" id="queue"></div><div class="hmsg" id="qmsg"></div></div>
  <div class="card"><h3>Threat hunt</h3><p class="cm">Answer each question with one KQL query over 24 replayed events.</p>
   <div class="hunts" id="hunts"></div><div class="task" id="htask"></div>
   <div class="kq"><input id="hq" spellcheck="false" aria-label="KQL query" placeholder="alert.signature:*SQLi*"><button class="btn p" id="hgo" type="button">Run</button></div>
   <div class="hmsg" id="hmsg"></div><div class="tw"><table class="ev" id="hev"></table></div></div>
 </div>
</section></div></div></main>
</div>
</div>
<div class="lb" id="lb" role="dialog" aria-label="Enlarged screenshot"><img id="lbimg" alt=""></div>
<div class="toast" id="toast"><span class="m">\u2605</span><div><b id="tt"></b><span id="ts"></span></div></div>
<div id="gate" aria-hidden="true"><div class="gw"><div class="gt">SECUREBANK SA · SOC</div><div class="gn" id="gn">0</div><div class="gl">ALERTS RAISED</div><div class="gs" id="gs"><span>suricata</span><span>filebeat</span><span>elasticsearch</span><span>kibana</span></div><div class="gk">press enter or click to skip</div></div></div>
"""

JS = r"""
document.documentElement.classList.remove("no-js");document.documentElement.classList.add("js");
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var reduce=matchMedia("(prefers-reduced-motion: reduce)").matches,desk=matchMedia("(min-width:1000px)");
var cs=getComputedStyle(document.documentElement);function col(n){return cs.getPropertyValue(n).trim()}
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")}
function escA(s){return esc(s).replace(/"/g,"&quot;")}
var FILES=__FILES__;

/* ---- background: alert pulses in the gutters ---- */
(function(){var cv=$("#bg"),ctx=cv.getContext("2d"),DPR=Math.min(devicePixelRatio||1,2),W,H,raf=null,P=[],last=0;
  function rs(){W=cv.width=Math.round(innerWidth*DPR);H=cv.height=Math.round(innerHeight*DPR);cv.style.width=innerWidth+"px";cv.style.height=innerHeight+"px";}rs();addEventListener("resize",rs,{passive:true});
  function spawn(t){var side=Math.random()<.5,gx=side?Math.random()*.11:1-Math.random()*.11;P.push({x:gx*W,y:(.12+Math.random()*.82)*H,t0:t,life:5200+Math.random()*2600,max:(130+Math.random()*120)*DPR,c:Math.random()<.68?"--c-coral":"--c-ice"});}
  function fr(t){ctx.clearRect(0,0,W,H);if(t-last>900&&P.length<7){spawn(t);last=t;}ctx.globalCompositeOperation="lighter";
    P=P.filter(function(p){var k=(t-p.t0)/p.life;if(k>=1)return false;var r=p.max*(.15+k*.85),a=(1-k)*.22;
      var g=ctx.createRadialGradient(p.x,p.y,r*.55,p.x,p.y,r);g.addColorStop(0,"transparent");g.addColorStop(.82,col(p.c));g.addColorStop(1,"transparent");
      ctx.globalAlpha=a;ctx.fillStyle=g;ctx.beginPath();ctx.arc(p.x,p.y,r,0,Math.PI*2);ctx.fill();
      var g2=ctx.createRadialGradient(p.x,p.y,0,p.x,p.y,r*.5);g2.addColorStop(0,col(p.c));g2.addColorStop(1,"transparent");ctx.globalAlpha=a*.45;ctx.fillStyle=g2;ctx.beginPath();ctx.arc(p.x,p.y,r*.5,0,Math.PI*2);ctx.fill();return true;});
    ctx.globalCompositeOperation="source-over";ctx.globalAlpha=1;if(!reduce)raf=requestAnimationFrame(fr);}
  if(reduce){spawn(0);spawn(0);fr(1200);}else raf=requestAnimationFrame(fr);
  document.addEventListener("visibilitychange",function(){if(document.hidden){if(raf)cancelAnimationFrame(raf),raf=null}else if(!raf&&!reduce)raf=requestAnimationFrame(fr)});
})();

/* ---- achievements ---- */
var ACH=[["modes","All three modes","Opened Story, Explore and Analyst."],["replay","Full replay","Replayed all four attacks through the pipeline."],["evidence","Evidence reader","Read every marker on both captures."],["blind","Spotted the blind spot","Saw why two signatures never fired."],["script","Script tag, fixed","Made a rule catch the encoded <script> payload."],["body","Into the body","Caught the command injection in the POST body."],["clean","Zero noise","Caught 2+ XSS payloads with no false positive."],["hunter","Hunter","Solved all three KQL hunts."]];
var got={};try{(JSON.parse(localStorage.getItem("siem_project_ach")||"[]")).forEach(function(k){got[k]=1})}catch(e){}
function renderAch(){var n=ACH.filter(function(a){return got[a[0]]}).length;$("#achn").textContent=n+"/"+ACH.length;
  $("#achpop").innerHTML='<h4>Achievements \u00b7 '+n+' of '+ACH.length+'</h4>'+ACH.map(function(a){return '<div class="a'+(got[a[0]]?' got':'')+'"><span class="m">'+(got[a[0]]?'\u2605':'')+'</span><div><b>'+esc(a[1])+'</b>'+esc(a[2])+'</div></div>'}).join("");}
var toastT;function earn(k){if(got[k])return;got[k]=1;try{localStorage.setItem("siem_project_ach",JSON.stringify(Object.keys(got)))}catch(e){}renderAch();
  var a=ACH.filter(function(x){return x[0]===k})[0];$("#tt").textContent=a[1];$("#ts").textContent=a[2];var t=$("#toast");t.classList.add("show");clearTimeout(toastT);toastT=setTimeout(function(){t.classList.remove("show")},3200);}
$("#achbtn").addEventListener("click",function(e){e.stopPropagation();$("#achpop").classList.toggle("show")});
document.addEventListener("click",function(e){if(!e.target.closest("#achpop,#achbtn"))$("#achpop").classList.remove("show")});

/* ---- modes ---- */
var MODE="story",seen={};
function setMode(m,anchor){MODE=m;$$(".mode").forEach(function(b){b.classList.toggle("on",b.getAttribute("data-m")===m)});
  $$(".view").forEach(function(v){v.classList.toggle("on",v.id==="v-"+m)});seen[m]=1;if(seen.story&&seen.explore&&seen.analyst)earn("modes");
  renderRail();closeRail();spine();if(anchor){var el=$("#"+anchor);if(el)el.scrollIntoView({behavior:reduce?"auto":"smooth"});}}
$$(".mode").forEach(function(b){b.addEventListener("click",function(){setMode(b.getAttribute("data-m"))})});
$$(".pick").forEach(function(b){b.addEventListener("click",function(){var g=b.getAttribute("data-go");if(g==="story-arch")setMode("story","s-arch");else setMode(g);})});

/* ---- menu: button, left edge, S key ---- */
var RM="sticky",ot,ct;
var SEC=[["s-top","Overview"],["s-arch","Architecture"],["s-pipe","Pipeline replay"],["s-evid","Evidence"],["s-det","Detections"],["s-dev","Deviations"],["s-iss","Known issues"],["s-rep","Reproduce"]];
function renderRail(){var h='<h5>MODES</h5>'+[["story","Story","1"],["explore","Explore","2"],["analyst","Analyst","3"]].map(function(m){return '<button type="button" class="'+(MODE===m[0]?'on':'')+'" data-mode="'+m[0]+'"><span class="d"></span>'+m[1]+'<kbd>'+m[2]+'</kbd></button>'}).join("");
  h+='<h5>STORY SECTIONS</h5>'+SEC.map(function(s){return '<button type="button" data-sec="'+s[0]+'"><span class="d"></span>'+s[1]+'</button>'}).join("");
  h+='<h5>MORE</h5><button type="button" data-link="../course/index.html"><span class="d"></span>SIEM course</button><button type="button" data-link="../index.html"><span class="d"></span>SIEM home</button>';
  var r=$("#rail");r.innerHTML=h;
  $$("button",r).forEach(function(b){b.addEventListener("click",function(){var m=b.getAttribute("data-mode"),s=b.getAttribute("data-sec"),l=b.getAttribute("data-link");if(m)setMode(m);else if(s)setMode("story",s);else if(l)location.href=l;})});}
function isOpen(){return $("#rail").classList.contains("open")}
function sync(){var o=isOpen();$("#scrim").classList.toggle("show",o&&RM!=="hover");$("#menu").classList.toggle("on",o);$("#menu").setAttribute("aria-expanded",o?"true":"false");}
function openRail(m){clearTimeout(ct);clearTimeout(ot);RM=m;$("#rail").classList.add("open");sync();hint(false);}
function closeRail(){clearTimeout(ot);clearTimeout(ct);$("#rail").classList.remove("open");RM="sticky";sync();}
function toggleRail(){if(isOpen()&&RM==="sticky")closeRail();else openRail("sticky");}
$("#menu").addEventListener("click",toggleRail);$("#scrim").addEventListener("click",closeRail);
var edge=$("#edge"),rail=$("#rail");
edge.addEventListener("mouseenter",function(){if(!desk.matches||isOpen())return;ot=setTimeout(function(){openRail("hover")},150);});
edge.addEventListener("mouseleave",function(){clearTimeout(ot);if(RM==="hover")ct=setTimeout(closeRail,300);});
rail.addEventListener("mouseenter",function(){clearTimeout(ct);clearTimeout(ot);});
rail.addEventListener("mouseleave",function(){if(RM==="hover")ct=setTimeout(closeRail,300);});
edge.addEventListener("click",toggleRail);edge.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();toggleRail();}});
document.addEventListener("keydown",function(e){var t=e.target.tagName;if(t==="TEXTAREA"||t==="INPUT"||t==="SELECT"||e.ctrlKey||e.metaKey||e.altKey)return;
  if(e.key==="s"||e.key==="S"){e.preventDefault();toggleRail();}else if(e.key==="1")setMode("story");else if(e.key==="2")setMode("explore");else if(e.key==="3")setMode("analyst");
  else if(e.key==="Escape"){closeRail();$("#lb").classList.remove("show");$("#achpop").classList.remove("show");}});
function spine(){var v=$(".view.on");if(!v)return;var m=v.scrollHeight-v.clientHeight;$("#spf").style.transform="scaleY("+(m>0?Math.min(1,v.scrollTop/m):1)+")";}
$$(".view").forEach(function(v){v.addEventListener("scroll",spine,{passive:true})});addEventListener("resize",spine,{passive:true});
function hint(on){$("#ehint").classList.toggle("hide",!on)}
function firstHint(){var s=false;try{s=localStorage.getItem("siem_project_hint")==="1";localStorage.setItem("siem_project_hint","1")}catch(e){}if(!s&&desk.matches){setTimeout(function(){hint(true)},700);setTimeout(function(){hint(false)},7000);}}

/* ---- architecture ---- */
var ARCH={built:[
  {z:"KALI WSL2 NODE \u00b7 172.22.157.20",n:[
    {id:"es",t:"Elasticsearch",s:"8.19.15 \u00b7 :9200",d:"Single-node cluster with security on by default in 8.x. Passwords for elastic and kibana_system set with elasticsearch-reset-password. Stores every shipped event in siem-lab-*.",kv:[["port","9200 (HTTPS, auth)"],["status","yellow: replicas unassigned on one node"],["shards","40 active \u00b7 97.56%"]]},
    {id:"kb",t:"Kibana",s:"8.19.15 \u00b7 :5601",d:"Connects to Elasticsearch as kibana_system, telemetry off, saved-objects encryption key set, runs as the kibana service user rather than root. Hosts Security: 1,644 prebuilt rules and four custom rules.",kv:[["port","5601"],["data view","siem-lab-* \u00b7 @timestamp"],["rules","1,644 prebuilt + 4 custom"]]},
    {id:"fb",t:"Filebeat",s:"8.19.15",d:"Tails Suricata\u2019s eve.json and ships each event to Elasticsearch within seconds, into a custom-templated index. Index lifecycle management is off for the lab.",kv:[["input","eve.json"],["output","siem-lab-*"],["shipped","9,080+ events"]]},
    {id:"su",t:"Suricata IDS",s:"8.0.3 \u00b7 docker0",d:"Captures on the Docker bridge, so it sees every request to the target container. ET Open via suricata-update plus five custom signatures. Writes alerts to eve.json.",kv:[["interface","docker0"],["rules","66,057 downloaded \u00b7 50,154 enabled"],["custom","5 signatures, sid 91000xx"]]}]},
  {z:"DOCKER CONTAINER ON KALI \u00b7 172.17.0.2",n:[
    {id:"dv",t:"DVWA target",s:"PHP \u00b7 Apache \u00b7 MySQL",d:"Damn Vulnerable Web Application at security level low: the deliberately vulnerable target for XSS, SQL injection, file inclusion and command injection.",kv:[["address","172.17.0.2:80"],["level","low (lab mode)"],["agent","Wazuh agent 001 registered"]]}]},
  {z:"DEBIAN WSL2 NODE \u00b7 172.22.157.21",n:[
    {id:"wz",t:"Wazuh manager",s:"4.14.5 \u00b7 :1514",d:"All core services running: analysisd, remoted, syscheckd, logcollector, monitord, modulesd, db, execd and authd. The target is registered as agent 001.",kv:[["events","1514/tcp"],["agent","001 \u00b7 dvwa-target"],["state","agent link partial"]]},
    {id:"s2",t:"Suricata IDS",s:"eth0",d:"A second sensor on the Debian node\u2019s interface with 49,838 rules loaded.",kv:[["interface","eth0"],["rules","49,838"]]}]}],
 spec:[
  {z:"VMWARE \u00b7 LAN 192.168.1.0/24",n:[
    {id:"pf",t:"pfSense",s:"FreeBSD \u00b7 firewall + Suricata",d:"Firewall and IDS between WAN and LAN in the specification. Replaced by Suricata on docker0: WSL2 cannot run a FreeBSD VM.",kv:[["as built","Suricata on docker0"]],gone:1},
    {id:"vs",t:"VM-SIEM",s:"Ubuntu 20.04",d:"Elasticsearch, Kibana, Wazuh manager and Filebeat on one VM in the specification. Rebuilt on the Kali WSL2 node, with the Wazuh manager on the Debian node.",kv:[["as built","Kali + Debian WSL2 nodes"]],gone:1},
    {id:"vw",t:"VM-WEB",s:"Ubuntu + DVWA",d:"The target web server in the specification. Rebuilt as a DVWA Docker container.",kv:[["as built","DVWA container 172.17.0.2"]],gone:1},
    {id:"ka",t:"Kali VM",s:"attacker",d:"The attacker machine in the specification. Rebuilt as the Kali WSL2 node.",kv:[["as built","Kali WSL2 node"]],gone:1}]}]};
function archInit(mapSel,infoSel,segSel){var view="built",cur=null;
  function draw(){var Z=ARCH[view];$(mapSel).innerHTML=Z.map(function(z){return '<div class="zone"><div class="zl"><span>'+esc(z.z)+'</span></div><div class="nodes">'+z.n.map(function(n){return '<button type="button" class="node'+(n.gone?' gone':'')+(cur===n.id?' on':'')+'" data-id="'+n.id+'">'+esc(n.t)+'<small>'+esc(n.s)+'</small></button>'}).join("")+'</div></div>'}).join("")
      +(view==="built"?'<div class="zl" style="font:500 11px/1.5 var(--f-mono);color:var(--c-mut);margin-top:6px">flow: attacker \u2192 DVWA \u2192 Suricata (docker0) \u2192 eve.json \u2192 Filebeat \u2192 Elasticsearch \u2192 Kibana Security</div>':'<div class="zl" style="font:500 11px/1.5 var(--f-mono);color:var(--c-mut);margin-top:6px">struck through: replaced in the WSL2 build</div>');
    $$(".node",$(mapSel)).forEach(function(b){b.addEventListener("click",function(){show(b.getAttribute("data-id"))})});}
  function find(id){var r=null;Object.keys(ARCH).forEach(function(k){ARCH[k].forEach(function(z){z.n.forEach(function(n){if(n.id===id)r=n})})});return r;}
  function show(id){cur=id;var n=find(id);$(infoSel).innerHTML='<h3>'+esc(n.t)+'</h3><div class="v">'+esc(n.s)+'</div><p>'+esc(n.d)+'</p><dl>'+n.kv.map(function(k){return '<dt>'+esc(k[0])+'</dt><dd>'+esc(k[1])+'</dd>'}).join("")+'</dl>';draw();}
  $$("button",$(segSel)).forEach(function(b){b.addEventListener("click",function(){view=b.getAttribute("data-a");$$("button",$(segSel)).forEach(function(x){x.classList.toggle("on",x===b)});show(ARCH[view][0].n[0].id);})});
  show(view==="built"?"su":"pf");}

/* ---- the five real signatures ---- */
var SIGS=[{sid:9100001,msg:"LAB XSS script tag",c:"%3Cscript%3E",nc:1,hits:0,blind:1,why:"Encoded bytes matched against the decoded URI buffer."},
  {sid:9100005,msg:"LAB XSS alert",c:"alert",nc:1,hits:183,why:"Matches alert() in the decoded URI. Broad: any URI containing the word fires."},
  {sid:9100002,msg:"LAB SQLi UNION",c:"UNION",nc:1,hits:2,why:"Matches the UNION keyword of UNION-based injection."},
  {sid:9100004,msg:"LAB LFI traversal",c:"../",nc:0,hits:0,why:"Matches ../ in the URI. No traversal hits were recorded in the evidence window."},
  {sid:9100006,msg:"LAB RCE semicolon",c:"127.0.0.1%3B",nc:1,hits:0,blind:1,why:"Encoded semicolon in the URI buffer, and DVWA sends this payload in a POST body."}];
function pct(s){return s.replace(/%([0-9a-fA-F]{2})/g,function(m,h){return String.fromCharCode(parseInt(h,16))})}
function hasC(hay,c,nc){return nc?hay.toLowerCase().indexOf(c.toLowerCase())>=0:hay.indexOf(c)>=0}
function sigHits(req){var uri=pct(req.uri);return SIGS.filter(function(s){return hasC(uri,s.c,s.nc)});}
$("#sigs").innerHTML=SIGS.map(function(s){return '<div class="sig'+(s.blind?' blind':'')+'"><div class="sh"><b>'+esc(s.msg)+'</b><span class="hits '+(s.hits?'hot':'zero')+'">'+(s.hits?s.hits+' hits':'0 hits')+'</span></div><code>content:"'+esc(s.c)+'";'+(s.nc?' nocase;':'')+' http_uri; sid:'+s.sid+';</code><p>'+esc(s.why)+'</p></div>'}).join("");
var KR=[["c","SecureBank \u2014 SQL Injection","alert.signature:*SQLi*",2],["h","SecureBank \u2014 XSS Attack","alert.signature:*XSS*",184],["h","SecureBank \u2014 Suricata Attack Detected","every Suricata alert",1135],["c","SecureBank \u2014 RCE Attempt","alert.signature:*RCE*",0]];
$("#krs").innerHTML=KR.map(function(k){return '<div class="kr"><span class="sev '+k[0]+'">'+(k[0]==="c"?"CRITICAL":"HIGH")+'</span><b>'+esc(k[1])+'</b><code>'+esc(k[2])+'</code><span class="n">'+k[3].toLocaleString("en-US")+'<small>alerts</small></span></div>'}).join("");
(function(){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){earn("blind");io.disconnect();}})},{threshold:.35});io.observe($("#s-det .note"));})();

/* ---- pipeline replay ---- */
var ATK=[
 {id:"xss",l:"Reflected XSS",m:"GET",uri:"/vulnerabilities/xss_r/?name=%3Cscript%3Ealert(1)%3C%2Fscript%3E",body:""},
 {id:"sqli",l:"UNION SQL injection",m:"GET",uri:"/vulnerabilities/sqli/?id=1%27%20UNION%20SELECT%20user%2Cpassword%20FROM%20users%23&Submit=Submit",body:""},
 {id:"lfi",l:"File inclusion",m:"GET",uri:"/vulnerabilities/fi/?page=..%2F..%2F..%2F..%2Fetc%2Fpasswd",body:""},
 {id:"rce",l:"Command injection",m:"POST",uri:"/vulnerabilities/exec/",body:"ip=127.0.0.1%3Bid&Submit=Submit"}];
var HOPS=[["Request","attacker \u2192 172.17.0.2"],["Suricata","docker0 \u00b7 5 custom sigs"],["eve.json","alert record"],["Filebeat","ship"],["Elasticsearch","siem-lab-*"],["Kibana rule","Security alert"]];
var curA=ATK[0],replayed={};
function drawAtk(){$("#atk").innerHTML=ATK.map(function(a){return '<button type="button" class="'+(a===curA?'on':'')+'" data-a="'+a.id+'">'+esc(a.l)+'</button>'}).join("");
  $$("#atk button").forEach(function(b){b.addEventListener("click",function(){curA=ATK.filter(function(a){return a.id===b.getAttribute("data-a")})[0];drawAtk();resetLane();})});
  $("#reqline").innerHTML='<b>'+curA.m+'</b> '+esc(curA.uri)+(curA.body?'<br><b>body</b> '+esc(curA.body):'')+'<br><span style="color:var(--c-mut)">decoded URI \u2192 '+esc(pct(curA.uri))+'</span>';}
function resetLane(){$("#lane").innerHTML=HOPS.map(function(h){return '<div class="hop"><h4>'+h[0]+'</h4><div class="w">'+h[1]+'</div><div class="o"></div></div>'}).join("");$("#pverdict").innerHTML="Press <b>Replay</b> to send the request.";$("#evebox").innerHTML="";}
function kibanaFor(sig){var r=["SecureBank \u2014 Suricata Attack Detected (high)"];if(/XSS/.test(sig))r.push("SecureBank \u2014 XSS Attack (high)");if(/SQLi/.test(sig))r.push("SecureBank \u2014 SQL Injection (critical)");if(/RCE/.test(sig))r.push("SecureBank \u2014 RCE Attempt (critical)");return r;}
function eveFor(a,s){return JSON.stringify({timestamp:"2026-05-18T03:44:38.281+0000",event_type:"alert",src_ip:"172.17.0.1",dest_ip:"172.17.0.2",dest_port:80,proto:"TCP",http:{http_method:a.m,url:pct(a.uri),hostname:"172.17.0.2"},alert:{action:"allowed",signature_id:s.sid,signature:s.msg,severity:2}},null,2);}
function hl(code){return esc(code).replace(/(&quot;|")([^"\n]*?)("|&quot;)(\s*:)/g,'<span class="t-k">"$2"</span>$4').replace(/:\s"([^"\n]*)"/g,': <span class="t-s">"$1"</span>').replace(/:\s(\d+)/g,': <span class="t-n">$1</span>');}
var running=false;
$("#replay").addEventListener("click",function(){if(running)return;running=true;resetLane();var hs=$$("#lane .hop"),m=sigHits(curA),i=0;
  function set(k,cls,txt){hs[k].className="hop "+cls;$(".o",hs[k]).innerHTML=txt;}
  (function step(){
    if(i===0){set(0,"on",curA.m+" sent");}
    else if(i===1){if(m.length){set(0,"ok",curA.m+" sent");set(1,"al","match: "+m.map(function(s){return esc(s.msg)+" ("+s.sid+")"}).join(", "));}
      else{set(0,"ok",curA.m+" sent");set(1,"miss","no custom signature matched");$("#pverdict").innerHTML=curA.id==="rce"?"<b>Missed by the custom signatures.</b> The payload rides in the POST body, and the RCE signature looks for an encoded semicolon in the URI. Neither condition can hold. Fix it in Analyst \u2192 Rule lab.":"<b>No custom signature matched</b> for this request.";replayed[curA.id]=1;checkReplay();running=false;return;}}
    else if(i===2){set(1,"ok",$(".o",hs[1]).innerHTML);set(2,"on","event_type: alert");}
    else if(i===3){set(2,"ok","event_type: alert");set(3,"on","shipped in seconds");}
    else if(i===4){set(3,"ok","shipped in seconds");set(4,"on","indexed \u00b7 searchable");}
    else if(i===5){set(4,"ok","indexed \u00b7 searchable");var k=kibanaFor(m[0].msg);set(5,"al",k.map(esc).join("<br>"));
      $("#pverdict").innerHTML="<b>Alert raised.</b> "+esc(m[0].msg)+" fired on the decoded URI; Kibana promoted it under "+k.length+" rule"+(k.length>1?"s":"")+", which is why totals add up per rule."+(curA.id==="lfi"?" The traversal was URL-encoded, but Suricata decodes the URI first, so ../ still matched.":"");
      replayed[curA.id]=1;checkReplay();running=false;return;}
    i++;setTimeout(step,reduce?0:520);})();});
function checkReplay(){if(ATK.every(function(a){return replayed[a.id]}))earn("replay");}
$("#seeeve").addEventListener("click",function(){var m=sigHits(curA);if(!m.length){$("#evebox").innerHTML='<div class="note">No alert record: nothing matched, so eve.json logs this request only as an <code>event_type: http</code> record.</div>';return;}
  $("#evebox").innerHTML='<div class="code"><div class="ch"><span>eve.json \u00b7 shape of the alert record</span><span>fields as Suricata writes them</span></div><pre>'+hl(eveFor(curA,m[0]))+'</pre></div>';});

/* ---- evidence hotspots ---- */
var HS={a:[[44,47,"Severity levels: 2 critical (the SQL injection rule) and over 1,000 high."],[76,49,"Alerts by rule name: Suricata Attack 1k+, XSS Attack 184, SQL Injection 2."],[23,71,"1,321 alerts in the table: one per rule match."],[48,79,"Timestamps on 18 May 2026: the most recent hits are the critical SQL injection rule."]],
        r:[[30,35,"Installed Rules: 1,644 Elastic prebuilt rules, loaded through the Detection Engine API."],[86,46,"Custom rules (0) at the time of this capture: the four SecureBank rules were added after it."]]};
var readHS={};
Object.keys(HS).forEach(function(k){var fr=$('.fr[data-img="'+k+'"]');HS[k].forEach(function(h,i){var d=document.createElement("button");d.type="button";d.className="hs";d.style.left=h[0]+"%";d.style.top=h[1]+"%";d.textContent=i+1;d.setAttribute("aria-label","Marker "+(i+1));
  d.addEventListener("click",function(e){e.stopPropagation();$("#hsn-"+k).innerHTML="<b>"+(i+1)+"</b>"+esc(h[2]);readHS[k+i]=1;if(Object.keys(readHS).length===6)earn("evidence");});fr.appendChild(d);});
  fr.addEventListener("click",function(){$("#lbimg").src=$("img",fr).src;$("#lbimg").alt=$("img",fr).alt;$("#lb").classList.add("show");});});
$("#lb").addEventListener("click",function(){$("#lb").classList.remove("show")});

/* ---- explore: file browser ---- */
var curF="config/suricata/local.rules";
function hlRules(t){return esc(t).replace(/^(#.*)$/gm,'<span class="t-c">$1</span>').replace(/\b(alert|http|any|flow|content|nocase|http_uri|sid|rev|msg)\b/g,'<span class="t-k">$1</span>').replace(/(&quot;|")([^"\n]*?)(&quot;|")/g,'<span class="t-s">"$2"</span>');}
function drawTree(){var dirs={};Object.keys(FILES).forEach(function(p){var d=p.split("/").slice(0,-1).join("/");(dirs[d]=dirs[d]||[]).push(p)});
  $("#tree").innerHTML=Object.keys(dirs).sort().map(function(d){return '<div class="dir">'+esc(d)+'/</div>'+dirs[d].map(function(p){var f=FILES[p];return '<button type="button" class="'+(p===curF?'on ':'')+(f.pending?'pend':'')+'" data-p="'+escA(p)+'">'+esc(p.split("/").pop())+(f.pending?'<span class="tg">not recorded</span>':'')+'</button>'}).join("")}).join("");
  $$("#tree button").forEach(function(b){b.addEventListener("click",function(){curF=b.getAttribute("data-p");drawTree();drawFile();})});}
function drawFile(){var f=FILES[curF],v=$("#viewer");
  if(f.pending){v.innerHTML='<h3>'+esc(curF)+'</h3><div class="vm">not reproduced</div><div class="pendbox">The report records this rule\u2019s name, severity and hit count (1,135), but not its query, so it is not rebuilt here.</div>';return;}
  var body=f.lang==="json"?hl(f.body):f.lang==="rules"?hlRules(f.body):esc(f.body);
  v.innerHTML='<h3>'+esc(curF)+'</h3><div class="vm">'+(f.note?esc(f.note):"real file from the Kali node, identifiers renamed for publication")+'</div><div class="code"><div class="ch"><span>'+esc(curF.split("/").pop())+'</span><button class="cpy" type="button" id="cpy">copy</button></div><pre>'+body+'</pre></div>';
  $("#cpy").addEventListener("click",function(){try{navigator.clipboard.writeText(f.body);this.textContent="copied"}catch(e){this.textContent="select and copy"}});}

/* ---- analyst: rule lab ---- */
var CORP=[
 {k:"atk",t:"XSS",m:"GET",uri:"/vulnerabilities/xss_r/?name=%3Cscript%3Ealert(1)%3C%2Fscript%3E",body:""},
 {k:"atk",t:"XSS",m:"GET",uri:"/vulnerabilities/xss_r/?name=%3Cimg%20src%3Dx%20onerror%3Dalert(1)%3E",body:""},
 {k:"atk",t:"XSS",m:"GET",uri:"/vulnerabilities/xss_r/?name=%3CScRiPt%3Eprompt(document.domain)%3C%2FScRiPt%3E",body:""},
 {k:"atk",t:"SQLi",m:"GET",uri:"/vulnerabilities/sqli/?id=1%27%20UNION%20SELECT%20user%2Cpassword%20FROM%20users%23&Submit=Submit",body:""},
 {k:"atk",t:"SQLi",m:"GET",uri:"/vulnerabilities/sqli/?id=1%27%20OR%20%271%27%3D%271&Submit=Submit",body:""},
 {k:"atk",t:"LFI",m:"GET",uri:"/vulnerabilities/fi/?page=..%2F..%2F..%2F..%2Fetc%2Fpasswd",body:""},
 {k:"atk",t:"LFI",m:"GET",uri:"/vulnerabilities/fi/?page=../../../../etc/shadow",body:""},
 {k:"atk",t:"RCE",m:"POST",uri:"/vulnerabilities/exec/",body:"ip=127.0.0.1%3Bid&Submit=Submit"},
 {k:"atk",t:"RCE",m:"POST",uri:"/vulnerabilities/exec/",body:"ip=127.0.0.1%7Cwhoami&Submit=Submit"},
 {k:"ok",t:"page",m:"GET",uri:"/index.php",body:""},
 {k:"ok",t:"search",m:"GET",uri:"/vulnerabilities/xss_r/?name=Alerta",body:""},
 {k:"ok",t:"search",m:"GET",uri:"/vulnerabilities/sqli/?id=3&Submit=Submit",body:""},
 {k:"ok",t:"news",m:"GET",uri:"/about.php?topic=credit-union-rates",body:""},
 {k:"ok",t:"login",m:"POST",uri:"/login.php",body:"username=admin&password=password&Login=Login"},
 {k:"ok",t:"ping",m:"POST",uri:"/vulnerabilities/exec/",body:"ip=127.0.0.1&Submit=Submit"}];
function bufOf(r,b){return b==="uri"?pct(r.uri):b==="raw"?r.uri:r.body;}
function labRun(){var c=$("#lc").value,b=$("#lbuf").value,nc=$("#lnc").checked;
  $("#lrule").innerHTML=esc('alert http any any -> $HOME_NET any (msg:"LAB custom"; flow:to_server; '+(b==="uri"?"http.uri":b==="raw"?"http.uri.raw":"http.request_body")+'; content:"'+c+'";'+(nc?' nocase;':'')+' sid:9200001; rev:1;)');
  var tp=0,fp=0,xssTP=0,res=CORP.map(function(r,i){var hit=c.length>0&&hasC(bufOf(r,b),c,nc);if(hit&&r.k==="atk"){tp++;if(r.t==="XSS")xssTP++;}if(hit&&r.k==="ok")fp++;return hit;});
  $("#lcorp").innerHTML=CORP.map(function(r,i){var h=res[i],cls=h?(r.k==="atk"?"tp":"fp"):(r.k==="atk"?"fn":"");return '<div class="cr '+cls+'"><span class="ty">'+(r.k==="atk"?"attack":"benign")+' \u00b7 '+r.t+'</span><span>'+esc(r.m+" "+r.uri+(r.body?"  \u2502 "+r.body:""))+'</span><span class="r">'+(h?(r.k==="atk"?"CAUGHT":"FALSE +"):(r.k==="atk"?"missed":"quiet"))+'</span></div>'}).join("");
  $("#lscore").innerHTML='<span class="g">attacks caught '+tp+'/9</span><span class="'+(fp?"b":"g")+'">false positives '+fp+'/6</span>';
  var c1=res[0]&&/script/i.test(c),c2=res[7]||res[8],c3=xssTP>=2&&fp===0;
  if(c1)earn("script");if(c2)earn("body");if(c3)earn("clean");
  var CH=[[c1,"Make a rule catch the first XSS payload by matching the script tag (the real sid 9100001 could not)."],[c2,"Catch a command injection. Where does DVWA put the payload?"],[c3,"Catch at least two XSS payloads with zero false positives."]];
  $("#lchal").innerHTML='<b style="font:700 15px/1 var(--f-disp)">Challenges</b>'+CH.map(function(x){return '<div class="ch'+(x[0]?' done':'')+'"><i></i><span>'+x[1]+'</span></div>'}).join("")+'<p style="font-size:13px;color:var(--c-mut);margin:10px 0 0">The lab applies Suricata\u2019s URI decoding to <code>http.uri</code>, and leaves <code>http.uri.raw</code> and <code>http.request_body</code> exactly as sent. It is a simplified model of content matching, not a full Suricata engine.</p>';}
$("#lrun").addEventListener("click",labRun);$("#lc").addEventListener("keydown",function(e){if(e.key==="Enter")labRun()});$("#lbuf").addEventListener("change",labRun);$("#lnc").addEventListener("change",labRun);

/* ---- analyst: alert queue (replay sample) ---- */
var Q=[{sv:"c",t:"SecureBank \u2014 SQL Injection",d:"LAB SQLi UNION \u00b7 172.17.0.1 \u2192 172.17.0.2 \u00b7 /vulnerabilities/sqli/?id=1' UNION SELECT user,password FROM users#",a:"tp",w:"A working UNION payload against the login table: real injection. Escalate."},
 {sv:"h",t:"SecureBank \u2014 XSS Attack",d:"LAB XSS alert \u00b7 172.17.0.1 \u2192 172.17.0.2 \u00b7 /vulnerabilities/xss_r/?name=<script>alert(1)<\/script>",a:"tp",w:"A script payload reflected by the XSS page: real attempt. Escalate with the SQLi, same source."},
 {sv:"h",t:"SecureBank \u2014 XSS Attack",d:"LAB XSS alert \u00b7 10.0.0.15 \u2192 172.17.0.2 \u00b7 /vulnerabilities/xss_r/?name=Alerta",a:"fp",w:"\u201cAlerta\u201d is a name, not a payload: the broad content match fired on a harmless word. Close and tighten sid 9100005."},
 {sv:"m",t:"SecureBank \u2014 Suricata Attack Detected",d:"ET Open scanner user-agent rule (sample) \u00b7 172.17.0.1 \u2192 172.17.0.2 \u00b7 burst of 404s",a:"tp",w:"Automated scanning from the same source as the injections: reconnaissance before exploitation. Escalate together."}];
var qopen=Q.length;
$("#queue").innerHTML=Q.map(function(q,i){return '<div class="qa" id="qa'+i+'"><span class="sv '+q.sv+'">'+{c:"CRIT",h:"HIGH",m:"MED"}[q.sv]+'</span><div><h5>'+esc(q.t)+'</h5><p>'+esc(q.d)+'</p><div class="ac"><button class="btn" type="button" data-i="'+i+'" data-v="tp">Escalate</button><button class="btn" type="button" data-i="'+i+'" data-v="fp">Close as false positive</button><span class="fb" id="qf'+i+'"></span></div></div></div>'}).join("");
$$("#queue .btn").forEach(function(b){b.addEventListener("click",function(){var i=+b.getAttribute("data-i"),q=Q[i],ok=b.getAttribute("data-v")===q.a,f=$("#qf"+i);
  if(ok){$$('#qa'+i+' .btn').forEach(function(x){x.disabled=true});f.style.color="var(--c-good)";f.textContent="\u2713 "+q.w;$("#qa"+i).classList.add("closed");qopen--;$("#qmsg").className="hmsg"+(qopen?"":" ok");$("#qmsg").textContent=qopen?qopen+" open":"Queue clear: 3 escalated as one incident, 1 closed.";}
  else{f.style.color="var(--c-coral)";f.textContent="\u2717 look at the source address and the payload";}})});
$("#qmsg").textContent=qopen+" open";

/* ---- analyst: hunt (replay sample, 24 events) ---- */
var EV=[];(function(){var x=0,t=["03:31","03:32","03:33","03:34","03:35","03:36","03:37","03:38","03:39","03:40","03:41","03:42","03:43","03:44"];
  function add(et,sig,sid,sev,url,src,st){EV.push({"@timestamp":"2026-05-18T"+t[x%t.length]+":"+String(10+x*2).slice(-2),"event_type":et,"src_ip":src||"172.17.0.1","alert.signature":sig,"alert.signature_id":sid,"alert.severity":sev,"http.url":url,"http.status":st||200});x++;}
  for(var i=0;i<9;i++)add("alert","LAB XSS alert",9100005,2,"/vulnerabilities/xss_r/?name=<script>alert("+i+")<\/script>");
  add("alert","LAB XSS alert",9100005,2,"/vulnerabilities/xss_r/?name=Alerta","10.0.0.15");
  add("alert","LAB SQLi UNION",9100002,1,"/vulnerabilities/sqli/?id=1' UNION SELECT user,password FROM users#");
  add("alert","LAB SQLi UNION",9100002,1,"/vulnerabilities/sqli/?id=1' UNION SELECT null,version()#");
  for(var j=0;j<4;j++)add("alert","ET Open scanner user-agent rule (sample)",2000000+j,3,"/admin"+j+".php",null,404);
  add("http",null,null,null,"/vulnerabilities/exec/");add("http",null,null,null,"/vulnerabilities/exec/");
  add("http",null,null,null,"/vulnerabilities/fi/?page=include.php");add("http",null,null,null,"/index.php","10.0.0.15");
  add("http",null,null,null,"/login.php","10.0.0.15");add("http",null,null,null,"/vulnerabilities/sqli/?id=3","10.0.0.15");
  add("http",null,null,null,"/setup.php",null,404);add("http",null,null,null,"/robots.txt",null,404);})();
var HUNTS=[{q:"Find <b>every SQL injection alert</b>.",want:function(e){return e["alert.signature"]==="LAB SQLi UNION"},ex:'alert.signature:*SQLi*'},
 {q:"Find the <b>XSS alerts that did not come from the attacker</b> 172.17.0.1.",want:function(e){return e["alert.signature"]==="LAB XSS alert"&&e.src_ip!=="172.17.0.1"},ex:'alert.signature:*XSS* and not src_ip:172.17.0.1'},
 {q:"Find <b>all alerts with severity 1 or 2</b> (critical and high).",want:function(e){return e.event_type==="alert"&&e["alert.severity"]<=2},ex:'event_type:alert and alert.severity <= 2'}];
var hcur=0,hdone={};
function kql(src){var toks=[],re=/\s*(\(|\)|>=|<=|>|<|:|"[^"]*"|[^\s():<>"]+)/g,m,pos=0;src=src.trim();if(!src)throw "type a query";
  while(pos<src.length){re.lastIndex=pos;m=re.exec(src);if(!m||m.index!==pos)throw "cannot read near: "+src.slice(pos);toks.push(m[1]);pos=re.lastIndex;while(pos<src.length&&/\s/.test(src[pos]))pos++;}
  var i=0;function pk(){return toks[i]}function nx(){return toks[i++]}function lw(t){return t&&t.toLowerCase()}
  function oE(){var l=aE();while(lw(pk())==="or"){nx();var r=aE();l=(function(a,b){return function(e){return a(e)||b(e)}})(l,r);}return l;}
  function aE(){var l=nE();while(lw(pk())==="and"){nx();var r=nE();l=(function(a,b){return function(e){return a(e)&&b(e)}})(l,r);}return l;}
  function nE(){if(lw(pk())==="not"){nx();var x=nE();return function(e){return !x(e)}}return pr();}
  function pr(){var t=nx();if(t===undefined)throw "query ended early";if(t==="("){var x=oE();if(nx()!==")")throw "missing )";return x;}
    var op=nx();if(!op||[":",">=","<=",">","<"].indexOf(op)<0)throw "expected field:value after "+t;var v=nx();if(v===undefined)throw "missing value";v=v.replace(/^"|"$/g,"");
    if(op===":"){var rx=new RegExp("^"+v.replace(/[.+?^${}()|[\]\\]/g,"\\$&").replace(/\*/g,".*")+"$","i");return function(e){var x=e[t];return x!==null&&x!==undefined&&rx.test(String(x))};}
    var n=parseFloat(v);if(isNaN(n))throw "range needs a number";return function(e){var x=e[t];if(x===null||x===undefined)return false;x=+x;return op===">="?x>=n:op==="<="?x<=n:op===">"?x>n:x<n};}
  var f=oE();if(i<toks.length)throw "unexpected: "+toks[i];return f;}
var EVC=["@timestamp","event_type","src_ip","alert.signature","alert.severity","http.url","http.status"];
function drawHunts(){$("#hunts").innerHTML=HUNTS.map(function(h,i){return '<button type="button" class="'+(i===hcur?'on ':'')+(hdone[i]?'done':'')+'" data-i="'+i+'">Hunt '+(i+1)+(hdone[i]?' \u2713':'')+'</button>'}).join("");
  $$("#hunts button").forEach(function(b){b.addEventListener("click",function(){hcur=+b.getAttribute("data-i");drawHunts();$("#hmsg").textContent="";});});
  $("#htask").innerHTML=HUNTS[hcur].q+' <span style="color:var(--c-mut);font-size:12.5px">fields: event_type, src_ip, alert.signature, alert.severity, http.url, http.status</span>';}
function drawEv(f){$("#hev").innerHTML='<tr>'+EVC.map(function(c){return '<th>'+c+'</th>'}).join("")+'</tr>'+EV.map(function(e){var h=f?f(e):true;return '<tr class="'+(h?'':'m')+'">'+EVC.map(function(c){var v=e[c];return '<td class="'+(c==="alert.severity"&&v?'sv'+v:'')+'">'+(v===null||v===undefined?"\u2013":esc(c==="@timestamp"?String(v).slice(11):v))+'</td>'}).join("")+'</tr>'}).join("");}
$("#hgo").addEventListener("click",hunt);$("#hq").addEventListener("keydown",function(e){if(e.key==="Enter")hunt()});
function hunt(){var f;try{f=kql($("#hq").value)}catch(err){$("#hmsg").className="hmsg bad";$("#hmsg").textContent="syntax: "+err;return;}
  drawEv(f);var H=HUNTS[hcur],ok=EV.every(function(e){return !!f(e)===!!H.want(e)}),n=EV.filter(f).length,w=EV.filter(H.want).length;
  if(ok){hdone[hcur]=1;$("#hmsg").className="hmsg ok";$("#hmsg").textContent="\u2713 exactly the "+w+" event"+(w===1?"":"s")+" asked for.";drawHunts();if(Object.keys(hdone).length===3)earn("hunter");}
  else{$("#hmsg").className="hmsg bad";$("#hmsg").textContent=n+" events returned; the answer has "+w+". Refine the query.";}}

/* ---- count-up stats ---- */
function countUp(){$$("[data-count]").forEach(function(el){var n=+el.getAttribute("data-count"),plus=el.getAttribute("data-plus"),t0=null,D=1100;
  if(reduce){el.textContent=n.toLocaleString("en-US")+(plus?"+":"");return;}
  (function f(ts){if(t0===null)t0=ts;var k=Math.min(1,(ts-t0)/D),e=1-Math.pow(1-k,3);el.textContent=Math.round(n*e).toLocaleString("en-US")+(plus&&k===1?"+":"");if(k<1)requestAnimationFrame(f);})(performance.now());});}

/* ---- boot + gate ---- */
function boot(){renderAch();renderRail();archInit("#map","#info","#archseg");archInit("#map2","#info2","#archseg2");drawAtk();resetLane();drawTree();drawFile();labRun();drawHunts();drawEv(null);seen.story=1;spine();}
boot();
(function(){var g=$("#gate"),done=false;function fin(){if(done)return;done=true;g.classList.add("gone");setTimeout(function(){g.remove()},650);countUp();firstHint();}
  if(reduce){g.remove();countUp();firstHint();return;}
  var n=$("#gn"),st=$$("#gs span"),t0=null,D=1500;
  (function f(ts){if(done)return;if(t0===null)t0=ts;var k=Math.min(1,(ts-t0)/D),e=1-Math.pow(1-k,3);n.textContent=Math.round(1321*e).toLocaleString("en-US");st.forEach(function(s,i){s.classList.toggle("on",k>(i+1)/5)});if(k<1)requestAnimationFrame(f);else setTimeout(fin,500);})(performance.now());
  addEventListener("keydown",function(e){if(e.key==="Enter")fin()});g.addEventListener("click",fin);})();
window.__SB={setMode:setMode,ACH:ACH,got:got,kql:kql,labRun:labRun,SIGS:SIGS,sigHits:sigHits,ATK:ATK};
"""

import re
BODY = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), BODY)
HTML = ("<!DOCTYPE html>\n<html lang=\"en\" class=\"no-js\">\n<head>\n<meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        "<title>SecureBank SOC: SIEM Lab</title>\n"
        "<meta name=\"description\" content=\"A SIEM deployment for a fictional bank SOC: Suricata, Filebeat, Elasticsearch, Kibana Security and Wazuh in a two-node WSL2 lab, with an interactive pipeline replay, evidence and an analyst console.\">\n"
        "<style>" + CSS + "</style>\n</head>\n<body>" + BODY + "<script>" + JS + "</script>\n</body>\n</html>\n")
HTML = (HTML.replace("__BRI__", BRI).replace("__GEI__", GEI).replace("__GMO__", GMO)
            .replace("__IMGA__", IMG_ALERTS).replace("__IMGR__", IMG_RULES)
            .replace("__FILES__", json.dumps(FILES).replace("</", "<\\/")))
out = ROOT / "project" / "index.html"
out.write_text(HTML)
print("wrote", out, len(HTML), "bytes")
