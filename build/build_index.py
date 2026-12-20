#!/usr/bin/env python3
"""Builds index.html: the SIEM repository landing page (self-contained, offline)."""
import base64, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = ROOT / "assets" / "fonts"
def b64(n): return base64.b64encode((F / n).read_bytes()).decode()
SCH, JBM = b64("schibsted.woff2"), b64("jetbrains-mono.woff2")
GH = "https://github.com/4NGEL0-bit/siem/tree/main/project"

HTML = r"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SIEM: Course and Project</title>
<meta name="description" content="A SIEM module: a hands-on course from logs to detections, and SecureBank SOC, a validated Suricata, Filebeat, Elasticsearch, Kibana and Wazuh deployment.">
<style>
@font-face{font-family:"Schibsted Grotesk";src:url(data:font/woff2;base64,__SCH__) format("woff2");font-weight:400 900;font-display:swap}
@font-face{font-family:"JetBrains Mono";src:url(data:font/woff2;base64,__JBM__) format("woff2");font-weight:100 800;font-display:swap}
:root{--g0:oklch(14% 0.008 250);--g1:oklch(18% 0.009 250);--g2:oklch(22% 0.01 250);--g3:oklch(28% 0.012 250);--ln:oklch(31% 0.012 250);
 --ink:oklch(96% 0.004 250);--ink2:oklch(80% 0.01 250);--mut:oklch(63% 0.012 250);
 --cy:oklch(80% 0.12 205);--li:oklch(87% 0.17 128);--co:oklch(71% 0.17 32);--am:oklch(82% 0.13 78);
 --sh:oklch(0% 0 0 / .55);--fd:"Schibsted Grotesk",system-ui,sans-serif;--fm:"JetBrains Mono",ui-monospace,monospace;--top:60px}
