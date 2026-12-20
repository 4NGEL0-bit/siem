#!/usr/bin/env python3
"""Builds course/index.html: the SIEM course (self-contained, offline)."""
import base64, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = ROOT / "assets" / "fonts"
def b64(n): return base64.b64encode((F / n).read_bytes()).decode()

HG4 = b64("host-grotesk-400.woff2")
HG5 = b64("host-grotesk-500.woff2")
MM = b64("martian-mono.woff2")

CSS = r"""
@font-face{font-family:"Host Grotesk";src:url(data:font/woff2;base64,__HG4__) format("woff2");font-weight:300 450;font-display:swap}
@font-face{font-family:"Host Grotesk";src:url(data:font/woff2;base64,__HG5__) format("woff2");font-weight:451 800;font-display:swap}
@font-face{font-family:"Martian Mono";src:url(data:font/woff2;base64,__MM__) format("woff2");font-weight:100 800;font-display:swap}
:root{
  --color-void:oklch(14.5% 0.02 215);
  --color-panel:oklch(18.5% 0.022 215);
  --color-panel-2:oklch(22.5% 0.024 215);
  --color-rail:oklch(29% 0.026 215);
  --color-line:oklch(31% 0.028 215);
  --color-ink:oklch(96% 0.008 200);
  --color-ink-2:oklch(80% 0.014 205);
  --color-muted:oklch(63% 0.02 210);
  --color-cyan:oklch(80% 0.12 205);
  --color-lime:oklch(87% 0.17 128);
  --color-good:oklch(80% 0.16 150);
  --color-bad:oklch(70% 0.18 28);
  --color-warn:oklch(82% 0.14 80);
  --color-on-lime:oklch(22% 0.06 128);
  --color-cyan-soft:oklch(80% 0.12 205 / 0.12);
  --color-lime-soft:oklch(87% 0.17 128 / 0.12);
  --color-good-soft:oklch(80% 0.16 150 / 0.14);
  --color-bad-soft:oklch(70% 0.18 28 / 0.15);
  --color-code-bg:oklch(11.5% 0.018 215);
  --color-shadow:oklch(0% 0 0 / 0.5);
  --color-scrim:oklch(0% 0 0 / 0.55);
  --font-sans:"Host Grotesk",system-ui,sans-serif;
  --font-mono:"Martian Mono",ui-monospace,monospace;
  --s1:4px;--s2:8px;--s3:12px;--s4:16px;--s5:24px;--s6:32px;--s7:48px;--s8:64px;
  --topbar:58px;
}
*{box-sizing:border-box}
html,body{margin:0;height:100%;overflow:clip}
html{background:var(--color-void)}
body{background:var(--color-void);color:var(--color-ink);font:15.5px/1.68 var(--font-sans);-webkit-font-smoothing:antialiased}
#bg{position:fixed;inset:0;z-index:0;pointer-events:none}
.shell{position:relative;z-index:1;height:100%;display:flex;flex-direction:column}
::selection{background:var(--color-lime);color:var(--color-on-lime)}
::-webkit-scrollbar{width:10px;height:10px}
::-webkit-scrollbar-thumb{background:var(--color-rail);border:3px solid var(--color-void);border-radius:10px}
::-webkit-scrollbar-track{background:transparent}
svg.ic{width:1em;height:1em;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;vertical-align:-.12em}
code,pre,.mono{font-family:var(--font-mono)}

/* topbar */
.topbar{height:var(--topbar);display:flex;align-items:center;gap:var(--s3);padding:0 var(--s4);flex-shrink:0;background:var(--color-void);border-bottom:1px solid var(--color-line);position:relative;z-index:30}
.railtoggle{width:34px;height:34px;display:grid;place-items:center;border:1px solid var(--color-line);background:transparent;color:var(--color-ink-2);cursor:pointer;flex-shrink:0;border-radius:4px}
.railtoggle:hover{color:var(--color-lime);border-color:var(--color-lime)}
#railtoggle path{transition:transform .25s,opacity .2s;transform-origin:12px 12px}
#railtoggle.on{color:var(--color-lime);border-color:var(--color-lime)}
#railtoggle.on .l1{transform:translateY(6px) rotate(45deg)}#railtoggle.on .l2{opacity:0}#railtoggle.on .l3{transform:translateY(-6px) rotate(-45deg)}
.brand{display:flex;align-items:center;gap:var(--s3);flex-shrink:0}
.brand .m{height:28px;padding:0 9px;border:1px solid var(--color-lime);color:var(--color-lime);display:grid;place-items:center;font:700 11px/1 var(--font-mono);letter-spacing:.08em;border-radius:3px}
.brand .wm{font:600 15px/1.1 var(--font-sans);letter-spacing:-.01em}
.brand .wm small{display:block;font:400 11px/1.3 var(--font-mono);color:var(--color-muted);margin-top:3px;letter-spacing:0}
.live{display:flex;align-items:center;gap:var(--s2);font:500 10.5px/1 var(--font-mono);color:var(--color-muted);margin-left:var(--s3);flex-shrink:0}
.live i{width:7px;height:7px;border-radius:50%;background:var(--color-good);box-shadow:0 0 0 0 var(--color-good-soft);animation:lp 2.4s infinite}
@keyframes lp{0%{box-shadow:0 0 0 0 oklch(80% 0.16 150 / .5)}70%{box-shadow:0 0 0 8px oklch(80% 0.16 150 / 0)}100%{box-shadow:0 0 0 0 oklch(80% 0.16 150 / 0)}}
.partnav{display:flex;gap:var(--s1);align-items:center;overflow-x:auto;flex:1;padding:0 var(--s3)}
.partnav::-webkit-scrollbar{display:none}
.pill{flex-shrink:0;padding:7px var(--s3);border:1px solid transparent;background:transparent;color:var(--color-muted);cursor:pointer;font:500 12px/1 var(--font-mono);white-space:nowrap;border-radius:3px}
.pill:hover{color:var(--color-ink);border-color:var(--color-line)}
.pill.active{color:var(--color-lime);border-color:var(--color-lime)}
.pill:focus-visible{outline:2px solid var(--color-lime);outline-offset:2px}
.spacer{flex:1}
.tright{display:flex;align-items:center;gap:var(--s3);flex-shrink:0;position:relative;margin-left:auto}
.progresswrap{display:flex;align-items:center;gap:var(--s2);min-width:150px;cursor:pointer;padding:6px 8px;border:1px solid var(--color-line);border-radius:4px}
.progresswrap:focus-visible{outline:2px solid var(--color-lime);outline-offset:2px}
.progresswrap .lbl{font:500 10px/1 var(--font-mono);color:var(--color-muted)}
.progressbar{flex:1;height:4px;background:var(--color-rail);overflow:hidden;border-radius:2px}
.progressbar>span{display:block;height:100%;width:100%;background:var(--color-lime);transform:scaleX(0);transform-origin:left;transition:transform .4s ease}
.progresswrap small{font:600 11px/1 var(--font-mono);color:var(--color-ink-2);min-width:34px;text-align:right}
.no-js .guide{display:none}
.guide{position:absolute;top:46px;right:0;z-index:35;width:min(290px,84vw);background:var(--color-panel);border:1px solid var(--color-line);box-shadow:0 22px 52px -18px var(--color-shadow);padding:var(--s3);border-radius:4px;transition:opacity .18s,transform .18s}
.js .guide{opacity:0;visibility:hidden;transform:translateY(-6px)}
.js .guide.show{opacity:1;visibility:visible;transform:none}
.guide h4{margin:0 0 var(--s2);font:600 10.5px/1 var(--font-mono);color:var(--color-lime);letter-spacing:.04em}
.guide .gi{display:flex;align-items:center;gap:var(--s2);width:100%;text-align:left;background:transparent;border:0;padding:7px var(--s2);cursor:pointer;font:500 13px/1.3 var(--font-sans);color:var(--color-ink-2);border-radius:3px}
.guide .gi:hover{background:var(--color-panel-2);color:var(--color-ink)}
.guide .gi .d{width:6px;height:6px;background:var(--color-warn);flex-shrink:0;border-radius:1px}
.guide .gi:focus-visible{outline:2px solid var(--color-lime);outline-offset:-2px}
.guide .empty{color:var(--color-good);font:500 13px/1.4 var(--font-sans);text-align:center;padding:var(--s3)}
@media(max-width:900px){.partnav{display:none}.brand .wm small,.live{display:none}.progresswrap{min-width:110px}.progresswrap .lbl{display:none}}

/* stage */
.stage{flex:1;position:relative;min-height:0}
.rail{position:fixed;top:var(--topbar);left:0;bottom:0;width:min(310px,86vw);z-index:40;overflow-y:auto;padding:var(--s4) var(--s3) var(--s7);background:var(--color-panel);border-right:1px solid var(--color-line);overscroll-behavior:contain;transform:translateX(-102%);transition:transform .32s cubic-bezier(.4,0,.2,1)}
.rail.open{transform:none;box-shadow:24px 0 60px var(--color-shadow)}
.rail .part{font:600 10.5px/1 var(--font-mono);color:var(--color-cyan);margin:var(--s5) var(--s3) var(--s2);letter-spacing:.05em}
.rail .part:first-child{margin-top:var(--s2)}
.rail .mod{font:500 10px/1 var(--font-mono);color:var(--color-muted);margin:var(--s3) var(--s3) var(--s1)}
.rail .lesson{display:flex;align-items:center;gap:var(--s3);padding:7px var(--s3);color:var(--color-ink-2);cursor:pointer;font:500 13.5px/1.3 var(--font-sans);width:100%;border:0;border-left:2px solid transparent;background:transparent;text-align:left}
.rail .lesson:hover{color:var(--color-ink);background:var(--color-panel-2)}
.rail .lesson.active{color:var(--color-ink);background:var(--color-cyan-soft);border-left-color:var(--color-cyan)}
.rail .lesson:focus-visible{outline:2px solid var(--color-lime);outline-offset:-2px}
.rail .lesson .sev{flex-shrink:0;width:10px;height:10px;border:1.5px solid var(--color-rail);border-radius:2px}
.rail .lesson.done .sev{background:var(--color-lime);border-color:var(--color-lime)}
.rail .lesson.active .sev{border-color:var(--color-cyan)}
.rail .lesson.ref .sev{border-style:dashed}
.rail .lesson .num{font:500 10px/1 var(--font-mono);color:var(--color-muted);margin-left:auto}

.reading{height:100%;overflow-y:auto;padding:var(--s6) var(--s5) 96px}
.cinner{max-width:880px;margin:0 auto;background:var(--color-panel);border:1px solid var(--color-line);border-radius:6px;padding:var(--s7) clamp(20px,4vw,72px) var(--s6);box-shadow:0 30px 80px -40px var(--color-shadow)}
.lhead{margin-bottom:var(--s6);padding-bottom:var(--s5);border-bottom:1px dashed var(--color-line)}
.evt{display:flex;flex-wrap:wrap;gap:var(--s2) var(--s4);font:500 11px/1 var(--font-mono);color:var(--color-muted);margin-bottom:var(--s4)}
.evt b{color:var(--color-lime);font-weight:600}
.evt span{display:inline-flex;align-items:center;gap:6px}
.evt span::before{content:"";width:4px;height:4px;background:var(--color-rail);border-radius:1px}
.evt span:first-child::before{display:none}
.lhead h1{font:600 clamp(28px,4.2vw,44px)/1.08 var(--font-sans);letter-spacing:-.025em;margin:0;text-wrap:balance}
.lbody{font-size:16px}
.lbody h2{font:600 21px/1.25 var(--font-sans);letter-spacing:-.015em;margin:var(--s6) 0 var(--s3)}
.lbody h3{font:600 11.5px/1.2 var(--font-mono);color:var(--color-cyan);margin:var(--s5) 0 var(--s2);letter-spacing:.03em}
.lbody p{margin:var(--s3) 0;color:var(--color-ink-2)}
.lbody b{color:var(--color-ink);font-weight:600}
.lbody ul,.lbody ol{margin:var(--s3) 0 var(--s3) var(--s5);padding:0;color:var(--color-ink-2)}
.lbody li{margin:var(--s1) 0}.lbody li::marker{color:var(--color-cyan)}
.lbody code{background:var(--color-cyan-soft);color:var(--color-cyan);padding:.12em .42em;border-radius:3px;font-size:12.5px}
.note{border:1px solid var(--color-lime-soft);border-left:3px solid var(--color-lime);background:var(--color-lime-soft);padding:var(--s3) var(--s4);margin:var(--s4) 0;border-radius:0 4px 4px 0}
.note b{color:var(--color-ink)}
table.tbl{border-collapse:collapse;width:100%;margin:var(--s4) 0;font-size:14px;border:1px solid var(--color-line)}
table.tbl th,table.tbl td{border-bottom:1px solid var(--color-line);padding:var(--s2) var(--s3);text-align:left;vertical-align:top}
table.tbl tr:last-child td{border-bottom:0}
table.tbl th{background:var(--color-panel-2);font:600 10.5px/1.3 var(--font-mono);color:var(--color-cyan);letter-spacing:.03em}
table.tbl td code{font-size:11.5px}
.tblwrap{overflow-x:auto}

.codeblock{background:var(--color-code-bg);border:1px solid var(--color-line);margin:var(--s4) 0;overflow:hidden;border-radius:4px}
.codeblock .cbhead{display:flex;align-items:center;gap:var(--s2);padding:7px var(--s4);border-bottom:1px solid var(--color-line);background:var(--color-panel-2)}
.codeblock .cbhead .t{color:var(--color-muted);font:500 10.5px/1 var(--font-mono)}
.codeblock pre{margin:0;padding:var(--s4);color:var(--color-ink-2);font:12.5px/1.75 var(--font-mono);overflow:auto;white-space:pre}
.tok-key{color:var(--color-lime)}.tok-str{color:var(--color-warn)}.tok-num{color:var(--color-cyan)}.tok-com{color:var(--color-muted);font-style:italic}

/* exercise */
.exercise{border:1px solid var(--color-line);border-top:3px solid var(--color-cyan);padding:var(--s5);margin:var(--s6) 0 0;background:var(--color-panel-2);border-radius:0 0 6px 6px}
.exercise.solved{border-top-color:var(--color-good)}
.exercise h3{margin:0 0 var(--s2);color:var(--color-ink);font:600 16px/1.3 var(--font-sans);display:flex;align-items:center;gap:var(--s2)}
.exercise h3 .ic{color:var(--color-cyan)}
.exercise p{margin:0 0 var(--s3);color:var(--color-ink-2);font-size:14.5px}
.exercise textarea{width:100%;min-height:64px;background:var(--color-code-bg);color:var(--color-ink);border:1px solid var(--color-line);padding:var(--s3);font:12.5px/1.6 var(--font-mono);resize:vertical;outline:none;border-radius:4px}
.exercise textarea:focus{outline:2px solid var(--color-cyan);outline-offset:-1px}
.exq{margin:var(--s4) 0 0}
.exq p{margin:0 0 var(--s2)}
.exqh{display:flex;align-items:center;justify-content:space-between;margin-bottom:var(--s2)}
.exlbl{font:600 10.5px/1 var(--font-mono);color:var(--color-cyan);letter-spacing:.04em}
.exhint{margin:var(--s3) 0 var(--s2);padding:var(--s3);border-left:2px solid var(--color-warn);background:oklch(82% 0.14 80 / .08);font:400 13.5px/1.5 var(--font-sans);color:var(--color-ink-2)}
.exrow-main{margin-top:var(--s5);padding-top:var(--s4);border-top:1px solid var(--color-line)}
.exrow{display:flex;gap:var(--s2);margin-top:var(--s3);flex-wrap:wrap;align-items:center}
.verdict{font:600 12.5px/1.4 var(--font-mono);margin-left:var(--s2)}
.verdict.ok{color:var(--color-good)}.verdict.no{color:var(--color-bad)}

/* demos */
.demo{border:1px solid var(--color-line);margin:var(--s5) 0;background:var(--color-code-bg);border-radius:4px;overflow:hidden}
.demo .dh{padding:8px var(--s4);border-bottom:1px solid var(--color-line);font:500 10.5px/1 var(--font-mono);color:var(--color-muted);display:flex;gap:var(--s2);align-items:center;background:var(--color-panel-2)}
.demo .dh::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--color-cyan)}
.demo .db{padding:var(--s4)}
.drow{display:flex;align-items:center;gap:var(--s3);margin-top:var(--s3);flex-wrap:wrap}
.dmsg{font:500 11.5px/1.3 var(--font-mono);color:var(--color-muted);margin-left:auto}
.dmsg.ok{color:var(--color-good)}.dmsg.bad{color:var(--color-bad)}
.flow{display:flex;gap:var(--s2);flex-wrap:wrap}
.flow .st{flex:1;min-width:96px;border:1px solid var(--color-line);padding:var(--s3) var(--s2);text-align:center;font:500 11px/1.3 var(--font-mono);color:var(--color-muted);transition:border-color .3s,color .3s,background .3s;border-radius:3px}
.flow .st small{display:block;font:400 10px/1.3 var(--font-mono);margin-top:4px;opacity:.75}
.flow .st.on{border-color:var(--color-cyan);color:var(--color-cyan);background:var(--color-cyan-soft)}
.flow .st.ok{border-color:var(--color-good);color:var(--color-good)}
.flow .st.fail{border-color:var(--color-bad);color:var(--color-bad);background:var(--color-bad-soft)}
.flow .st.alert{border-color:var(--color-lime);color:var(--color-on-lime);background:var(--color-lime)}
.rawline{font:12px/1.6 var(--font-mono);color:var(--color-ink-2);padding:var(--s3);border:1px dashed var(--color-line);word-break:break-all;border-radius:3px}
.fields{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:var(--s2);margin-top:var(--s3)}
.fld{border:1px solid var(--color-line);padding:var(--s2) var(--s3);font:11.5px/1.45 var(--font-mono);opacity:0;transform:translateY(4px);transition:opacity .3s,transform .3s;border-radius:3px}
.fld.show{opacity:1;transform:none}
.fld b{display:block;color:var(--color-cyan);font-weight:500;font-size:10.5px}
.fld span{color:var(--color-ink)}
.kql{display:flex;gap:var(--s2);align-items:center}
.kql input{flex:1;min-width:0;background:var(--color-panel);border:1px solid var(--color-line);color:var(--color-ink);font:12.5px/1 var(--font-mono);padding:10px var(--s3);outline:none;border-radius:3px}
.kql input:focus{border-color:var(--color-cyan)}
.kqlhint{font:11px/1.6 var(--font-mono);color:var(--color-muted);margin-top:var(--s2)}
.kqlhint button{background:none;border:0;color:var(--color-cyan);font:inherit;cursor:pointer;padding:0 4px;text-decoration:underline;text-underline-offset:3px}
.evtbl{width:100%;border-collapse:collapse;margin-top:var(--s3);font:11px/1.45 var(--font-mono)}
.evtbl th,.evtbl td{padding:6px 8px;border-bottom:1px solid var(--color-line);text-align:left;white-space:nowrap}
.evtbl th{color:var(--color-muted);font-weight:500}
.evtbl td{color:var(--color-ink-2)}
.evtbl tr.hit td{color:var(--color-ink)}
.evtbl tr.miss td{opacity:.28}
.evtbl .o-f{color:var(--color-bad)}.evtbl .o-s{color:var(--color-good)}
.rule{font:12.5px/2 var(--font-mono);word-break:break-word}
.rule .rp{cursor:pointer;padding:2px 4px;border-bottom:1px dashed var(--color-rail);border-radius:2px;transition:background .2s,color .2s}
.rule .rp:hover,.rule .rp.on{background:var(--color-cyan-soft);color:var(--color-cyan);border-bottom-color:var(--color-cyan)}
.rule .rp:focus-visible{outline:2px solid var(--color-lime)}
.ruleexp{margin-top:var(--s3);padding:var(--s3);border:1px solid var(--color-line);font:13.5px/1.55 var(--font-sans);color:var(--color-ink-2);min-height:54px;border-radius:3px}
.ruleexp b{color:var(--color-cyan);font:500 11.5px/1 var(--font-mono);display:block;margin-bottom:4px}
.slider{display:flex;align-items:center;gap:var(--s3);font:11.5px/1 var(--font-mono);color:var(--color-muted)}
.slider input{flex:1;accent-color:oklch(80% 0.12 205)}
.slider b{color:var(--color-cyan);min-width:24px}
.ipbars{display:flex;flex-direction:column;gap:var(--s2);margin-top:var(--s3)}
.ipbar{display:grid;grid-template-columns:120px 1fr 70px;gap:var(--s3);align-items:center;font:11px/1 var(--font-mono);color:var(--color-ink-2)}
.ipbar .tr{height:16px;background:var(--color-panel-2);position:relative;border-radius:2px;overflow:hidden}
.ipbar .tr i{position:absolute;inset:0 auto 0 0;background:var(--color-cyan);opacity:.7}
.ipbar .tr em{position:absolute;top:-2px;bottom:-2px;width:2px;background:var(--color-lime)}
.ipbar .res{text-align:right}.ipbar .res.hot{color:var(--color-lime);font-weight:600}
.svcs{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:var(--s2)}
.svc{border:1px solid var(--color-line);background:var(--color-panel);color:var(--color-ink-2);padding:var(--s3);font:500 11.5px/1.3 var(--font-mono);cursor:pointer;text-align:left;border-radius:3px}
.svc small{display:block;color:var(--color-muted);font-size:10px;margin-top:4px}
.svc:hover{border-color:var(--color-cyan)}
.svc:focus-visible{outline:2px solid var(--color-lime);outline-offset:2px}
.svc.up{border-color:var(--color-good);color:var(--color-good)}
.svc.err{border-color:var(--color-bad);color:var(--color-bad)}
.chk{display:flex;flex-direction:column;gap:6px}
.chk .row{display:grid;grid-template-columns:22px 1fr auto;gap:var(--s3);align-items:center;padding:8px var(--s3);border:1px solid var(--color-line);font:11.5px/1.35 var(--font-mono);color:var(--color-ink-2);border-radius:3px}
.chk .row .mk{width:12px;height:12px;border:1.5px solid var(--color-rail);border-radius:50%}
.chk .row.ok .mk{background:var(--color-good);border-color:var(--color-good)}
.chk .row.bad{border-color:var(--color-bad)}.chk .row.bad .mk{background:var(--color-bad);border-color:var(--color-bad)}
.chk .row code{background:none;padding:0;color:var(--color-muted);font-size:10.5px}
.match{display:grid;grid-template-columns:1fr 1fr auto;gap:var(--s2);align-items:center}
.match input[type=text]{min-width:0;background:var(--color-panel);border:1px solid var(--color-line);color:var(--color-ink);font:12px/1 var(--font-mono);padding:10px var(--s3);outline:none;border-radius:3px}
.match input[type=text]:focus{border-color:var(--color-cyan)}
.match label{font:11.5px/1 var(--font-mono);color:var(--color-ink-2);display:flex;gap:6px;align-items:center;cursor:pointer}
.reqs{display:flex;flex-direction:column;gap:6px;margin-top:var(--s3)}
.req{display:grid;grid-template-columns:1fr auto;gap:var(--s3);padding:8px var(--s3);border:1px solid var(--color-line);font:11px/1.5 var(--font-mono);color:var(--color-ink-2);word-break:break-all;border-radius:3px}
.req.hit{border-color:var(--color-lime);color:var(--color-ink)}
.req .tag{font-size:10px;color:var(--color-muted);white-space:nowrap}
.req.hit .tag{color:var(--color-lime)}
.req mark{background:var(--color-lime);color:var(--color-on-lime);padding:0 2px;border-radius:2px}
.queue{display:flex;flex-direction:column;gap:var(--s2)}
.al{border:1px solid var(--color-line);padding:var(--s3);display:grid;grid-template-columns:auto 1fr;gap:var(--s3);border-radius:3px;background:var(--color-panel)}
.al .lv{font:600 10px/1 var(--font-mono);padding:5px 7px;border:1px solid currentColor;border-radius:2px;align-self:start}
.al .lv.h{color:var(--color-bad)}.al .lv.m{color:var(--color-warn)}.al .lv.l{color:var(--color-cyan)}
.al h5{margin:0 0 4px;font:600 13.5px/1.3 var(--font-sans)}
.al p{margin:0;font:11px/1.55 var(--font-mono);color:var(--color-muted)}
.al .acts{display:flex;gap:var(--s2);margin-top:var(--s2);flex-wrap:wrap;align-items:center}
.al .fb{font:11px/1.4 var(--font-mono)}
.al.closed{opacity:.55}
.cfg{font:12px/1.9 var(--font-mono);counter-reset:ln}
.cfg button{display:block;width:100%;text-align:left;background:none;border:0;color:var(--color-ink-2);font:inherit;padding:0 var(--s2);cursor:pointer;border-radius:2px}
.cfg button::before{counter-increment:ln;content:counter(ln);display:inline-block;width:26px;color:var(--color-muted);font-size:10px}
.cfg button:hover{background:var(--color-panel-2)}
.cfg button.right{background:var(--color-bad-soft);color:var(--color-ink)}
.cfg button.wrong{text-decoration:line-through;color:var(--color-muted)}
.cfg button:focus-visible{outline:2px solid var(--color-lime);outline-offset:-2px}

/* buttons */
.btn{display:inline-flex;align-items:center;gap:var(--s2);border:1px solid var(--color-rail);background:transparent;color:var(--color-ink);padding:9px var(--s4);cursor:pointer;font:600 13px/1 var(--font-sans);transition:border-color .15s,color .15s;border-radius:4px}
.btn:hover{border-color:var(--color-cyan);color:var(--color-cyan)}
.btn:focus-visible{outline:2px solid var(--color-lime);outline-offset:2px}
.btn:active{transform:translateY(1px)}
.btn:disabled{opacity:.45;cursor:not-allowed;color:var(--color-muted);border-color:var(--color-rail)}
.btn.primary{background:var(--color-lime);border-color:var(--color-lime);color:var(--color-on-lime)}
.btn.primary:hover{background:oklch(91% 0.15 128);color:var(--color-on-lime)}
.btn.sm{padding:7px var(--s3);font-size:12px}
.lnav{display:flex;justify-content:space-between;align-items:center;margin-top:var(--s7);padding-top:var(--s5);border-top:1px dashed var(--color-line);gap:var(--s3)}
.lnav .g{display:flex;gap:var(--s2);align-items:center}

/* quiz */
.qmeta{display:flex;align-items:center;gap:var(--s3);margin-bottom:var(--s2);flex-wrap:wrap}
.qmeta small{color:var(--color-muted);font:500 11px/1 var(--font-mono)}
.qtag{font:500 10.5px/1 var(--font-mono);border:1px solid var(--color-line);padding:5px 8px;border-radius:2px}
.qbar{height:4px;background:var(--color-rail);overflow:hidden;margin-bottom:var(--s5);border-radius:2px}
.qbar>span{display:block;height:100%;background:var(--color-lime)}
.qcard{border:1px solid var(--color-line);border-top:3px solid var(--color-cyan);padding:var(--s5);background:var(--color-panel-2);border-radius:0 0 6px 6px}
.qq{font:600 16.5px/1.4 var(--font-sans);margin-bottom:var(--s4)}
.qopt{display:block;width:100%;text-align:left;padding:var(--s3) var(--s4);margin-bottom:var(--s2);border:1px solid var(--color-line);background:var(--color-panel);color:var(--color-ink-2);cursor:pointer;font:500 14px/1.4 var(--font-sans);border-radius:4px}
.qopt:hover:not(:disabled){border-color:var(--color-cyan);color:var(--color-ink)}
.qopt:focus-visible{outline:2px solid var(--color-lime);outline-offset:2px}
.qopt:disabled{cursor:default}
.qopt.ok{border-color:var(--color-good);background:var(--color-good-soft);color:var(--color-ink)}
.qopt.no{border-color:var(--color-bad);background:var(--color-bad-soft);color:var(--color-ink)}
.qfb{margin-top:var(--s3);min-height:18px;font:13.5px/1.5 var(--font-sans);color:var(--color-ink-2)}
.qdone{text-align:center;padding:var(--s5)}
.qdone .big{font:600 1.3rem/1.2 var(--font-sans);color:var(--color-good);margin:var(--s3) 0}

.scrim{position:fixed;inset:0;background:var(--color-scrim);z-index:38;opacity:0;visibility:hidden;transition:opacity .3s}
.scrim.show{opacity:1;visibility:visible}

/* gate */
.no-js #gate{display:none}
#gate{position:fixed;inset:0;z-index:60;background:var(--color-void);display:grid;place-items:center}
.js #gate.gone{opacity:0;transform:scale(1.02);transition:opacity .55s ease,transform .55s ease;pointer-events:none}
.gatewrap{width:min(560px,90vw)}
.gword{margin:0 0 var(--s5);font:600 clamp(60px,13vw,132px)/.9 var(--font-sans);letter-spacing:-.04em;color:var(--color-ink)}
.gword em{font-style:normal;color:var(--color-lime)}
.glog{font:11.5px/1.9 var(--font-mono);color:var(--color-muted);min-height:9.5em}
.glog div{white-space:pre;overflow:hidden;text-overflow:ellipsis}
.glog .ok{color:var(--color-good)}
.glog .hd{color:var(--color-cyan)}
.gskip{margin-top:var(--s4);font:10.5px/1 var(--font-mono);color:var(--color-muted)}
@media(prefers-reduced-motion:reduce){#gate{display:none}}

.edge,.edgehint{display:none}
@media(min-width:1000px){
.edge{display:block;position:fixed;top:var(--topbar);left:0;bottom:0;width:16px;z-index:41;cursor:pointer;outline:none}
.edge .spine{position:absolute;left:0;top:0;bottom:0;width:3px;background:var(--color-line);transition:width .2s,background .2s}
.edge .spine i{position:absolute;inset:0;background:linear-gradient(var(--color-cyan),var(--color-lime));transform-origin:top;transform:scaleY(0);transition:transform .12s linear}
.edge:hover .spine,.edge:focus-visible .spine{width:5px;background:var(--color-rail)}
.edgehint{display:flex;align-items:center;gap:var(--s2);position:fixed;left:22px;top:calc(var(--topbar) + 18px);z-index:42;padding:8px 12px;background:var(--color-panel-2);border:1px solid var(--color-line);border-left:2px solid var(--color-cyan);font:500 11px/1.3 var(--font-mono);color:var(--color-ink-2);border-radius:0 4px 4px 0;box-shadow:0 14px 36px -16px var(--color-shadow);transition:opacity .5s,transform .5s}
.edgehint kbd{font:600 10.5px/1 var(--font-mono);color:var(--color-lime);border:1px solid var(--color-rail);padding:3px 6px;border-radius:3px}
.edgehint.hide{opacity:0;transform:translateX(-8px);pointer-events:none}
.rail{width:330px}
.rail.open{box-shadow:30px 0 70px var(--color-shadow)}
.scrim{background:oklch(0% 0 0 / .35)}
.reading{padding-left:var(--s6);padding-right:var(--s6)}
.cinner{max-width:1640px}}
@media(min-width:1400px){.lbody{font-size:17px}.lbody p{line-height:1.72}}
@media(max-width:560px){.brand .wm{display:none}.topbar{gap:var(--s2);padding:0 var(--s3)}.reading{padding:var(--s4) var(--s2) 80px}.cinner{padding:var(--s6) var(--s4) var(--s5)}.match{grid-template-columns:1fr}.ipbar{grid-template-columns:96px 1fr 56px}}
"""

