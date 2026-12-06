# Baut die Handyversion aus der PC-Version: python3 build_mobile.py
# Quelle: ../index.html  ->  Ziel: index.html (in diesem Ordner). Die PC-Version bleibt unverändert.
import os
D=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(D,'..','index.html')).read()
icon=open(os.path.join(D,'icon.b64')).read().strip()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(o[:90],s.count(o));s=s.replace(o,n)
# --- App-Gefühl: kein Zoom, Vollbild auf dem Startbildschirm, Symbol ---
rep('<meta name="viewport" content="width=device-width,initial-scale=1">',
 '<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">\n'
 '<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n'
 '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n<meta name="apple-mobile-web-app-title" content="Kistenkammer">\n'
 '<meta name="theme-color" content="#081517">\n'
 f'<link rel="apple-touch-icon" href="data:image/png;base64,{icon}">\n<link rel="icon" href="data:image/png;base64,{icon}">')
# --- Pixelgröße: auf dem Handy feinere Pixel, damit die Räume genug Platz haben ---
rep("const buildBg=()=>{BW=Math.ceil(innerWidth/4);BH=Math.ceil(innerHeight/4);","const PXS=()=>Math.max(2.4,Math.min(4,innerWidth/160));\nconst buildBg=()=>{BW=Math.ceil(innerWidth/PXS());BH=Math.ceil(innerHeight/PXS());")
rep("const buildVault=()=>{VW=Math.ceil(innerWidth/4);VH=Math.ceil(innerHeight/4);","const buildVault=()=>{VW=Math.ceil(innerWidth/PXS());VH=Math.ceil(innerHeight/PXS());")
rep("SW=Math.ceil(innerWidth/4);SH=Math.ceil(innerHeight/4);","SW=Math.ceil(innerWidth/PXS());SH=Math.ceil(innerHeight/PXS());")
rep("hy:Math.round(VH*.79),hw,hh:","hy:Math.round(VH*.7),hw,hh:")
# Gemälde am Handy nicht größer werden lassen, wenn die Kiste kleiner ist
rep("h=Math.max(Math.min(160,innerHeight*.2),Math.min(innerHeight*.45,360,","h=Math.max(Math.min(120,innerHeight*.15),Math.min(innerHeight*.2,360,")
# --- Texte für Touch ---
rep("Über einen Skill fahren für Details","Antippen für Details, nochmal antippen zum Kaufen")
rep("Klicken zum Weiterspielen","Tippen zum Weiterspielen")
rep("'<small>Mehrere Kisten auf einmal: Mehrfach-Öffnen im Skilltree</small>'","''")
rep("Klicken zum Kaufen","Nochmal antippen zum Kaufen")
rep("Klicken zum Verkaufen","Nochmal antippen zum Verkaufen")
s=s.replace("anklicken: ${n}x öffnen","antippen: ${n}x öffnen").replace("anklicken zum Öffnen","antippen zum Öffnen")
# --- Navigation unten statt seitlicher Leisten ---
nav='''<nav class="mnav" id="mnav"><button data-go="l"><svg viewBox="0 0 8 8" shape-rendering="crispEdges"><path d="M1 3h6v5h-6z" fill="#8a5a32"/><path d="M0 2h8v1h-8zM1 1h6v1h-6z" fill="#c0303a"/><path d="M3 5h2v3h-2z" fill="#2a1608"/></svg><span>Laden</span></button><button data-mt="ups"><svg viewBox="0 0 8 8" shape-rendering="crispEdges"><path d="M3 0h2v1h1v1h1v2h-1v1h-1v1h-2v-1h-1v-1h-1v-2h1v-1h1z" fill="#f2b631"/><path d="M3 2h2v2h-2z" fill="#fff0a0"/><path d="M3 6h2v2h-2z" fill="#8a5a32"/></svg><span>Upgrades</span><i class="mdot" hidden></i></button><button data-go="k" class="on"><svg viewBox="0 0 8 8" shape-rendering="crispEdges"><path d="M0 3h8v5h-8z" fill="#a0632f"/><path d="M0 1h8v2h-8z" fill="#c88a48"/><path d="M3 3h2v2h-2z" fill="#f2b631"/></svg><span>Kiste</span></button><button data-mt="inv"><svg viewBox="0 0 8 8" shape-rendering="crispEdges"><path d="M1 3h6v5h-6z" fill="#a08a5a"/><path d="M2 2h4v1h-4zM3 1h2v1h-2z" fill="#7a6a40"/><path d="M3 4h2v1h-2z" fill="#5a3a1e"/></svg><span class="minv">Beutel</span></button><button data-go="v"><svg viewBox="0 0 8 8" shape-rendering="crispEdges"><path d="M1 6h6v2h-6zM2 4h4v2h-4zM3 2h2v2h-2z" fill="#f2b631"/><path d="M3 2h1v1h-1zM2 4h1v1h-1z" fill="#fff0a0"/></svg><span>Schatz&shy;kammer</span></button></nav>
<nav class="tabs px" id="tabs">'''
rep('<nav class="tabs px" id="tabs">',nav)
css='''
/* ===== Handyversion ===== */
html{touch-action:manipulation;-webkit-text-size-adjust:100%;overscroll-behavior:none}
body{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;-webkit-tap-highlight-color:transparent;overscroll-behavior:none}
:root{--nav:calc(60px + env(safe-area-inset-bottom))}
.vbtn{display:none!important}
.mnav{position:fixed;left:0;right:0;bottom:0;z-index:20;display:flex;height:var(--nav);padding:4px 4px env(safe-area-inset-bottom);background:#081517;border-top:4px solid var(--edge);gap:4px}
.mnav button{flex:1;position:relative;text-align:center;line-height:1.15;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font-family:var(--pf);font-size:9px;color:var(--mute);background:#10292a;border:3px solid var(--edge);box-shadow:none;min-height:0;padding:0}
.mnav button svg{width:24px;height:24px}
.mnav button.on{color:#3a2400;background:var(--gold)}.mnav .mdot{position:absolute;top:4px;right:8px;width:8px;height:8px;background:var(--coral)}#tabs{display:none!important}
.recent{padding-top:calc(6px + env(safe-area-inset-top))}
.top{padding-left:12px!important;padding-right:12px!important}
.stage{padding-bottom:calc(var(--nav) + 14px)!important}
.tstats{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin:0 8px 8px!important}.tstats::-webkit-scrollbar{display:none}.ts{flex:0 0 auto}
.tabs{bottom:calc(var(--nav) + 8px)!important}
.tab{min-height:46px}
.crate{width:min(225px,52vw,24dvh)}
.tiers{flex-wrap:nowrap;overflow-x:auto;justify-content:flex-start;width:100vw;padding:2px 14px 8px;scroll-snap-type:x proximity;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.tiers::-webkit-scrollbar{display:none}
.tiers{-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 18px,#000 calc(100% - 18px),transparent);mask-image:linear-gradient(90deg,transparent 0,#000 18px,#000 calc(100% - 18px),transparent)}
.tier{flex:0 0 auto;scroll-snap-align:center}
.panel{left:0!important;right:0!important;width:auto!important;top:auto!important;bottom:var(--nav)!important;height:min(66dvh,640px)!important;border-left:0!important;border-right:0!important}
.tree{touch-action:none}
.vcoll,.vdeko{left:50%!important;width:calc(100vw - 16px)!important;top:calc(50% + 10px)!important;height:calc(100dvh - var(--nav) - 90px)!important;margin-top:calc(var(--nav) / -2)}
.vopen{bottom:calc(var(--nav) + 10px)!important;min-height:52px!important;padding:0 18px!important}
.vdekob{left:8px!important;bottom:calc(var(--nav) + 76px)!important;min-height:44px!important;padding:0 12px!important}.vdekob span{display:inline!important;font-size:10px}
.vcbar{top:calc(10px + env(safe-area-inset-top))}
.shop .vcbar{left:10px!important;transform:none!important}.shop .vcbar .vcb{align-items:flex-start;text-align:left}
.supg{top:calc(6px + env(safe-area-inset-top))!important;right:6px!important;bottom:auto!important;left:auto!important;max-width:128px!important;min-width:0!important;min-height:40px!important;padding:3px 6px!important;font-size:9px!important;line-height:1.25}.supg small{font-size:11px!important;margin-top:2px!important}
.slvl{display:none}
.shint{top:calc(96px + env(safe-area-inset-top))!important;bottom:auto!important;left:12px!important;width:calc(100vw - 24px)!important;text-align:center;font-size:12px!important}
.spick{width:calc(100vw - 16px)!important}
.dk canvas{aspect-ratio:16/9}
.dgrid{grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}
.armed{outline:3px solid var(--gold2);outline-offset:2px}
#tipbox{max-width:min(320px,calc(100vw - 16px))}
#crate{touch-action:none;-webkit-touch-callout:none}#crate.holding{filter:drop-shadow(0 0 10px var(--gold2)) drop-shadow(0 8px 0 rgba(0,0,0,.35))}
.hint{font-size:14px}.status{font-size:12px}.sw{font-size:14px}
@media(max-height:760px){.crate{width:min(172px,45vw,20dvh)}.status{display:none}.sw{font-size:12px;margin-top:2px}.hint{font-size:12px}.tier{padding:4px 8px}.cnt{margin-top:2px}.top{top:68px}.recent .slot,.slot{width:50px;height:50px}.slot img{width:40px;height:40px}}
'''
rep("</style>",css+"</style>",1) if s.count("</style>")==1 else None
if css not in s:
    i=s.index("</style>");s=s[:i]+css+s[i:]