*{box-sizing:border-box}html,body{margin:0;height:100%;overflow:clip}
body{background:var(--g0);color:var(--ink);font:16px/1.6 var(--fd);-webkit-font-smoothing:antialiased}
#bg{position:fixed;inset:0;z-index:0;pointer-events:none}
.shell{position:relative;z-index:1;height:100%;display:flex;flex-direction:column}
svg.ic{width:1em;height:1em;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;vertical-align:-.12em}
.top{height:var(--top);flex-shrink:0;display:flex;align-items:center;gap:14px;padding:0 18px;border-bottom:1px solid var(--ln);background:var(--g0)}
.ib{width:36px;height:36px;display:grid;place-items:center;border:1px solid var(--ln);background:transparent;color:var(--ink2);border-radius:8px;cursor:pointer;flex-shrink:0}
.ib:hover,.ib.on{color:var(--ink);border-color:var(--ink2)}
.ib:focus-visible{outline:2px solid var(--cy);outline-offset:2px}
#menu path{transition:transform .25s,opacity .2s;transform-origin:12px 12px}
#menu.on .l1{transform:translateY(6px) rotate(45deg)}#menu.on .l2{opacity:0}#menu.on .l3{transform:translateY(-6px) rotate(-45deg)}
.mark{font:800 17px/1 var(--fd);letter-spacing:-.02em;display:flex;align-items:center;gap:10px}
.mark i{width:10px;height:10px;border-radius:3px;background:linear-gradient(135deg,var(--cy),var(--li) 50%,var(--co) 50%)}
.mark small{font:500 11px/1 var(--fm);color:var(--mut);letter-spacing:0}
.tl{margin-left:auto;display:flex;gap:8px}
.tl a{font:600 13px/1 var(--fd);color:var(--ink2);text-decoration:none;padding:9px 12px;border:1px solid var(--ln);border-radius:8px;display:flex;gap:8px;align-items:center}
.tl a:hover{color:var(--ink);border-color:var(--ink2)}
.tl kbd{font:500 10px/1 var(--fm);color:var(--mut);border:1px solid var(--ln);border-radius:4px;padding:2px 5px}
.tl a:focus-visible{outline:2px solid var(--cy);outline-offset:2px}
@media(max-width:640px){.tl kbd,.mark small{display:none}.tl a{padding:8px 10px}}
.scrim{position:fixed;inset:0;background:oklch(0% 0 0 / .45);z-index:38;opacity:0;visibility:hidden;transition:opacity .3s}.scrim.show{opacity:1;visibility:visible}
.rail{position:fixed;top:var(--top);left:0;bottom:0;width:min(320px,86vw);z-index:40;background:var(--g1);border-right:1px solid var(--ln);padding:18px 14px;transform:translateX(-102%);transition:transform .32s cubic-bezier(.4,0,.2,1);overflow-y:auto}
.rail.open{transform:none;box-shadow:30px 0 70px var(--sh)}
.rail h5{margin:16px 10px 8px;font:600 10.5px/1 var(--fm);color:var(--mut);letter-spacing:.08em}.rail h5:first-child{margin-top:4px}
.rail a{display:flex;gap:10px;align-items:center;color:var(--ink2);text-decoration:none;font:500 14.5px/1.3 var(--fd);padding:10px;border-radius:8px}
.rail a:hover{background:var(--g2);color:var(--ink)}
.rail a i{width:7px;height:7px;border-radius:50%;flex-shrink:0}
.rail a kbd{margin-left:auto;font:500 10px/1 var(--fm);color:var(--mut);border:1px solid var(--ln);border-radius:4px;padding:2px 5px}
.rail a:focus-visible{outline:2px solid var(--cy);outline-offset:-2px}
.edge{display:none}
@media(min-width:1000px){.edge{display:block;position:fixed;top:var(--top);left:0;bottom:0;width:14px;z-index:41;cursor:pointer}
.edge::after{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:linear-gradient(var(--cy),var(--co));opacity:.45;transition:opacity .2s,width .2s}.edge:hover::after{opacity:1;width:5px}}
.stage{flex:1;overflow-y:auto;padding:34px 34px 70px}
.wrap{max-width:1500px;margin:0 auto}
.hero{background:var(--g1);border:1px solid var(--ln);border-radius:20px;padding:clamp(34px,5vw,72px);box-shadow:0 40px 90px -50px var(--sh)}
.kick{font:600 11.5px/1 var(--fm);color:var(--mut);letter-spacing:.14em;margin-bottom:18px}
h1{margin:0 0 18px;font:900 clamp(64px,11vw,160px)/.86 var(--fd);letter-spacing:-.05em}
h1 span{background:linear-gradient(90deg,var(--cy),var(--li) 45%,var(--co) 55%,var(--am));-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{font-size:clamp(17px,1.6vw,20px);color:var(--ink2);max-width:62ch;margin:0}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:26px}
.chips span{font:500 12px/1 var(--fm);color:var(--ink2);border:1px solid var(--ln);border-radius:30px;padding:8px 12px;background:var(--g0)}
.doors{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:18px}
.door{position:relative;display:block;text-decoration:none;color:var(--ink);background:var(--g1);border:1px solid var(--ln);border-radius:20px;padding:clamp(26px,3.4vw,44px);overflow:hidden;transition:border-color .25s,transform .25s}
.door:hover{transform:translateY(-3px)}
.door:focus-visible{outline:2px solid var(--cy);outline-offset:3px}
.door.c:hover{border-color:var(--cy)}.door.p:hover{border-color:var(--co)}
.door::before{content:"";position:absolute;inset:0 0 auto 0;height:3px}
.door.c::before{background:linear-gradient(90deg,var(--cy),var(--li))}.door.p::before{background:linear-gradient(90deg,var(--co),var(--am))}
.dt{display:flex;justify-content:space-between;align-items:center;font:600 11.5px/1 var(--fm);letter-spacing:.12em;color:var(--mut);margin-bottom:22px}
.dt kbd{font:500 10.5px/1 var(--fm);border:1px solid var(--ln);border-radius:5px;padding:3px 6px;letter-spacing:0}
.door h2{margin:0 0 10px;font:800 clamp(30px,3.4vw,46px)/1.02 var(--fd);letter-spacing:-.03em}
.door p{margin:0 0 22px;color:var(--ink2);max-width:52ch}
.door ul{list-style:none;margin:0 0 26px;padding:0;display:grid;gap:8px}
.door li{display:flex;gap:10px;align-items:baseline;font-size:14.5px;color:var(--ink2)}
.door li b{font:700 13px/1 var(--fm);min-width:62px}
.door.c li b{color:var(--li)}.door.p li b{color:var(--co)}
.go{display:inline-flex;align-items:center;gap:8px;font:700 14px/1 var(--fd);padding:12px 16px;border-radius:10px}
.door.c .go{background:var(--li);color:oklch(22% 0.06 128)}.door.p .go{background:var(--co);color:var(--g0)}
.src{margin-top:18px;background:var(--g1);border:1px solid var(--ln);border-radius:20px;padding:26px clamp(26px,3.4vw,44px);display:grid;grid-template-columns:auto 1fr;gap:12px 30px;align-items:center}
.src h3{margin:0;font:800 22px/1.1 var(--fd)}
.src .links{display:flex;flex-wrap:wrap;gap:8px}
.src .links a{font:500 12.5px/1 var(--fm);color:var(--ink2);text-decoration:none;border:1px solid var(--ln);border-radius:8px;padding:9px 11px}
.src .links a:hover{color:var(--ink);border-color:var(--ink2)}
.src .links a:focus-visible{outline:2px solid var(--cy);outline-offset:2px}
.foot{margin-top:26px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;font:500 12px/1.5 var(--fm);color:var(--mut)}
@media(max-width:900px){.doors{grid-template-columns:1fr}.src{grid-template-columns:1fr}}
@media(max-width:560px){.stage{padding:16px 12px 50px}}
.no-js #gate{display:none}
#gate{position:fixed;inset:0;z-index:90;display:grid;grid-template-columns:1fr 1fr;pointer-events:auto}
#gate .lf,#gate .rt{background:var(--g0);display:flex;align-items:center;transition:transform .8s cubic-bezier(.7,0,.2,1)}
#gate .lf{justify-content:flex-end;border-right:1px solid var(--ln)}#gate .rt{justify-content:flex-start}
#gate .w{font:900 clamp(70px,15vw,200px)/1 var(--fd);letter-spacing:-.05em;padding:0 .08em}
#gate .lf .w{color:var(--cy)}#gate .rt .w{color:var(--co)}
#gate .cap{position:fixed;left:0;right:0;bottom:12%;text-align:center;font:500 12px/1 var(--fm);color:var(--mut);letter-spacing:.16em;transition:opacity .3s}
#gate.open .lf{transform:translateX(-101%)}#gate.open .rt{transform:translateX(101%)}#gate.open .cap{opacity:0}
@media(prefers-reduced-motion:reduce){#gate{display:none}}
</style>
</head>
<body>
<canvas id="bg" aria-hidden="true"></canvas>
<div class="shell">
<div class="scrim" id="scrim"></div>
<header class="top">
 <button class="ib" id="menu" type="button" aria-label="Menu (S)" title="Menu (S)" aria-expanded="false"><svg class="ic" viewBox="0 0 24 24"><path class="l1" d="M3 6h18"/><path class="l2" d="M3 12h18"/><path class="l3" d="M3 18h18"/></svg></button>
 <div class="mark"><i></i>SIEM<small>module · G.M.I</small></div>
 <nav class="tl"><a href="course/index.html">Course <kbd>1</kbd></a><a href="project/index.html">Project <kbd>2</kbd></a></nav>
</header>
<div class="edge" id="edge" aria-hidden="true"></div>
<nav class="rail" id="rail" aria-label="Menu">
 <h5>OPEN</h5><a href="course/index.html"><i style="background:var(--li)"></i>Course: from logs to detections<kbd>1</kbd></a><a href="project/index.html"><i style="background:var(--co)"></i>Project: SecureBank SOC<kbd>2</kbd></a>
 <h5>SOURCE ON GITHUB</h5><a href="__GH__/config"><i style="background:var(--ink2)"></i>Configuration</a><a href="__GH__/detection-rules"><i style="background:var(--ink2)"></i>Detection rules</a><a href="__GH__/scripts"><i style="background:var(--ink2)"></i>Scripts</a><a href="__GH__/tests"><i style="background:var(--ink2)"></i>Signature tests</a><a href="__GH__/docs"><i style="background:var(--ink2)"></i>Docs</a>
</nav>
<main class="stage"><div class="wrap">
 <section class="hero">
  <div class="kick">SECURITY INFORMATION AND EVENT MANAGEMENT</div>
  <h1><span>SIEM</span></h1>
  <p class="lead">One module, two ways in. Learn how logs become detections in the course, then see a full pipeline deployed, attacked and validated in the project, with every config and rule behind it.</p>
  <div class="chips"><span>Elasticsearch 8.19</span><span>Kibana Security</span><span>Filebeat</span><span>Suricata 8.0</span><span>Wazuh 4.14</span><span>KQL</span><span>ECS</span><span>MITRE ATT&amp;CK</span></div>
 </section>
 <div class="doors">
  <a class="door c" href="course/index.html"><div class="dt">COURSE<kbd>1</kbd></div><h2>From logs to detections</h2><p>A standalone course that teaches security monitoring to any learner: concepts first, then hands-on practice with real commands.</p>
   <ul><li><b>13</b>lessons, from log sources to troubleshooting</li><li><b>10</b>interactive labs: KQL runner, Suricata matcher, triage queue\u2026</li><li><b>26</b>tiered quiz questions and a cheat sheet</li></ul><span class="go">Start the course \u2192</span></a>
  <a class="door p" href="project/index.html"><div class="dt">PROJECT<kbd>2</kbd></div><h2>SecureBank SOC</h2><p>A SIEM deployed for a fictional bank\u2019s SOC in a two-node lab, attacked with real payloads and validated end to end.</p>
   <ul><li><b>1,321</b>Kibana Security alerts raised</li><li><b>5</b>custom Suricata signatures, two blind spots found and fixed</li><li><b>3</b>modes: Story, Explore, Analyst</li></ul><span class="go">Open the project \u2192</span></a>
 </div>
 <section class="src"><h3>Source</h3><div class="links"><a href="__GH__/config">config/</a><a href="__GH__/detection-rules">detection-rules/</a><a href="__GH__/scripts">scripts/</a><a href="__GH__/tests">tests/</a><a href="__GH__/docs">docs/</a></div></section>
 <footer class="foot"><span>Self-contained pages: nothing loads from the network.</span><span>Signed G.M.I · MIT</span></footer>
</div></main>
</div>
<div id="gate" aria-hidden="true"><div class="lf"><span class="w">SI</span></div><div class="rt"><span class="w">EM</span></div><div class="cap">LOGS IN \u00b7 DETECTIONS OUT</div></div>
<script>
document.documentElement.classList.remove("no-js");document.documentElement.classList.add("js");
var $=function(s){return document.querySelector(s)},reduce=matchMedia("(prefers-reduced-motion: reduce)").matches,desk=matchMedia("(min-width:1000px)");
var cs=getComputedStyle(document.documentElement);function col(n){return cs.getPropertyValue(n).trim()}
/* background: aurora curtains in the gutters */
(function(){var cv=$("#bg"),c=cv.getContext("2d"),D=Math.min(devicePixelRatio||1,2),W,H,raf=null;
 function rs(){W=cv.width=Math.round(innerWidth*D);H=cv.height=Math.round(innerHeight*D);cv.style.width=innerWidth+"px";cv.style.height=innerHeight+"px";}rs();addEventListener("resize",rs,{passive:true});
 var C=[{x:.04,w:.07,s:.00021,c:"--cy",a:.2},{x:.1,w:.05,s:-.00016,c:"--li",a:.12},{x:.9,w:.05,s:.00018,c:"--am",a:.12},{x:.96,w:.07,s:-.00023,c:"--co",a:.2}];
 function fr(t){c.clearRect(0,0,W,H);c.globalCompositeOperation="lighter";
  C.forEach(function(k,i){var steps=30;c.beginPath();
   for(var j=0;j<=steps;j++){var y=j/steps*H,x=(k.x+Math.sin(j*.35+t*k.s*5+i)*.018+Math.sin(j*.11-t*k.s*3)*.012)*W;if(j===0)c.moveTo(x-k.w*W/2,y);else c.lineTo(x-k.w*W/2,y);}
   for(var j2=steps;j2>=0;j2--){var y2=j2/steps*H,x2=(k.x+Math.sin(j2*.35+t*k.s*5+i)*.018+Math.sin(j2*.11-t*k.s*3)*.012)*W;c.lineTo(x2+k.w*W/2,y2);}
   c.closePath();var g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,"transparent");g.addColorStop(.35,col(k.c));g.addColorStop(.7,col(k.c));g.addColorStop(1,"transparent");
   c.globalAlpha=k.a*(.75+.25*Math.sin(t*.0006+i));c.fillStyle=g;c.fill();});
  c.globalCompositeOperation="source-over";c.globalAlpha=1;if(!reduce)raf=requestAnimationFrame(fr);}
 if(reduce)fr(0);else raf=requestAnimationFrame(fr);
 document.addEventListener("visibilitychange",function(){if(document.hidden){if(raf)cancelAnimationFrame(raf),raf=null}else if(!raf&&!reduce)raf=requestAnimationFrame(fr)});})();