BODY = r"""
<canvas id="bg" aria-hidden="true"></canvas>
<div class="shell">
<div class="scrim" id="scrim"></div>
<header class="topbar">
  <button class="railtoggle" id="railtoggle" type="button" aria-label="Sections (S)" title="Sections (S)" aria-expanded="false"><svg class="ic" viewBox="0 0 24 24"><path class="l1" d="M3 6h18"/><path class="l2" d="M3 12h18"/><path class="l3" d="M3 18h18"/></svg></button>
  <div class="brand"><span class="m">SIEM</span><div class="wm">From logs to detections<small>course · G.M.I</small></div></div>
  <div class="live" aria-hidden="true"><i></i>pipeline live</div>
  <div class="partnav" id="partnav"></div>
  <div class="tright">
    <div class="progresswrap" id="guidebtn" tabindex="0" role="button" aria-label="What is still to finish"><span class="lbl">done</span><div class="progressbar"><span id="progfill"></span></div><small id="progtxt">0%</small></div>
    <a class="railtoggle" style="display:grid" href="../index.html" title="Back to SIEM home" aria-label="Back to SIEM home"><svg class="ic" viewBox="0 0 24 24"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/></svg></a>
    <div class="guide" id="guide" role="tooltip"></div>
  </div>
</header>
<div class="stage">
  <div class="edge" id="edge" tabindex="0" role="button" aria-label="Show sections"><div class="spine"><i id="spinefill"></i></div></div>
  <div class="edgehint hide" id="edgehint" aria-hidden="true">sections: hover the left edge, click <kbd>☰</kbd> or press <kbd>S</kbd></div>
  <nav class="rail" id="rail" aria-label="Lessons"><div id="side"></div></nav>
  <main class="reading" id="reading"><article class="cinner" id="cinner"></article></main>
</div>
</div>
<div id="gate" aria-hidden="true">
  <div class="gatewrap">
    <h1 class="gword" id="gword">SIEM<em>.</em></h1>
    <div class="glog" id="glog"></div>
    <div class="gskip">press enter or click to skip</div>
  </div>
</div>
"""