js='''
// ===== Handyversion: Navigation, Wischen, Antippen =====
const mGo=r=>{if(r==='v'){if(inShop)goShop(false);goVault(true)}else if(r==='l'){if(inVault)goVault(false);goShop(true)}else{if(inVault)goVault(false);if(inShop)goShop(false)}};
const mNavSync=()=>{const r=inVault?'v':inShop?'l':'k';document.querySelectorAll('#mnav button[data-go]').forEach(b=>b.classList.toggle('on',b.dataset.go===r&&!(r==='k'&&tab)));
 document.querySelectorAll('#mnav button[data-mt]').forEach(b=>b.classList.toggle('on',r==='k'&&tab===b.dataset.mt));const d=document.querySelector('#mnav .mdot');if(d)d.hidden=$('updot').hidden;const iv=$('invtitle').textContent.trim();const mi=document.querySelector('#mnav .minv');if(mi&&mi.textContent!==iv)mi.textContent=iv};
$('mnav').onclick=e=>{const mt=e.target.closest('button[data-mt]');if(mt){if(document.querySelector('.vault.trapping'))return;const go=()=>document.querySelector(`#tabs [data-tab=${mt.dataset.mt}]`).click();if(inVault||inShop){mGo('k');setTimeout(go,500)}else go();setTimeout(mNavSync,50);return}const b=e.target.closest('button[data-go]');if(!b||document.querySelector('.vault.trapping'))return;mGo(b.dataset.go);mNavSync()};
setInterval(mNavSync,300);
// Kistenauswahl: gewählte Kiste immer in die Mitte scrollen
let lastTierOn=null;const tierCenter=force=>{const t=$('tiers'),on=t.querySelector('.tier.sel');if(!on||(!force&&on.dataset.t===lastTierOn))return;const first=lastTierOn===null;lastTierOn=on.dataset.t;const tr=t.getBoundingClientRect(),orr=on.getBoundingClientRect();t.scrollTo({left:t.scrollLeft+orr.left-tr.left-t.clientWidth/2+orr.width/2,behavior:first?'auto':'smooth'})};
new MutationObserver(()=>tierCenter(false)).observe($('tiers'),{childList:true,subtree:true,attributes:true,attributeFilter:['class']});setTimeout(()=>tierCenter(true),300);addEventListener('resize',()=>setTimeout(()=>tierCenter(true),200));
// Wischen zwischen den Räumen
let sw0=null;
document.addEventListener('touchstart',e=>{const t=e.touches[0];sw0=e.touches.length===1&&!e.target.closest('.panel,.tree,.vcoll,.vdeko,.tiers,.spick,.reels,.reel,input,select,#mnav,.show')?{x:t.clientX,y:t.clientY,t:performance.now()}:null},{passive:true});
document.addEventListener('touchend',e=>{if(!sw0)return;const t=e.changedTouches[0],dx=t.clientX-sw0.x,dy=t.clientY-sw0.y,dt=performance.now()-sw0.t;sw0=null;
 if(dt>700||Math.abs(dx)<70||Math.abs(dy)>Math.abs(dx)*.6||document.querySelector('.vault.trapping')||collOpen||dekoOpen)return;
 const r=inVault?'v':inShop?'l':'k';const nx=dx<0?{l:'k',k:'v',v:'v'}[r]:{v:'k',k:'l',l:'l'}[r];if(nx!==r){mGo(nx);mNavSync()}},{passive:true});
// Antippen: erst Details zeigen, zweites Antippen kauft bzw. verkauft

// Gedrückt halten auf die Kiste: Kisten schnell hintereinander öffnen (Walzen werden dabei übersprungen)
let holdT=0,holdI=0,holding=false,holdSkip=null,holdShow=0,holdUsed=false;
const holdStop=()=>{clearTimeout(holdT);clearInterval(holdI);holdT=holdI=0;if(holding){holding=false;$('crate').classList.remove('holding');if(holdSkip!==null){S.skip=holdSkip;holdSkip=null}}};
$('crate').addEventListener('pointerdown',e=>{if(e.button)return;holdStop();holdUsed=false;holdT=setTimeout(()=>{holding=true;holdUsed=true;holdSkip=S.skip;S.skip=true;$('crate').classList.add('holding');if(navigator.vibrate)navigator.vibrate(15);
 holdI=setInterval(()=>{if(!$('show').hidden){if(!holdShow)holdShow=performance.now();else if(performance.now()-holdShow>1200){holdShow=0;hideShow()}return}holdShow=0;if(busy)return;if(canOpen()){holdStop();manualOpen();return}manualOpen()},60)},380)});
['pointerup','pointercancel','pointerleave'].forEach(ev=>$('crate').addEventListener(ev,holdStop));
$('crate').addEventListener('click',e=>{if(holdUsed){holdUsed=false;e.stopImmediatePropagation();e.preventDefault()}},true);
$('crate').addEventListener('contextmenu',e=>e.preventDefault());
let armedEl=null;
document.addEventListener('mousemove',e=>{if(armedEl)e.stopImmediatePropagation()},true);
document.addEventListener('click',e=>{const el=e.target.closest('[data-u],[data-sell]');if(!el){if(armedEl){armedEl.classList.remove('armed');armedEl=null}return}
 if(armedEl===el){el.classList.remove('armed');armedEl=null;return}
 e.stopPropagation();e.preventDefault();if(armedEl)armedEl.classList.remove('armed');tipEl=null;if(armedEl)armedEl.classList.remove('armed');armedEl=el;el.classList.add('armed');
 const r=el.getBoundingClientRect();el.dispatchEvent(new MouseEvent('mouseover',{bubbles:true,clientX:r.left+r.width/2,clientY:r.top}));
 const tb=$('tipbox');if(tb&&!tb.hidden){const w=tb.offsetWidth,h=tb.offsetHeight;tb.style.transform=`translate(${Math.max(8,Math.min(innerWidth-w-8,r.left+r.width/2-w/2))}px,${r.top-h-10<8?r.bottom+10:r.top-h-10}px)`}},true);
'''
anchor="setInterval(save,5000);"
rep(anchor,js+anchor)
open(os.path.join(D,'index.html'),'w').write(s)
print('Handyversion gebaut:',len(s))