/* menu: button, left edge, S; keys 1 and 2 open the pages */
var RM="sticky",ot,ct;function isO(){return $("#rail").classList.contains("open")}
function sync(){var o=isO();$("#scrim").classList.toggle("show",o&&RM!=="hover");$("#menu").classList.toggle("on",o);$("#menu").setAttribute("aria-expanded",o?"true":"false");}
function openR(m){clearTimeout(ct);clearTimeout(ot);RM=m;$("#rail").classList.add("open");sync();}
function closeR(){clearTimeout(ot);clearTimeout(ct);$("#rail").classList.remove("open");RM="sticky";sync();}
function tog(){if(isO()&&RM==="sticky")closeR();else openR("sticky");}
$("#menu").addEventListener("click",tog);$("#scrim").addEventListener("click",closeR);
$("#edge").addEventListener("mouseenter",function(){if(!desk.matches||isO())return;ot=setTimeout(function(){openR("hover")},150)});
$("#edge").addEventListener("mouseleave",function(){clearTimeout(ot);if(RM==="hover")ct=setTimeout(closeR,300)});
$("#rail").addEventListener("mouseenter",function(){clearTimeout(ct);clearTimeout(ot)});
$("#rail").addEventListener("mouseleave",function(){if(RM==="hover")ct=setTimeout(closeR,300)});
desk.addEventListener("change",closeR);
document.addEventListener("keydown",function(e){if(e.ctrlKey||e.metaKey||e.altKey)return;if(e.key==="s"||e.key==="S"){e.preventDefault();tog();}else if(e.key==="1")location.href="course/index.html";else if(e.key==="2")location.href="project/index.html";else if(e.key==="Escape")closeR();});
/* gate: two halves open like doors */
(function(){var g=$("#gate"),done=false;function fin(){if(done)return;done=true;g.classList.add("open");setTimeout(function(){g.remove()},900);}
 if(reduce){g.remove();return;}setTimeout(fin,1300);g.addEventListener("click",fin);addEventListener("keydown",function(e){if(e.key==="Enter")fin()});})();
</script>
</body>
</html>
"""
HTML = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), HTML.split("<script>")[0]) + "<script>" + HTML.split("<script>")[1]
HTML = HTML.replace("__SCH__", SCH).replace("__JBM__", JBM).replace("__GH__", GH)
(ROOT / "index.html").write_text(HTML)
print("wrote index.html", len(HTML), "bytes")