JS = r"""
document.documentElement.classList.remove("no-js");document.documentElement.classList.add("js");
var $=function(s,r){return (r||document).querySelector(s)};
var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;
var cs=getComputedStyle(document.documentElement);function col(n){return cs.getPropertyValue(n).trim()}

/* ---- background: flowing ingest ribbons ---- */
(function(){
  var cv=$("#bg");if(!cv)return;var ctx=cv.getContext("2d"),DPR=Math.min(devicePixelRatio||1,2),W,H,raf=null;
  function resize(){W=cv.width=Math.round(innerWidth*DPR);H=cv.height=Math.round(innerHeight*DPR);cv.style.width=innerWidth+"px";cv.style.height=innerHeight+"px";}
  resize();addEventListener("resize",resize,{passive:true});
  var R=[{y:.22,a:.07,f:1.3,s:.00011,w:.16,c:"--color-cyan",al:.16},{y:.5,a:.09,f:.9,s:-.00008,w:.2,c:"--color-lime",al:.09},{y:.78,a:.06,f:1.7,s:.00014,w:.13,c:"--color-cyan",al:.12}];
  function ribbon(r,t){var base=r.y*H,amp=r.a*H,thick=r.w*H,steps=48;
    ctx.beginPath();
    for(var i=0;i<=steps;i++){var x=i/steps*W,ph=i/steps*Math.PI*2*r.f+t*r.s*6;var y=base+Math.sin(ph)*amp+Math.sin(ph*.5+t*r.s*3)*amp*.4;if(i===0)ctx.moveTo(x,y-thick/2);else ctx.lineTo(x,y-thick/2);}
    for(var j=steps;j>=0;j--){var x2=j/steps*W,ph2=j/steps*Math.PI*2*r.f+t*r.s*6;var y2=base+Math.sin(ph2)*amp+Math.sin(ph2*.5+t*r.s*3)*amp*.4;ctx.lineTo(x2,y2+thick/2*(.6+.4*Math.cos(ph2+t*r.s*4)));}
    ctx.closePath();var g=ctx.createLinearGradient(0,base-thick,0,base+thick);g.addColorStop(0,"transparent");g.addColorStop(.5,col(r.c));g.addColorStop(1,"transparent");
    ctx.globalAlpha=r.al;ctx.fillStyle=g;ctx.fill();}
  function frame(t){ctx.clearRect(0,0,W,H);ctx.globalCompositeOperation="lighter";R.forEach(function(r){ribbon(r,t)});ctx.globalCompositeOperation="source-over";ctx.globalAlpha=1;if(!reduce)raf=requestAnimationFrame(frame);}
  if(reduce)frame(0);else raf=requestAnimationFrame(frame);
  document.addEventListener("visibilitychange",function(){if(document.hidden){if(raf)cancelAnimationFrame(raf),raf=null}else if(!raf&&!reduce)raf=requestAnimationFrame(frame)});
})();

/* ---- helpers ---- */
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")}
function escA(s){return esc(s).replace(/"/g,"&quot;")}
var KW=/\b(alert|drop|pass|http|tcp|udp|any|msg|content|nocase|sid|rev|classtype|flow|curl|systemctl|sudo|tail|grep|filebeat|elasticsearch|kibana|journalctl|localfile|location|log_format|and|or|not|POST|PUT|GET)\b/g;
function hlWords(s){return esc(s).replace(KW,'<span class="tok-key">$1</span>')}
function hl(code){var re=/(#[^\n]*)|("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|(\b\d+\.?\d*\b)/g,out="",last=0,m;
  while((m=re.exec(code))){out+=hlWords(code.slice(last,m.index));
    if(m[1])out+='<span class="tok-com">'+esc(m[1])+'</span>';
    else if(m[2])out+='<span class="tok-str">'+esc(m[2])+'</span>';
    else if(m[3])out+='<span class="tok-num">'+esc(m[3])+'</span>';last=re.lastIndex;}
  out+=hlWords(code.slice(last));return out;}
function codeblock(code,title){return '<div class="codeblock"><div class="cbhead"><span class="t">'+(title||"shell")+'</span></div><pre>'+hl(code)+'</pre></div>'}
function tbl(head,rows){return '<div class="tblwrap"><table class="tbl"><tr>'+head.map(function(h){return '<th>'+h+'</th>'}).join("")+'</tr>'+rows.map(function(r){return '<tr>'+r.map(function(c){return '<td>'+c+'</td>'}).join("")+'</tr>'}).join("")+'</table></div>'}
function norm(s){return String(s).toLowerCase().replace(/\s+/g," ").replace(/[;.\s]+$/,"").trim()}

/* ===================== LESSONS ===================== */
var DEMO={};
var P1='Part 1: Concepts',P2='Part 2: Hands-on',PR='Reference';
var LESSONS=[
{id:'c-soc',part:P1,module:'Foundations',title:'What a SIEM does',
 body:'<p>A <b>SIEM</b> (Security Information and Event Management) platform gathers logs from across an environment, makes them searchable in one place, and runs detection logic over them so that suspicious activity becomes an <b>alert</b> a person can act on.</p>'
 +'<p>It is the central tool of a <b>SOC</b> (Security Operations Center), the team that watches an organisation\u2019s systems around the clock, investigates alerts and responds to incidents.</p>'
 +'<h3>THE DETECTION LIFECYCLE</h3><ol><li><b>Collect</b>: agents and forwarders pull logs from hosts, network sensors, applications and cloud services.</li><li><b>Normalize</b>: each source is parsed into common field names so one query works everywhere.</li><li><b>Store</b>: events are indexed for fast search and kept for a retention period.</li><li><b>Detect</b>: rules and correlations run continuously over the stream.</li><li><b>Alert and triage</b>: matches become alerts that analysts investigate, close or escalate.</li></ol>'
 +'<div class="demo" id="demo-life"><div class="dh">one failed login, through the lifecycle</div><div class="db"><div class="flow" id="lifeflow"><div class="st">collect<small>agent reads auth.log</small></div><div class="st">normalize<small>fields extracted</small></div><div class="st">store<small>indexed</small></div><div class="st">detect<small>rule matches</small></div><div class="st">alert<small>analyst queue</small></div></div><div class="drow"><button class="btn sm" id="life-run" type="button">Send event</button><span class="dmsg" id="lifemsg">idle</span></div></div></div>'
 +'<h3>WHAT IT IS NOT</h3>'+tbl(['Tool','Role'],[['Log management','stores and searches logs, usually without detection logic'],['IDS (e.g. Suricata)','inspects network traffic and raises its own alerts, which a SIEM then ingests'],['EDR','agent on endpoints that sees processes and can block them; another log source for the SIEM']])
 +'<div class="note"><b>Mental model:</b> sensors see one slice of activity; the SIEM is where every slice meets, gets correlated and turns into a decision.</div>',
 onRender:function(){DEMO.life()},
 exercise:{q:'A SIEM turns raw logs into ____ that an analyst can act on (one word).',qre:/alerts?/i,qsol:'alerts',code:'Check whether the Elasticsearch service is running with systemd.',starter:'systemctl ',re:/systemctl\s+status\s+elasticsearch/i,solution:'systemctl status elasticsearch',qhint:'What lands in the analyst\u2019s queue when a rule matches.',chint:'systemctl, the subcommand that reports a unit\u2019s state, then the service name.'}},

{id:'c-logs',part:P1,module:'Data',title:'Log sources and formats',
 body:'<p>Everything a SIEM knows comes from logs, so knowing which sources matter is the first skill. Typical sources:</p>'
 +tbl(['Source','Example evidence'],[['Linux auth log','<code>/var/log/auth.log</code>: SSH logins, sudo use, failed passwords'],['Web server access log','every HTTP request: client IP, path, status code, user agent'],['Windows Security log','event 4624 successful logon, 4625 failed logon, 4720 user created'],['Network IDS','alerts and flow records for suspicious traffic'],['Cloud audit logs','who called which API, from where']])
 +'<h3>STRUCTURED VS UNSTRUCTURED</h3><p>A <b>structured</b> log (JSON, key=value) already names its fields. An <b>unstructured</b> line is free text that must be parsed before it can be searched by field.</p>'
 +'<div class="demo" id="demo-parse"><div class="dh">parse a raw syslog line</div><div class="db"><div class="rawline">May 18 03:41:07 web01 sshd[2211]: Failed password for invalid user admin from 203.0.113.7 port 52144 ssh2</div><div class="fields" id="pfields"></div><div class="drow"><button class="btn sm" id="parse-run" type="button">Parse it</button><span class="dmsg" id="parsemsg">unstructured</span></div></div></div>'
 +'<div class="note"><b>Time matters:</b> correlation breaks when hosts disagree on the time. Keep clocks in sync with NTP and store timestamps in UTC.</div>',
 onRender:function(){DEMO.parse()},
 exercise:{q:'A log whose fields are already named, like JSON, is ____ (one word).',qre:/^\s*structured/i,qsol:'structured',code:'Follow the Linux authentication log live as new lines arrive.',starter:'tail ',re:/tail\s+-[fF]\s+\/var\/log\/auth\.log/,solution:'tail -f /var/log/auth.log',qhint:'The opposite of free text that still needs parsing.',chint:'tail with the follow flag, then the path to the auth log.'}},

{id:'c-ingest',part:P1,module:'Pipeline',title:'Ingestion and normalization',
 body:'<p>Logs reach the SIEM in two main ways: an <b>agent</b> installed on the host reads files and forwards them, or the device pushes them over <b>syslog</b> (agentless), which suits firewalls and appliances.</p>'
 +'<p>A <b>shipper</b> such as Filebeat tails files and sends events to Elasticsearch. Along the way events are <b>parsed</b> into fields, <b>enriched</b> (GeoIP for an IP, asset owner for a host) and <b>normalized</b> to a common schema.</p>'
 +'<h3>ELASTIC COMMON SCHEMA (ECS)</h3><p>ECS gives the same meaning the same field name, whatever the source. A failed SSH login and a failed Windows logon both become <code>event.category: authentication</code> with <code>event.outcome: failure</code>.</p>'
 +tbl(['Field','Meaning'],[['<code>@timestamp</code>','when the event happened (UTC)'],['<code>host.name</code>','machine that produced the event'],['<code>source.ip</code> / <code>destination.port</code>','who connected, and to which port'],['<code>user.name</code>','account involved'],['<code>event.category</code>','authentication, network, process, file\u2026'],['<code>event.outcome</code>','success or failure']])
 +'<div class="note"><b>Why it matters:</b> without normalization every detection rule must know every vendor\u2019s field names. With it, one rule covers every source that maps to the schema.</div>',
 exercise:{q:'ECS stands for Elastic Common ____ (one word).',qre:/schema/i,qsol:'Schema',code:'Ask Filebeat to test its connection to the configured output.',starter:'filebeat ',re:/filebeat\s+test\s+output/i,solution:'filebeat test output',qhint:'A shared set of field names and types.',chint:'filebeat, its test subcommand, then what is being tested.'}},

{id:'c-search',part:P1,module:'Search',title:'Storage and search',
 body:'<p>Elasticsearch stores each event as a JSON <b>document</b> inside an <b>index</b>. Log pipelines usually write one index per day, for example <code>logs-2026.05.18</code>, which makes retention simple: old indices are deleted or moved to cheaper storage by a lifecycle policy.</p>'
 +'<p>In Kibana, a <b>data view</b> (formerly index pattern) such as <code>logs-*</code> tells Kibana which indices to query together.</p>'
 +'<h3>KQL: KIBANA QUERY LANGUAGE</h3>'+tbl(['Query','Matches'],[['<code>event.outcome:failure</code>','field equals value'],['<code>user.name:adm*</code>','wildcard'],['<code>a and b</code> / <code>a or b</code> / <code>not a</code>','boolean logic'],['<code>http.response.status_code >= 400</code>','range'],['<code>(a or b) and c</code>','grouping']])
 +'<div class="demo" id="demo-kql"><div class="dh">KQL runner: 12 sample events</div><div class="db"><div class="kql"><input id="kqlin" spellcheck="false" aria-label="KQL query" value="event.outcome:failure"><button class="btn sm primary" id="kqlgo" type="button">Run</button></div><div class="kqlhint">try: <button type="button" data-q="event.category:authentication and not event.outcome:success">failed or unknown auth</button><button type="button" data-q="http.response.status_code >= 400">HTTP errors</button><button type="button" data-q="user.name:adm* or source.ip:203.0.113.7">wildcard + or</button></div><div class="tblwrap"><table class="evtbl" id="kqltbl"></table></div><div class="drow"><span class="dmsg" id="kqlmsg"></span></div></div></div>',
 onRender:function(){DEMO.kql()},
 exercise:{q:'In Kibana, a ____ view tells Kibana which indices to search (one word).',qre:/^\s*data/i,qsol:'data',code:'List every index on the local Elasticsearch node with column headers.',starter:'curl -s ',re:/curl\b.*_cat\/indices/i,solution:'curl -s "localhost:9200/_cat/indices?v"',qhint:'It used to be called an index pattern.',chint:'The _cat API has an endpoint for indices; ?v adds headers. Elasticsearch listens on 9200.'}},

{id:'c-host',part:P1,module:'Host',title:'Host detection with Wazuh',
 body:'<p><b>Wazuh</b> is an open-source host-based detection platform. A lightweight <b>agent</b> on each machine reads logs and watches files; a central <b>manager</b> analyses what agents send.</p>'
 +'<h3>HOW AN EVENT BECOMES AN ALERT</h3><ol><li>The agent reads the files listed in its <code>localfile</code> blocks.</li><li>It sends events to the manager on TCP <b>1514</b> (agents enrol on <b>1515</b>).</li><li><b>Decoders</b> extract fields from the raw line: program, user, source IP.</li><li><b>Rules</b> match decoded events and assign a <b>level</b> from 0 (ignore) to 15 (severe).</li><li>Alerts are written to <code>/var/ossec/logs/alerts/alerts.json</code>, ready for a shipper.</li></ol>'
 +codeblock('<localfile>\n  <log_format>syslog</log_format>\n  <location>/var/log/auth.log</location>\n</localfile>\n<localfile>\n  <log_format>apache</log_format>\n  <location>/var/log/apache2/access.log</location>\n</localfile>','ossec.conf on the agent')
 +'<div class="note"><b>Common trap:</b> an agent can be connected and healthy yet produce no alerts, because the log you care about was never listed in a <code>localfile</code> block.</div>'
 +'<p>Beyond logs, Wazuh also does file integrity monitoring (FIM), configuration assessment and vulnerability detection.</p>',
 exercise:{q:'In Wazuh, ____ extract fields from a raw log before rules are evaluated (one word).',qre:/decoders?/i,qsol:'decoders',code:'On the manager, list the registered agents and their status.',starter:'/var/ossec/bin/',re:/agent_control\s+-l/i,solution:'/var/ossec/bin/agent_control -l',qhint:'They decode a line into named pieces.',chint:'The agent_control binary with the list flag.'}},

{id:'c-net',part:P1,module:'Network',title:'Network detection with Suricata',
 body:'<p><b>Suricata</b> is a network IDS: it watches traffic on an interface, reassembles protocols and matches it against rules. In IPS mode it sits inline and can drop traffic; in IDS mode it only alerts.</p>'
 +'<p>Alerts and protocol records are written as JSON to <b>eve.json</b>, which a shipper sends to the SIEM. Public rulesets such as ET Open provide thousands of rules; your own go in a file like <code>local.rules</code>.</p>'
 +'<h3>RULE ANATOMY</h3><p>Click each part of the rule:</p>'
 +'<div class="demo" id="demo-rule"><div class="dh">a Suricata rule</div><div class="db"><div class="rule" id="rulebox"></div><div class="ruleexp" id="ruleexp"><b>header + options</b>Every rule is a header (what traffic) followed by options in parentheses (what to look for).</div></div></div>'
 +'<div class="note"><b>Key idea:</b> the header narrows the traffic cheaply; the options do the expensive content inspection. A precise header keeps the sensor fast.</div>',
 onRender:function(){DEMO.rule()},
 exercise:{q:'Every Suricata rule needs a unique ____ number (one word).',qre:/\bsid\b|signature\s*id/i,qsol:'sid',code:'Test the Suricata configuration and rules without starting capture.',starter:'suricata ',re:/suricata\s+-T\b/,solution:'suricata -T -c /etc/suricata/suricata.yaml',qhint:'Short for signature ID.',chint:'suricata with the capital-T test flag, optionally -c and the config path.'}},

{id:'c-detect',part:P1,module:'Detection',title:'Detection engineering',
 body:'<p>Detection engineering is writing, testing and tuning the rules that turn events into alerts. Kibana Security offers several rule types:</p>'
 +tbl(['Rule type','Fires when'],[['Custom query','any event matches a KQL or Lucene query'],['Threshold','a query matches more than N times in a window, grouped by a field'],['EQL','a sequence of events happens in order (e.g. login, then new process)'],['Indicator match','a field matches a known-bad value from a threat-intel list']])
 +'<div class="demo" id="demo-thr"><div class="dh">threshold rule: failed logins per source.ip in 5 minutes</div><div class="db"><div class="slider">threshold <input type="range" id="thr" min="2" max="20" value="10" aria-label="threshold"><b id="thrv">10</b></div><div class="ipbars" id="ipbars"></div><div class="drow"><span class="dmsg" id="thrmsg"></span></div></div></div>'
 +'<h3>SEVERITY, RISK AND MITRE ATT&amp;CK</h3><p>Each rule carries a severity and a risk score so the queue can be sorted. Mapping rules to <b>MITRE ATT&amp;CK</b> techniques, for example <code>T1110</code> Brute Force or <code>T1190</code> Exploit Public-Facing Application, shows which attacker behaviours are covered and which are blind spots.</p>'
 +'<div class="note"><b>Tuning:</b> a rule that fires constantly on harmless activity trains people to ignore it. Every rule needs a test, a known false-positive story, and an owner.</div>',
 onRender:function(){DEMO.thr()},
 exercise:{q:'A rule that fires when a query matches more than N times in a time window is a ____ rule (one word).',qre:/threshold/i,qsol:'threshold',code:'Write the KQL query for failed authentication events, using ECS fields.',starter:'',re:/event\.category\s*:\s*"?authentication"?\s+and\s+event\.outcome\s*:\s*"?failure"?|event\.outcome\s*:\s*"?failure"?\s+and\s+event\.category\s*:\s*"?authentication"?/i,solution:'event.category:authentication and event.outcome:failure',qhint:'The rule needs a count to cross before it fires.',chint:'Two ECS fields from the ingestion lesson joined with and: the category and the outcome.'}},

{id:'c-triage',part:P1,module:'Response',title:'Triage and response',
 body:'<p>An alert is a question, not an answer. <b>Triage</b> decides quickly whether it is a <b>true positive</b> (real malicious activity) or a <b>false positive</b> (a rule matched something harmless), and how urgent it is.</p>'
 +'<h3>A TRIAGE LOOP</h3><ol><li><b>Read</b> the alert: rule, severity, host, user, source.</li><li><b>Pivot</b>: search everything else from the same <code>source.ip</code>, user or host around that time.</li><li><b>Build a timeline</b> of what happened before and after.</li><li><b>Decide</b>: close as false positive (and tune the rule), or escalate into an incident or case.</li><li><b>Respond</b>: contain (block the IP, disable the account), then recover and document.</li></ol>'
 +tbl(['Metric','Measures'],[['MTTD','mean time to detect: how long activity runs before an alert'],['MTTR','mean time to respond: alert to containment'],['False-positive rate','share of alerts that were harmless']])
 +'<div class="note"><b>Key idea:</b> good triage closes the loop. Every false positive is a tuning task; every true positive is a chance to add a better detection for the step that was missed.</div>',
 exercise:{q:'An alert raised on harmless activity is a false ____ (one word).',qre:/positive/i,qsol:'positive',code:'Follow new Wazuh alerts live on the manager.',starter:'tail ',re:/tail\s+-[fF]\s+\/var\/ossec\/logs\/alerts\/alerts\.json/,solution:'tail -f /var/ossec/logs/alerts/alerts.json',qhint:'The rule said yes; the truth was no.',chint:'tail -f on the JSON alerts file under /var/ossec/logs/alerts/.'}},

{id:'h-stack',part:P2,module:'Build',title:'Stand up the stack',
 body:'<p>A small single-node lab needs Elasticsearch, Kibana, a Wazuh manager, Filebeat and at least one agent. Order matters because each component depends on the one before it.</p>'
 +'<div class="demo" id="demo-boot"><div class="dh">start the services in a working order</div><div class="db"><div class="svcs" id="svcs"></div><div class="drow"><button class="btn sm" id="boot-reset" type="button">Reset</button><span class="dmsg" id="bootmsg">all stopped</span></div></div></div>'
 +codeblock('# 1. Elasticsearch (security is on by default in 8.x)\nsudo systemctl enable --now elasticsearch\nsudo /usr/share/elasticsearch/bin/elasticsearch-reset-password -u elastic\nsudo /usr/share/elasticsearch/bin/elasticsearch-reset-password -u kibana_system\n\n# 2. Kibana: authenticates to Elasticsearch as kibana_system\nsudo systemctl enable --now kibana    # then open http://localhost:5601\n\n# 3. Wazuh manager, 4. Filebeat (ships alerts.json), 5. agents\nsudo systemctl enable --now wazuh-manager filebeat','install order')
 +'<div class="note"><b>Edit config files whole:</b> appending with <code>tee -a</code> again and again leaves duplicate keys, and both Elasticsearch and Kibana refuse to start on a duplicated YAML key. Rewrite the file in one go instead.</div>',
 onRender:function(){DEMO.boot()},
 exercise:{q:'Kibana connects to Elasticsearch as the built-in ____ user (one word, with an underscore).',qre:/kibana_system/i,qsol:'kibana_system',code:'Generate a new password for the elastic superuser.',starter:'sudo /usr/share/elasticsearch/bin/',re:/elasticsearch-reset-password\s+-u\s+elastic\b/i,solution:'sudo /usr/share/elasticsearch/bin/elasticsearch-reset-password -u elastic',qhint:'Not the elastic superuser: a dedicated service account named after Kibana.',chint:'The reset-password tool with -u and the superuser\u2019s name.'}},

{id:'h-wire',part:P2,module:'Build',title:'Wire a log source end to end',
 body:'<p>When an expected alert does not appear, walk the chain one hop at a time instead of guessing. Each hop has a command that proves it works.</p>'
 +'<div class="demo" id="demo-chain"><div class="dh">detection chain: SSH failure on a web host</div><div class="db"><div class="chk" id="chk"></div><div class="drow"><button class="btn sm primary" id="chk-run" type="button">Check each hop</button><button class="btn sm" id="chk-fix" type="button" disabled>Open TCP 1514 on the manager</button><span class="dmsg" id="chkmsg">not checked</span></div></div></div>'
 +'<div class="note"><b>Field names differ:</b> Wazuh puts the attacker address in <code>data.srcip</code>, not the ECS <code>source.ip</code>. If a rule queries the wrong field it silently matches nothing.</div>',
 onRender:function(){DEMO.chain()},
 exercise:{q:'Wazuh agents send their events to the manager on TCP port ____ (a number).',qre:/\b1514\b/,qsol:'1514',code:'From the agent, test that TCP 1514 on the manager 10.0.0.5 is reachable with netcat.',starter:'nc ',re:/nc\s+-[a-z]*z[a-z]*\s+.*10\.0\.0\.5\s+1514/i,solution:'nc -zv 10.0.0.5 1514',qhint:'One below the enrolment port, 1515.',chint:'nc with -z (scan only) and -v, then host, then port.'}},

{id:'h-rules',part:P2,module:'Detect',title:'Write detections',
 body:'<p>Start with a network rule. The tester below runs a Suricata-style <code>content</code> match over five HTTP requests. Write a content string that catches both SQL injection attempts and nothing else.</p>'
 +'<div class="demo" id="demo-match"><div class="dh">content match tester</div><div class="db"><div class="match"><input type="text" id="mcontent" spellcheck="false" aria-label="content" value="select"><label><input type="checkbox" id="mnocase" style="accent-color:oklch(87% 0.17 128)"> nocase</label><button class="btn sm primary" id="mrun" type="button">Test</button></div><div class="reqs" id="reqs"></div><div class="drow"><span class="dmsg" id="mmsg"></span></div></div></div>'
 +codeblock('alert http any any -> $HOME_NET any (msg:"SQLi UNION SELECT"; flow:to_server; http.uri; content:"union"; nocase; content:"select"; nocase; distance:0; sid:1000001; rev:1;)','local.rules')
 +'<h3>A KIBANA RULE THROUGH THE API</h3><p>Rules can be created in the UI or as code. Kibana\u2019s API rejects write requests that lack the <code>kbn-xsrf</code> header.</p>'
 +codeblock('curl -s -X POST "http://localhost:5601/api/detection_engine/rules" \\\n  -u elastic:$ELASTIC_PASS -H "kbn-xsrf: true" -H "Content-Type: application/json" \\\n  -d \'{"name":"SSH brute force","type":"threshold","index":["logs-*"],\n       "query":"event.category:authentication and event.outcome:failure",\n       "threshold":{"field":["source.ip"],"value":10},\n       "risk_score":47,"severity":"medium","interval":"5m","from":"now-5m"}\'','rule as code')
 +'<div class="note"><b>Keep secrets out of commands:</b> read the password from an environment variable, never type it into a script that ends up in a repository.</div>',
 onRender:function(){DEMO.match()},
 exercise:{q:'The Suricata option that makes a content match ignore letter case is ____ (one word).',qre:/nocase/i,qsol:'nocase',code:'Kibana rejects API writes without this header. Type the header flag for curl.',starter:'-H "',re:/-H\s*["\']?kbn-xsrf\s*:\s*\w+/i,solution:'-H "kbn-xsrf: true"',qhint:'no + case.',chint:'kbn-xsrf followed by a colon and any value, such as true.'}},

{id:'h-hunt',part:P2,module:'Operate',title:'Generate and triage alerts',
 body:'<p>Detections are only trusted once they have fired on activity you created on purpose. In an isolated lab, against a target you own, generate known-bad activity: a burst of failed SSH logins, a web scanner, test payloads in a query string. Then work the queue like an analyst.</p>'
 +'<div class="note"><b>Scope:</b> only ever point test traffic at systems you own or are explicitly authorised to test. Lab networks should be isolated from anything real.</div>'
 +'<div class="demo" id="demo-tri"><div class="dh">alert queue: classify each alert</div><div class="db"><div class="queue" id="queue"></div><div class="drow"><span class="dmsg" id="trimsg">4 open</span></div></div></div>'
 +'<p>After triage, pivot: one malicious <code>source.ip</code> usually appears in more than one rule. Searching for it across all indices builds the timeline.</p>',
 onRender:function(){DEMO.tri()},
 exercise:{q:'MITRE ATT&amp;CK technique T1110 is brute ____ (one word).',qre:/force/i,qsol:'force',code:'Write a KQL query that finds every event from source IP 203.0.113.7.',starter:'',re:/^\s*source\.ip\s*:\s*"?203\.0\.113\.7"?\s*$/i,solution:'source.ip:203.0.113.7',qhint:'Trying password after password until one works.',chint:'The ECS field for the connecting address, a colon, then the IP.'}},

{id:'h-fix',part:P2,module:'Operate',title:'Troubleshoot a broken SIEM',
 body:'<p>Most SIEM outages are a handful of repeat failures. Learn the symptom, then the cause.</p>'
 +tbl(['Symptom','Likely cause'],[['Kibana crashes with a YAMLException','duplicate or badly indented key in <code>kibana.yml</code>'],['Elasticsearch exits with code 78','configuration error in <code>elasticsearch.yml</code>'],['Security Solution says permissions required','security not enabled on Elasticsearch'],['Agent active, no alerts','log file missing from the agent\u2019s <code>localfile</code> blocks'],['Rule never matches','query uses a field name the data does not have'],['Indices turn read-only','disk passed the flood-stage watermark']])
 +'<div class="demo" id="demo-cfg"><div class="dh">kibana.yml: click the line that stops Kibana starting</div><div class="db"><div class="cfg" id="cfg"></div><div class="drow"><span class="dmsg" id="cfgmsg">find the bug</span></div></div></div>'
 +codeblock('sudo journalctl -u kibana -n 50 --no-pager      # last 50 log lines\nsudo journalctl -u elasticsearch -f              # follow live\ncurl -s -u elastic:$ELASTIC_PASS localhost:9200/_cluster/health?pretty','first commands to run')
 +'<div class="note"><b>Read the log before changing anything.</b> The service log almost always names the file, the line and the key at fault.</div>',
 onRender:function(){DEMO.cfg()},
 exercise:{q:'Elasticsearch exits with code 78 when it hits a ____ error (one word).',qre:/config/i,qsol:'configuration',code:'Show the last 50 lines of the Kibana service log with journalctl.',starter:'journalctl ',re:/journalctl\s+(.*\s)?-u\s+kibana\b.*-n\s*50|journalctl\s+(.*\s)?-n\s*50\b.*-u\s+kibana\b/i,solution:'journalctl -u kibana -n 50',qhint:'Exit code 78 is EX_CONFIG.',chint:'journalctl with -u for the unit and -n for the number of lines.'}},

{id:'cheatsheet',part:PR,module:'Reference',title:'Cheat sheet',ref:true,
 body:'<p>One-screen reference for running and querying a SIEM lab.</p>'
 +'<h2>Services and health</h2>'+tbl(['Command','Does'],[['<code>systemctl status elasticsearch</code>','is the service up'],['<code>journalctl -u kibana -n 50</code>','last 50 log lines'],['<code>curl -s localhost:9200/_cluster/health?pretty</code>','cluster status'],['<code>curl -s "localhost:9200/_cat/indices?v"</code>','list indices and sizes'],['<code>elasticsearch-reset-password -u elastic</code>','new superuser password']])
 +'<h2>Pipeline</h2>'+tbl(['Command','Does'],[['<code>filebeat test output</code>','can Filebeat reach Elasticsearch'],['<code>/var/ossec/bin/agent_control -l</code>','list Wazuh agents'],['<code>nc -zv MANAGER 1514</code>','agent to manager reachability'],['<code>tail -f /var/ossec/logs/alerts/alerts.json</code>','live Wazuh alerts'],['<code>suricata -T -c /etc/suricata/suricata.yaml</code>','validate config and rules'],['<code>tail -f /var/log/suricata/eve.json</code>','live Suricata events']])
 +'<h2>KQL</h2>'+tbl(['Query','Finds'],[['<code>event.outcome:failure</code>','failed events'],['<code>event.category:authentication and event.outcome:failure</code>','failed logins'],['<code>source.ip:203.0.113.7</code>','everything from one address'],['<code>http.response.status_code >= 400</code>','HTTP errors'],['<code>user.name:adm*</code>','wildcard on user']])
 +'<h2>Ports</h2>'+tbl(['Port','Service'],[['9200','Elasticsearch API'],['5601','Kibana'],['1514 / 1515','Wazuh events / enrolment'],['514/udp','syslog']])},

{id:'quiz',part:PR,module:'Assessment',title:'Quiz',ref:true,
 body:'<p>Shuffled questions across SIEM fundamentals and the tooling, from easy to hard. Each must be answered correctly to advance; your first-try score is tracked.</p><div id="quizbox"></div>',
 onRender:function(){buildQuizSeq();renderQuizStep()}}
];

/* ===================== QUIZ DATA ===================== */
var QUIZ=[
 {s:"F",d:"Easy",q:"What is the main job of a SIEM?",o:["centralise logs and turn suspicious activity into alerts","block malware on each laptop","host the company website","replace the firewall"],c:"centralise logs and turn suspicious activity into alerts",e:"Collection, search and detection in one place."},
 {s:"F",d:"Easy",q:"A SOC is...",o:["the team that monitors, investigates and responds","a log file format","a type of firewall rule","an Elasticsearch index"],c:"the team that monitors, investigates and responds",e:"The Security Operations Center works the SIEM\u2019s alerts."},
 {s:"F",d:"Easy",q:"Why normalize logs to a schema like ECS?",o:["so one query works across all sources","to make logs smaller","to encrypt them","to delete duplicates"],c:"so one query works across all sources",e:"Same meaning, same field name, whatever the vendor."},
 {s:"F",d:"Easy",q:"A false positive is...",o:["an alert on harmless activity","an attack nobody detected","a crashed agent","a deleted log"],c:"an alert on harmless activity",e:"The rule fired, but nothing malicious happened."},
 {s:"F",d:"Medium",q:"Which is an unstructured log?",o:["a free-text syslog line","a JSON event","a key=value line","an ECS document"],c:"a free-text syslog line",e:"It must be parsed before fields can be searched."},
 {s:"F",d:"Medium",q:"Why keep host clocks in sync with NTP?",o:["correlation depends on accurate timestamps","it speeds up the network","it is required to install Kibana","it compresses logs"],c:"correlation depends on accurate timestamps",e:"Events from different hosts must line up in time."},
 {s:"F",d:"Medium",q:"A threshold rule fires when...",o:["a query matches more than N times in a window","any single event matches","a sequence happens in order","a value is on a threat-intel list"],c:"a query matches more than N times in a window",e:"Classic for brute force: many failures from one source."},
 {s:"F",d:"Medium",q:"Pivoting during triage means...",o:["searching related activity by the same IP, user or host","restarting the SIEM","deleting the alert","changing the rule severity"],c:"searching related activity by the same IP, user or host",e:"It widens one alert into a timeline."},
 {s:"F",d:"Hard",q:"Mapping rules to MITRE ATT&CK helps you...",o:["see which attacker techniques are covered and which are blind spots","make rules run faster","encrypt alerts","reduce disk usage"],c:"see which attacker techniques are covered and which are blind spots",e:"Coverage gaps become visible."},
 {s:"F",d:"Hard",q:"An EQL rule is the right choice when you need to detect...",o:["events happening in a specific order","a single failed login","a known-bad IP","high disk usage"],c:"events happening in a specific order",e:"Event Query Language expresses sequences."},
 {s:"F",d:"Hard",q:"MTTD measures...",o:["how long activity runs before it is detected","how long a rule takes to load","mean disk throughput","the number of agents"],c:"how long activity runs before it is detected",e:"Mean time to detect."},
 {s:"F",d:"Hard",q:"A rule that alerts constantly on harmless events mostly causes...",o:["alert fatigue, so real alerts get ignored","better security","faster triage","lower storage cost"],c:"alert fatigue, so real alerts get ignored",e:"Tuning is part of writing a detection."},
 {s:"F",d:"Medium",q:"IDS mode versus IPS mode in Suricata:",o:["IDS alerts only; IPS sits inline and can drop","IDS drops; IPS only alerts","they are identical","IPS only reads logs"],c:"IDS alerts only; IPS sits inline and can drop",e:"Prevention requires being in the traffic path."},
 {s:"T",d:"Easy",q:"Elasticsearch\u2019s HTTP API listens by default on port...",o:["9200","5601","1514","443"],c:"9200",e:"5601 is Kibana; 1514 is Wazuh."},
 {s:"T",d:"Easy",q:"Kibana is opened in the browser on port...",o:["5601","9200","22","1515"],c:"5601",e:"http://localhost:5601 by default."},
 {s:"T",d:"Easy",q:"Which tool ships log files to Elasticsearch?",o:["Filebeat","Suricata","Kibana","Hydra"],c:"Filebeat",e:"A lightweight shipper that tails files."},
 {s:"T",d:"Easy",q:"Suricata writes its JSON events to...",o:["eve.json","alerts.json","kibana.yml","auth.log"],c:"eve.json",e:"Alerts, flows and protocol records."},
 {s:"T",d:"Medium",q:"Wazuh agents send events to the manager on TCP...",o:["1514","1515","9200","5601"],c:"1514",e:"1515 is enrolment."},
 {s:"T",d:"Medium",q:"A Wazuh agent is healthy but a log never produces alerts. Most likely:",o:["the file is not in a localfile block","Kibana is down","the rule level is 15","Elasticsearch uses port 9200"],c:"the file is not in a localfile block",e:"The agent only reads what it is told to read."},
 {s:"T",d:"Medium",q:"Wazuh stores the attacker address in which field?",o:["data.srcip","source.ip","client.address","host.ip"],c:"data.srcip",e:"Query the wrong one and the rule silently matches nothing."},
 {s:"T",d:"Medium",q:"In Suricata, the sid option is...",o:["a unique rule identifier","the source interface","the session ID","the severity"],c:"a unique rule identifier",e:"Local rules conventionally use 1000000 and above."},
 {s:"T",d:"Hard",q:"Kibana\u2019s API refuses a POST to create a rule. A likely missing piece is...",o:["the kbn-xsrf header","port 9200","a GeoIP database","the eve.json file"],c:"the kbn-xsrf header",e:"Write requests require it."},
 {s:"T",d:"Hard",q:"Elasticsearch exits with code 78. Look first at...",o:["elasticsearch.yml","the Kibana dashboard","eve.json","the agent list"],c:"elasticsearch.yml",e:"78 is a configuration error."},
 {s:"T",d:"Hard",q:"Kibana starts failing after several tee -a edits to kibana.yml. Why?",o:["duplicate keys broke the YAML","the disk is full","the password expired","Filebeat is stopped"],c:"duplicate keys broke the YAML",e:"Rewrite the file whole instead of appending."},
 {s:"T",d:"Hard",q:"Indices suddenly become read-only. A common cause is...",o:["disk passed the flood-stage watermark","too many rules enabled","an expired TLS certificate on Kibana","a stopped Suricata"],c:"disk passed the flood-stage watermark",e:"Elasticsearch protects itself when disk runs out."},
 {s:"T",d:"Medium",q:"The KQL query user.name:adm* matches...",o:["user names starting with adm","only the user adm*","nothing, wildcards are invalid","every user"],c:"user names starting with adm",e:"* is a wildcard in KQL values."}
];
var SNAME={F:"Fundamentals",T:"Tooling"};
var DCOL={Easy:"var(--color-good)",Medium:"var(--color-warn)",Hard:"var(--color-bad)"};
var TIERS=[["F","Easy"],["F","Medium"],["F","Hard"],["T","Easy"],["T","Medium"],["T","Hard"]];
var QSEQ=[],QI=0,QFIRST=0,QTRIED=false;
function qshuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t;}return a;}
function buildQuizSeq(){QSEQ=[];TIERS.forEach(function(t){var g=QUIZ.filter(function(q){return q.s===t[0]&&q.d===t[1]});qshuffle(g);g.forEach(function(q){QSEQ.push(q)});});QI=0;QFIRST=0;}
function renderQuizStep(){
  var host=$("#quizbox");if(!host)return;
  if(QI>=QSEQ.length){var pct=Math.round(100*QFIRST/QSEQ.length);
    host.innerHTML='<div class="qdone"><div style="font-size:34px;color:var(--color-lime)">\u2714</div><div class="big">Complete: all '+QSEQ.length+' solved.</div><div style="color:var(--color-muted);font-family:var(--font-mono);font-size:12px">first-try correct '+QFIRST+' / '+QSEQ.length+' ('+pct+'%)</div><div style="margin-top:16px"><button class="btn" onclick="buildQuizSeq();renderQuizStep()" type="button">Restart quiz</button></div></div>';
    setDone('quiz');renderSide();return;}
  var q=QSEQ[QI];QTRIED=false;var opts=qshuffle(q.o.slice());var pct=Math.round(100*QI/QSEQ.length);
  host.innerHTML='<div class="qmeta"><small>Question '+(QI+1)+' of '+QSEQ.length+'</small><span class="qtag" style="border-color:'+DCOL[q.d]+';color:'+DCOL[q.d]+'">'+SNAME[q.s]+' \u00b7 '+q.d+'</span></div>'
    +'<div class="qbar"><span style="width:'+pct+'%"></span></div>'
    +'<div class="qcard"><div class="qq">'+esc(q.q)+'</div><div id="qopts">'
    +opts.map(function(o){return '<button class="qopt" type="button" onclick="answerQuiz(this)" data-v="'+escA(o)+'">'+esc(o)+'</button>'}).join("")
    +'</div><div class="qfb" id="qfb"></div><div id="qnext" style="margin-top:12px"></div></div>';
}
function answerQuiz(btn){var q=QSEQ[QI],chosen=btn.getAttribute("data-v"),fb=$("#qfb");
  if(chosen===q.c){btn.classList.add("ok");$$("#qopts button").forEach(function(b){b.disabled=true});if(!QTRIED)QFIRST++;
    fb.innerHTML='<b style="color:var(--color-good)">\u2713 Correct'+(QTRIED?"":", first try")+'.</b> '+esc(q.e);
    $("#qnext").innerHTML='<button class="btn primary" type="button" onclick="QI++;renderQuizStep()">'+(QI===QSEQ.length-1?"Finish":"Next question")+'</button>';}
  else{QTRIED=true;btn.classList.add("no");btn.disabled=true;fb.innerHTML='<b style="color:var(--color-bad)">\u2717 Not quite, try another.</b>';}
}

/* ===================== ENGINE ===================== */
var CUR=0,doneSet={},STORE="siem_course_done";
function loadDone(){try{(JSON.parse(localStorage.getItem(STORE)||"[]")).forEach(function(id){doneSet[id]=1})}catch(e){}}
function saveDone(){try{localStorage.setItem(STORE,JSON.stringify(Object.keys(doneSet)))}catch(e){}}
function isDone(i){return !!doneSet[LESSONS[i].id]}
function setDone(id){doneSet[id]=1;saveDone();updateProgress();renderSide();}
function updateProgress(){renderGuide();var total=LESSONS.filter(function(l){return !l.ref}).length;
  var d=LESSONS.filter(function(l){return !l.ref&&doneSet[l.id]}).length;var p=Math.round(100*d/Math.max(1,total));
  $("#progfill").style.transform="scaleX("+(p/100)+")";$("#progtxt").textContent=p+"%";}
function renderSide(){
  var el=$("#side"),h="",part=null,mod=null,n=0;
  LESSONS.forEach(function(L,i){
    if(L.part!==part){part=L.part;h+='<div class="part">'+esc(part.toUpperCase())+'</div>';mod=null;}
    if(L.module!==mod){mod=L.module;h+='<div class="mod">'+esc(mod)+'</div>';}
    var cls="lesson"+(isDone(i)?" done":"")+(i===CUR?" active":"")+(L.ref?" ref":"");
    var num=L.ref?"":'<span class="num">'+String(++n).padStart(2,"0")+'</span>';
    h+='<button class="'+cls+'" type="button" onclick="go('+i+')"><span class="sev"></span>'+esc(L.title)+num+'</button>';
  });
  el.innerHTML=h;
}
function renderLesson(){
  var L=LESSONS[CUR],lnum=0;for(var k=0;k<=CUR;k++)if(!LESSONS[k].ref)lnum++;
  var tot=LESSONS.filter(function(l){return !l.ref}).length;
  var evt=L.ref?'<span>reference</span><span>'+esc(L.module.toLowerCase())+'</span>':'<span>event <b>'+String(lnum).padStart(2,"0")+'</b> / '+String(tot).padStart(2,"0")+'</span><span>'+esc(partLabel(L.part).toLowerCase())+'</span><span>'+esc(L.module.toLowerCase())+'</span><span>'+(isDone(CUR)?'status: solved':'status: open')+'</span>';
  var h='<header class="lhead"><div class="evt">'+evt+'</div><h1>'+esc(L.title)+'</h1></header>';
  h+='<div class="lbody">'+L.body+'</div>';
  if(L.exercise){var ex=L.exercise;
    h+='<section class="exercise'+(isDone(CUR)?' solved':'')+'" id="exbox"><h3><svg class="ic" viewBox="0 0 24 24"><path d="M4 17l6-6-6-6"/><path d="M12 19h8"/></svg> Your turn</h3>'
      +'<div class="exq"><div class="exqh"><span class="exlbl">CONCEPT</span><span class="verdict" id="exv1"></span></div><p>'+ex.q+'</p>'
        +'<textarea id="exin1" spellcheck="false" placeholder="answer in words" aria-label="Concept answer"></textarea>'
        +'<div class="exrow"><button class="btn sm" type="button" onclick="hintOne(1)">Hint</button><button class="btn sm" type="button" onclick="revealOne(1)">Reveal</button></div>'
        +'<p class="exhint" id="exhint1" style="display:none">'+ex.qhint+'</p></div>'
      +'<div class="exq"><div class="exqh"><span class="exlbl">COMMAND</span><span class="verdict" id="exv2"></span></div><p>'+ex.code+'</p>'
        +'<textarea id="exin2" spellcheck="false" aria-label="Command answer">'+esc(ex.starter||"")+'</textarea>'
        +'<div class="exrow"><button class="btn sm" type="button" onclick="hintOne(2)">Hint</button><button class="btn sm" type="button" onclick="revealOne(2)">Reveal</button></div>'
        +'<p class="exhint" id="exhint2" style="display:none">'+ex.chint+'</p></div>'
      +'<div class="exrow exrow-main"><button class="btn primary sm" type="button" onclick="checkExercise()">Check answer</button><span class="verdict" id="exv"></span></div></section>';
  }
  var isLast=CUR===LESSONS.length-1;
  var next=isLast?"":'<button class="btn" type="button" onclick="go('+(CUR+1)+')">Next</button>';
  h+='<nav class="lnav"><button class="btn" type="button" onclick="go('+(CUR-1)+')" '+(CUR===0?"disabled":"")+'>Previous</button><div class="g">'+next+'</div></nav>';
  $("#cinner").innerHTML=h;$("#reading").scrollTop=0;
  if(L.onRender)L.onRender();
  updatePartNav();
  if(window.__spine)setTimeout(window.__spine,0);
}
function go(i){if(i<0||i>=LESSONS.length)return;CUR=i;renderSide();renderLesson();$("#rail").classList.remove("open");RAILMODE="sticky";syncScrim();}
function setV(id,has,ok){var e=$("#"+id);if(!e)return;if(!has){e.className="verdict";e.textContent="";}else{e.className="verdict "+(ok?"ok":"no");e.textContent=ok?"\u2713":"\u2717";}}
function checkExercise(){var ex=LESSONS[CUR].exercise,a=$("#exin1").value,b=$("#exin2").value,v=$("#exv");
  if(!a.trim()||!b.trim()){setV("exv1",a.trim(),a.trim()&&ex.qre.test(a));setV("exv2",b.trim(),b.trim()&&ex.re.test(b));v.className="verdict no";v.textContent="both fields are required";return;}
  var okA=ex.qre.test(a),okB=ex.re.test(b);
  setV("exv1",true,okA);setV("exv2",true,okB);
  if(okA&&okB){v.className="verdict ok";v.textContent="\u2713 both correct, section solved";$("#exbox").classList.add("solved");setDone(LESSONS[CUR].id);}
  else{v.className="verdict no";v.textContent="\u2717 fix the field marked \u2717";}
}
function hintOne(n){var el=$("#exhint"+n);if(el)el.style.display="block";}
function revealOne(n){var ex=LESSONS[CUR].exercise;if(n===1)$("#exin1").value=ex.qsol;else $("#exin2").value=ex.solution;}
function syncScrim(){var o=$("#rail").classList.contains("open");$("#scrim").classList.toggle("show",o&&RAILMODE!=="hover");var t=$("#railtoggle");t.classList.toggle("on",o);t.setAttribute("aria-expanded",o?"true":"false");}
$("#railtoggle").addEventListener("click",function(){toggleRail();});
$("#scrim").addEventListener("click",function(){$("#rail").classList.remove("open");RAILMODE="sticky";syncScrim();});
document.addEventListener("keydown",function(e){if(e.key==="Escape"){$("#rail").classList.remove("open");syncScrim();hideGuide();}});

function partLabel(p){var m=String(p).split(":");return (m.length>1?m[m.length-1]:p).trim();}
function partList(){var out=[],seen={};LESSONS.forEach(function(L){if(!seen[L.part]){seen[L.part]=1;out.push(L.part)}});return out;}
function firstIndexOfPart(p){for(var i=0;i<LESSONS.length;i++)if(LESSONS[i].part===p)return i;return 0;}
function renderPartNav(){$("#partnav").innerHTML=partList().map(function(p){return '<button class="pill" type="button" data-part="'+escA(p)+'" onclick="goPart(this.getAttribute(\'data-part\'))">'+esc(partLabel(p).toLowerCase())+'</button>'}).join("");}
function goPart(p){go(firstIndexOfPart(p))}
function updatePartNav(){var cur=LESSONS[CUR]?LESSONS[CUR].part:null;$$("#partnav .pill").forEach(function(b){b.classList.toggle("active",b.getAttribute("data-part")===cur)});}

/* ===================== DEMOS ===================== */
DEMO.life=function(){var st=$$("#lifeflow .st"),b=$("#life-run"),m=$("#lifemsg");if(!b)return;
  var msgs=["agent read 1 line","fields: user, source.ip, outcome","indexed in logs-*","rule matched: failed login burst","alert raised: high"];
  b.addEventListener("click",function(){b.disabled=true;st.forEach(function(s){s.className="st"});var i=0;
    (function step(){if(i>0)st[i-1].className="st ok";if(i>=st.length){b.disabled=false;return;}
      st[i].className="st "+(i===st.length-1?"alert":"on");m.textContent=msgs[i];m.className="dmsg"+(i===st.length-1?" ok":"");i++;setTimeout(step,560);})();});};

DEMO.parse=function(){var b=$("#parse-run"),host=$("#pfields"),m=$("#parsemsg");if(!b)return;
  var F=[["@timestamp","May 18 03:41:07 (to UTC)"],["host.name","web01"],["process.name","sshd"],["event.category","authentication"],["event.outcome","failure"],["user.name","admin"],["source.ip","203.0.113.7"],["source.port","52144"]];
  host.innerHTML=F.map(function(f){return '<div class="fld"><b>'+f[0]+'</b><span>'+esc(f[1])+'</span></div>'}).join("");
  b.addEventListener("click",function(){var els=$$(".fld",host);els.forEach(function(e){e.classList.remove("show")});
    els.forEach(function(e,i){setTimeout(function(){e.classList.add("show")},90*i)});m.textContent="8 fields, now searchable";m.className="dmsg ok";});};

var EVENTS=[
 {"@timestamp":"03:40:58","host.name":"web01","event.category":"authentication","event.outcome":"failure","user.name":"admin","source.ip":"203.0.113.7","http.response.status_code":null},
 {"@timestamp":"03:41:03","host.name":"web01","event.category":"authentication","event.outcome":"failure","user.name":"root","source.ip":"203.0.113.7","http.response.status_code":null},
 {"@timestamp":"03:41:07","host.name":"web01","event.category":"authentication","event.outcome":"failure","user.name":"admin","source.ip":"203.0.113.7","http.response.status_code":null},
 {"@timestamp":"03:42:10","host.name":"web01","event.category":"authentication","event.outcome":"success","user.name":"deploy","source.ip":"10.0.0.21","http.response.status_code":null},
 {"@timestamp":"03:43:22","host.name":"web01","event.category":"web","event.outcome":"success","user.name":null,"source.ip":"198.51.100.4","http.response.status_code":200},
 {"@timestamp":"03:43:25","host.name":"web01","event.category":"web","event.outcome":"failure","user.name":null,"source.ip":"198.51.100.4","http.response.status_code":404},
 {"@timestamp":"03:43:26","host.name":"web01","event.category":"web","event.outcome":"failure","user.name":null,"source.ip":"198.51.100.4","http.response.status_code":403},
 {"@timestamp":"03:44:02","host.name":"db01","event.category":"authentication","event.outcome":"success","user.name":"administrator","source.ip":"10.0.0.8","http.response.status_code":null},
 {"@timestamp":"03:44:40","host.name":"web01","event.category":"web","event.outcome":"failure","user.name":null,"source.ip":"203.0.113.7","http.response.status_code":500},
 {"@timestamp":"03:45:11","host.name":"db01","event.category":"process","event.outcome":"success","user.name":"postgres","source.ip":null,"http.response.status_code":null},
 {"@timestamp":"03:46:30","host.name":"web01","event.category":"web","event.outcome":"success","user.name":null,"source.ip":"10.0.0.21","http.response.status_code":200},
 {"@timestamp":"03:47:05","host.name":"db01","event.category":"authentication","event.outcome":"failure","user.name":"admin","source.ip":"198.51.100.9","http.response.status_code":null}
];
/* tiny KQL subset: field:value (wildcard *), field >= n, and/or/not, parentheses */
function kqlParse(src){var toks=[],re=/\s*(\(|\)|>=|<=|>|<|:|"[^"]*"|[^\s():<>"]+)/g,m,pos=0;
  src=src.trim();while(pos<src.length){re.lastIndex=pos;m=re.exec(src);if(!m||m.index!==pos&&src.slice(pos,m.index).trim())throw "cannot read query near: "+src.slice(pos);toks.push(m[1]);pos=re.lastIndex;while(pos<src.length&&/\s/.test(src[pos]))pos++;}
  var i=0;function peek(){return toks[i]}function next(){return toks[i++]}
  function lw(t){return t&&t.toLowerCase()}
  function orE(){var l=andE();while(lw(peek())==="or"){next();var r=andE();l=(function(a,b){return function(e){return a(e)||b(e)}})(l,r);}return l;}
  function andE(){var l=notE();while(lw(peek())==="and"){next();var r=notE();l=(function(a,b){return function(e){return a(e)&&b(e)}})(l,r);}return l;}
  function notE(){if(lw(peek())==="not"){next();var x=notE();return function(e){return !x(e)};}return prim();}
  function prim(){var t=next();if(t===undefined)throw "query ended too early";
    if(t==="("){var x=orE();if(next()!==")")throw "missing )";return x;}
    var op=next();if(!op||[":",">=","<=",">","<"].indexOf(op)<0)throw "expected field:value after "+t;
    var v=next();if(v===undefined)throw "missing value for "+t;v=v.replace(/^"|"$/g,"");var f=t;
    if(op===":"){var rx=new RegExp("^"+v.replace(/[.+?^${}()|[\]\\]/g,"\\$&").replace(/\*/g,".*")+"$","i");
      return function(e){var x=e[f];return x!==null&&x!==undefined&&rx.test(String(x));};}
    var n=parseFloat(v);if(isNaN(n))throw "range needs a number";
    return function(e){var x=e[f];if(x===null||x===undefined)return false;x=+x;return op===">="?x>=n:op==="<="?x<=n:op===">"?x>n:x<n;};}
  var fn=orE();if(i<toks.length)throw "unexpected: "+toks[i];return fn;}
DEMO.kql=function(){var inp=$("#kqlin"),t=$("#kqltbl"),m=$("#kqlmsg");if(!inp)return;
  var cols=["@timestamp","host.name","event.category","event.outcome","user.name","source.ip","http.response.status_code"];
  function run(){var fn;try{fn=kqlParse(inp.value);}catch(err){m.textContent="syntax: "+err;m.className="dmsg bad";return;}
    var hits=0;t.innerHTML='<tr>'+cols.map(function(c){return '<th>'+c.replace("http.response.status_code","status")+'</th>'}).join("")+'</tr>'+EVENTS.map(function(e){var h=fn(e);if(h)hits++;
      return '<tr class="'+(h?"hit":"miss")+'">'+cols.map(function(c){var v=e[c];var cl=c==="event.outcome"?(v==="failure"?' class="o-f"':' class="o-s"'):"";return '<td'+cl+'>'+(v===null?"\u2013":esc(v))+'</td>'}).join("")+'</tr>'}).join("");
    m.textContent=hits+" of "+EVENTS.length+" events match";m.className="dmsg"+(hits?" ok":"");}
  $("#kqlgo").addEventListener("click",run);inp.addEventListener("keydown",function(e){if(e.key==="Enter")run()});
  $$(".kqlhint button").forEach(function(b){b.addEventListener("click",function(){inp.value=b.getAttribute("data-q");run();})});run();};

DEMO.rule=function(){var box=$("#rulebox"),ex=$("#ruleexp");if(!box)return;
  var P=[["alert","action","What to do on a match: alert, drop (IPS), pass, reject."],["http","protocol","Which protocol or app-layer parser applies: tcp, udp, http, dns, tls\u2026"],["$EXTERNAL_NET any","source","Source address and port. Variables like $EXTERNAL_NET come from suricata.yaml."],["->","direction","-> is one way; <> matches both directions."],["$HOME_NET 80","destination","Destination address and port: here, your web servers."],["(msg:\"SQLi attempt\";","msg","Human-readable alert text that analysts will see."],["content:\"union select\"; nocase;","content","Bytes to find in the payload. nocase ignores letter case."],["classtype:web-application-attack;","classtype","Category used for priority and reporting."],["sid:1000001; rev:1;)","sid / rev","Unique signature ID, and its revision when you edit it. Local rules use 1000000+."]];
  box.innerHTML=P.map(function(p,i){return '<span class="rp" tabindex="0" role="button" data-i="'+i+'">'+esc(p[0])+'</span>'}).join(" ");
  function show(i){$$(".rp",box).forEach(function(e){e.classList.toggle("on",+e.getAttribute("data-i")===i)});ex.innerHTML='<b>'+esc(P[i][1])+'</b>'+esc(P[i][2]);}
  $$(".rp",box).forEach(function(e){var i=+e.getAttribute("data-i");e.addEventListener("click",function(){show(i)});e.addEventListener("keydown",function(k){if(k.key==="Enter"||k.key===" "){k.preventDefault();show(i)}})});};

DEMO.thr=function(){var s=$("#thr"),v=$("#thrv"),host=$("#ipbars"),m=$("#thrmsg");if(!s)return;
  var D=[["203.0.113.7",16,"brute force"],["198.51.100.9",6,"scripted guess"],["10.0.0.21",2,"typo"],["10.0.0.8",1,"typo"]],MAX=20;
  function draw(){var n=+s.value,al=0;v.textContent=n;host.innerHTML=D.map(function(d){var hit=d[1]>n;if(hit)al++;
      return '<div class="ipbar"><span>'+d[0]+'</span><div class="tr"><i style="width:'+(d[1]/MAX*100)+'%"></i><em style="left:'+(n/MAX*100)+'%"></em></div><span class="res'+(hit?' hot':'')+'">'+(hit?"ALERT":"quiet")+'</span></div>'}).join("");
    m.textContent=al+" alert"+(al===1?"":"s")+(n<=2?": too noisy, typos alert too":n>=16?": the brute force slips through":": brute force caught, typos ignored");m.className="dmsg"+(n<=2||n>=16?" bad":" ok");}
  s.addEventListener("input",draw);draw();};

DEMO.boot=function(){var host=$("#svcs"),m=$("#bootmsg"),r=$("#boot-reset");if(!host)return;
  var S=[{id:"es",n:"elasticsearch",d:[],t:"store + search"},{id:"kb",n:"kibana",d:["es"],t:"needs elasticsearch"},{id:"wm",n:"wazuh-manager",d:[],t:"analyses agent events"},{id:"fb",n:"filebeat",d:["es","wm"],t:"needs es + manager"},{id:"ag",n:"wazuh-agent",d:["wm"],t:"needs the manager"}],up={};
  function draw(){host.innerHTML=S.map(function(x){return '<button type="button" class="svc'+(up[x.id]===1?" up":up[x.id]===-1?" err":"")+'" data-id="'+x.id+'">'+x.n+'<small>'+x.t+'</small></button>'}).join("");
    $$(".svc",host).forEach(function(b){b.addEventListener("click",function(){start(b.getAttribute("data-id"))})});}
  function start(id){var x=S.filter(function(s){return s.id===id})[0];var miss=x.d.filter(function(d){return up[d]!==1});
    if(miss.length){up[id]=-1;m.textContent=x.n+" failed: cannot reach "+miss.map(function(d){return S.filter(function(s){return s.id===d})[0].n}).join(" + ");m.className="dmsg bad";}
    else{up[id]=1;var all=S.every(function(s){return up[s.id]===1});m.textContent=all?"all 5 running: pipeline ready":x.n+" active (running)";m.className="dmsg"+(all?" ok":"");}draw();}
  r.addEventListener("click",function(){up={};m.textContent="all stopped";m.className="dmsg";draw();});draw();};

DEMO.chain=function(){var host=$("#chk"),run=$("#chk-run"),fix=$("#chk-fix"),m=$("#chkmsg");if(!host)return;
  var C=[["attack reaches the host","grep Failed /var/log/auth.log"],["agent reads the file","grep auth.log /var/ossec/etc/ossec.conf"],["agent reaches the manager","nc -zv 10.0.0.5 1514"],["manager raises an alert","tail /var/ossec/logs/alerts/alerts.json"],["filebeat ships it","filebeat test output"],["index count rises","curl localhost:9200/wazuh-alerts-*/_count"]],fixed=false;
  function draw(state){host.innerHTML=C.map(function(c,i){var s=state[i]||"";return '<div class="row '+s+'"><span class="mk"></span><span>'+c[0]+'</span><code>'+esc(c[1])+'</code></div>'}).join("");}
  draw([]);
  run.addEventListener("click",function(){run.disabled=true;var st=[],i=0;
    (function step(){if(i>=C.length){m.textContent="all 6 hops pass: alert visible in Kibana";m.className="dmsg ok";run.disabled=false;return;}
      if(i===2&&!fixed){st[i]="bad";draw(st);m.textContent="hop 3 fails: connection to 1514 refused";m.className="dmsg bad";fix.disabled=false;run.disabled=false;return;}
      st[i]="ok";draw(st);i++;setTimeout(step,380);})();});
  fix.addEventListener("click",function(){fixed=true;fix.disabled=true;m.textContent="firewall rule added, check again";m.className="dmsg";draw([]);});};

DEMO.match=function(){var c=$("#mcontent"),nc=$("#mnocase"),host=$("#reqs"),m=$("#mmsg");if(!c)return;
  var R=[["GET /products?id=1 UNION SELECT user,pass FROM users--",1],["GET /search?q=<script>alert(1)<\/script>",0],["GET /products?id=7&sort=price",0],["GET /item?id=2%20union%20select%20null,version()--",1],["POST /login user=alice&pass=Selectric42",0]];
  function run(){var raw=c.value,needle=raw.replace(/%20/g," "),ci=nc.checked,hits=0,tp=0,fp=0;
    host.innerHTML=R.map(function(r){var hay=r[0].replace(/%20/g," ");var idx=needle?(ci?hay.toLowerCase().indexOf(needle.toLowerCase()):hay.indexOf(needle)):-1;var hit=idx>=0;
      if(hit){hits++;if(r[1])tp++;else fp++;}
      var shown=hit?esc(hay.slice(0,idx))+'<mark>'+esc(hay.slice(idx,idx+needle.length))+'</mark>'+esc(hay.slice(idx+needle.length)):esc(hay);
      return '<div class="req'+(hit?" hit":"")+'"><span>'+shown+'</span><span class="tag">'+(hit?"ALERT":"pass")+'</span></div>'}).join("");
    if(!needle){m.textContent="enter a content string";m.className="dmsg";return;}
    var good=tp===2&&fp===0;m.textContent=tp+"/2 injections caught, "+fp+" false positive"+(fp===1?"":"s")+(good?": clean rule":"");m.className="dmsg "+(good?"ok":"bad");}
  $("#mrun").addEventListener("click",run);c.addEventListener("keydown",function(e){if(e.key==="Enter")run()});nc.addEventListener("change",run);run();};

DEMO.tri=function(){var host=$("#queue"),m=$("#trimsg");if(!host)return;
  var A=[{lv:"h",t:"SSH brute force: 16 failures in 5 min",d:"source.ip 203.0.113.7 \u00b7 users admin, root \u00b7 host web01",ans:"tp",why:"Many usernames from one external IP in minutes: real brute force. Escalate and block."},
    {lv:"m",t:"Failed login burst",d:"source.ip 10.0.0.21 \u00b7 user deploy \u00b7 3 failures then success",ans:"fp",why:"Internal host, one known account, success right after: a mistyped password. Close and tune."},
    {lv:"h",t:"SQL injection pattern in URI",d:"source.ip 203.0.113.7 \u00b7 /products?id=1 UNION SELECT \u2026",ans:"tp",why:"Same IP as the brute force, with a working injection payload. Escalate into one incident."},
    {lv:"l",t:"Web scanner user agent",d:"source.ip 10.0.0.30 \u00b7 agent: Nikto \u00b7 change ticket CHG-104 open",ans:"fp",why:"Authorised scan under an open change ticket. Close, and add an exception for the scan window."}],open=A.length;
  host.innerHTML=A.map(function(a,i){return '<div class="al" id="al'+i+'"><span class="lv '+a.lv+'">'+{h:"HIGH",m:"MED",l:"LOW"}[a.lv]+'</span><div><h5>'+esc(a.t)+'</h5><p>'+esc(a.d)+'</p><div class="acts"><button class="btn sm" type="button" data-i="'+i+'" data-a="tp">True positive: escalate</button><button class="btn sm" type="button" data-i="'+i+'" data-a="fp">False positive: close</button><span class="fb" id="fb'+i+'"></span></div></div></div>'}).join("");
  $$(".acts button",host).forEach(function(b){b.addEventListener("click",function(){var i=+b.getAttribute("data-i"),a=A[i],ok=b.getAttribute("data-a")===a.ans,fb=$("#fb"+i);
    if(ok){$$('button[data-i="'+i+'"]',host).forEach(function(x){x.disabled=true});fb.style.color="var(--color-good)";fb.textContent="\u2713 "+a.why;$("#al"+i).classList.add("closed");open--;m.textContent=open?open+" open":"queue clear: 2 escalated, 2 closed";m.className="dmsg"+(open?"":" ok");}
    else{fb.style.color="var(--color-bad)";fb.textContent="\u2717 look again at the source and context";}})});};

DEMO.cfg=function(){var host=$("#cfg"),m=$("#cfgmsg");if(!host)return;
  var L=['server.host: "0.0.0.0"','server.port: 5601','elasticsearch.hosts: ["http://127.0.0.1:9200"]','elasticsearch.username: "kibana_system"','elasticsearch.password: "${KIBANA_PASS}"','server.port: 5601','telemetry.optIn: false'],BAD=5;
  host.innerHTML=L.map(function(l,i){return '<button type="button" data-i="'+i+'">'+esc(l)+'</button>'}).join("");
  $$("button",host).forEach(function(b){b.addEventListener("click",function(){var i=+b.getAttribute("data-i");
    if(i===BAD){b.className="right";m.textContent="line 6 repeats server.port: duplicate key, YAML refuses to load";m.className="dmsg ok";$$("button",host).forEach(function(x){x.disabled=true});}
    else{b.className="wrong";m.textContent="that line is valid, keep looking";m.className="dmsg bad";}})});};

/* ---- sections menu: three ways in (button, left-edge hover, S key) ---- */
var RAILMODE="sticky";
(function(){var edge=$("#edge"),rail=$("#rail"),read=$("#reading"),fill=$("#spinefill"),ot,ct,desk=matchMedia("(min-width:1000px)");
  function isOpen(){return rail.classList.contains("open")}
  function openAs(mode){clearTimeout(ct);clearTimeout(ot);RAILMODE=mode;rail.classList.add("open");syncScrim();hint(false);}
  function shut(){clearTimeout(ot);clearTimeout(ct);rail.classList.remove("open");RAILMODE="sticky";syncScrim();}
  window.toggleRail=function(){if(isOpen()&&RAILMODE==="sticky")shut();else openAs("sticky");};
  /* hover: peeks open, closes when the mouse leaves */
  edge.addEventListener("mouseenter",function(){if(!desk.matches||isOpen())return;clearTimeout(ct);ot=setTimeout(function(){openAs("hover")},150);});
  edge.addEventListener("mouseleave",function(){clearTimeout(ot);if(RAILMODE==="hover")ct=setTimeout(shut,300);});
  rail.addEventListener("mouseenter",function(){clearTimeout(ct);clearTimeout(ot);});
  rail.addEventListener("mouseleave",function(){if(RAILMODE==="hover")ct=setTimeout(shut,300);});
  edge.addEventListener("click",function(){toggleRail();});
  edge.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();toggleRail();}});
  document.addEventListener("keydown",function(e){var t=e.target.tagName;if((e.key==="s"||e.key==="S")&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&t!=="TEXTAREA"&&t!=="INPUT"&&t!=="SELECT"){e.preventDefault();toggleRail();}});
  desk.addEventListener("change",shut);
  /* reading spine: how far through this lesson */
  function spine(){var m=read.scrollHeight-read.clientHeight;fill.style.transform="scaleY("+(m>0?Math.min(1,read.scrollTop/m):1)+")";}
  read.addEventListener("scroll",spine,{passive:true});addEventListener("resize",spine,{passive:true});window.__spine=spine;
  /* one-time hint on the first visit */
  var hd=$("#edgehint");function hint(on){if(hd)hd.classList.toggle("hide",!on);}
  window.__edgeHint=function(){var seen=false;try{seen=localStorage.getItem("siem_edge_hint")==="1";localStorage.setItem("siem_edge_hint","1");}catch(e){}
    if(!seen&&desk.matches){setTimeout(function(){hint(true)},700);setTimeout(function(){hint(false)},6500);}};
})();

/* ---- smart guide ---- */
function renderGuide(){var g=$("#guide");if(!g)return;var left=[];
  LESSONS.forEach(function(L,i){if(!L.ref&&!isDone(i))left.push({i:i,t:L.title});});
  if(!left.length){g.innerHTML='<div class="empty">Every section solved: 100%.</div>';return;}
  g.innerHTML='<h4>STILL OPEN ('+left.length+')</h4>'+left.map(function(x){return '<button class="gi" type="button" onclick="go('+x.i+');hideGuide()"><span class="d"></span>'+esc(x.t)+'</button>';}).join("");}
function showGuide(){renderGuide();$("#guide").classList.add("show");}
function hideGuide(){var g=$("#guide");if(g)g.classList.remove("show");}
(function(){var btn=$("#guidebtn"),g=$("#guide"),gt;
  btn.addEventListener("mouseenter",function(){clearTimeout(gt);showGuide();});
  btn.addEventListener("mouseleave",function(){gt=setTimeout(hideGuide,240);});
  g.addEventListener("mouseenter",function(){clearTimeout(gt);});
  g.addEventListener("mouseleave",function(){gt=setTimeout(hideGuide,240);});
  btn.addEventListener("click",function(){g.classList.contains("show")?hideGuide():showGuide();});
  btn.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();showGuide();}});
})();
window.go=go;window.goPart=goPart;window.checkExercise=checkExercise;window.hintOne=hintOne;window.revealOne=revealOne;window.answerQuiz=answerQuiz;window.buildQuizSeq=buildQuizSeq;window.renderQuizStep=renderQuizStep;window.hideGuide=hideGuide;
window.__SIEM={LESSONS:LESSONS,QUIZ:QUIZ,kqlParse:kqlParse};

/* ---- launch gate: the stack boots itself ---- */
(function(){var gate=$("#gate");
  function boot(){loadDone();renderSide();renderPartNav();updateProgress();go(0);}
  if(!gate){boot();return;}
  if(reduce){gate.remove();boot();if(window.__edgeHint)window.__edgeHint();return;}
  var log=$("#glog"),done=false;
  var lines=[['hd','$ start siem'],['','elasticsearch  9200 ...... <span class="ok">ready</span>'],['','kibana         5601 ...... <span class="ok">ready</span>'],['','wazuh-manager  1514 ...... <span class="ok">listening</span>'],['','suricata       eve.json .. <span class="ok">writing</span>'],['','filebeat       ......... <span class="ok">shipping</span>'],['hd','13 lessons loaded, opening course']],i=0;
  boot();
  function finish(){if(done)return;done=true;if(window.__edgeHint)window.__edgeHint();gate.classList.add("gone");setTimeout(function(){if(gate.parentNode)gate.remove()},600);}
  (function nx(){if(done)return;if(i<lines.length){var d=document.createElement("div");if(lines[i][0])d.className=lines[i][0];d.innerHTML=lines[i][1];log.appendChild(d);i++;setTimeout(nx,i===1?260:230);}else setTimeout(finish,420);})();
  addEventListener("keydown",function(e){if(e.key==="Enter")finish()});gate.addEventListener("click",finish);
})();
"""

HTML = ("<!DOCTYPE html>\n<html lang=\"en\" class=\"no-js\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        "<title>SIEM: From Logs to Detections</title>\n"
        "<meta name=\"description\" content=\"A hands-on SIEM course: log sources, ingestion and ECS, Elasticsearch and KQL, Wazuh, Suricata, detection engineering and alert triage, with interactive practice and real commands.\">\n"
        "<style>" + CSS + "</style>\n</head>\n<body>" + BODY + "<script>" + JS + "</script>\n</body>\n</html>\n")
HTML = HTML.replace("__HG4__", HG4).replace("__HG5__", HG5).replace("__MM__", MM)
out = ROOT / "course" / "index.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(HTML)
print("wrote", out, len(HTML), "bytes")
