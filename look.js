/* Vzhled: barevná schémata × světlý/tmavý režim (v94). Logo se nepřebarvuje. */
(function(){
var K="skolni-partak.look.v1";
var FLAT="0 1px 2px rgba(0,0,0,.06)";
function P(frame,head,side,txt,txt2,line,hl,hlink,acc,title,icon,card,card2,cline,ink,ink2,ink3,cardsh){
  return {frame:frame,head:head,side:side,txt:txt,txt2:txt2,line:line,hl:hl,hlink:hlink,acc:acc,title:title,icon:icon,card:card,card2:card2,cline:cline,ink:ink,ink2:ink2,ink3:ink3,cardsh:cardsh};
}
var S={
  limetka:{name:"Limetka",sw:["#12201B","#D4FF3A"],
    light:P("#F4F4F1","#F4F4F1","#ECECE7","#12201B","#5F6963","#DEDFD8","#12201B","#D4FF3A","#12201B","#12201B","#12201B","#FFFFFF","#F7F7F4","#E6E7E1","#12201B","#4A5650","#7F8983",FLAT),
    dark: P("#0E1512","#0E1512","#0E1512","#EEF2EF","#8C9A92","#22302A","#D4FF3A","#12201B","#D4FF3A","#EEF2EF","#D4FF3A","#16211C","#1B2822","#26352E","#EEF2EF","#A9B8AF","#78877F","none")},
  terakota:{name:"Písek a terakota",sw:["#E8552B","#EDE6D6"],
    light:P("#EDE6D6","#EDE6D6","#E4DBC6","#2B2622","#6E6358","#D6CBB3","#E8552B","#FFFFFF","#C9431D","#2B2622","#E8552B","#FFFDF8","#F8F3EA","#E8DFCE","#2B2622","#5E554C","#8C8176",FLAT),
    dark: P("#1A1613","#1A1613","#1E1916","#F3EDE4","#A3968A","#332B25","#E8552B","#FFFFFF","#FF8A5C","#F3EDE4","#FF8A5C","#241E1A","#2A231E","#3A312A","#F3EDE4","#BFB2A5","#8E8378","none")},
  ocean:{name:"Oceán",sw:["#0B3B3F","#7DE2D1"],
    light:P("#E6F4F2","#E6F4F2","#D9EEEB","#0B3B3F","#4E7A78","#C5E2DE","#0B3B3F","#7DE2D1","#11796D","#0B3B3F","#138A7C","#FFFFFF","#F3FAF9","#D6ECE9","#0D2B2D","#47605F","#728B89",FLAT),
    dark: P("#082427","#082427","#0A2A2E","#E8FBF8","#8FBDB7","#16424A","#7DE2D1","#082427","#7DE2D1","#E8FBF8","#7DE2D1","#0D3337","#103A3F","#1B4C52","#E8FBF8","#A6CCC7","#779E99","none")},
  neon:{name:"Neon",sw:["#1D1546","#FF3D8B"],game:true,
    light:P("#F3F0FF","#F3F0FF","#EAE5FF","#1D1546","#625A99","#DCD5FA","#FF3D8B","#FFFFFF","#D81F6E","#1D1546","#FF3D8B","#FFFFFF","#F8F6FF","#E6E0FB","#1D1546","#544C86","#8580B0",FLAT),
    dark: P("#0F1030","#0F1030","#131540","#F2F0FF","#9C98D6","#2A2D66","#FF5DA2","#FFFFFF","#FF5DA2","#F2F0FF","#FF5DA2","#171A44","#1D2050","#2C3070","#F2F0FF","#B7B4E8","#8582BE","none")},
  klasika:{name:"Klasika",sw:["#2A1570","#FFE14D"],classic:true}
};

/* Vlastní barva: jedno šoupátko (odstín) → celé schéma, světlé i tmavé, s hlídaným kontrastem (OKLCH). */
function oklch(L,C,h){
  function toRGB(L,C,h){ var a=C*Math.cos(h*Math.PI/180), b=C*Math.sin(h*Math.PI/180);
    var l=Math.pow(L+0.3963377774*a+0.2158037573*b,3), m=Math.pow(L-0.1055613458*a-0.0638541728*b,3), s=Math.pow(L-0.0894841775*a-1.2914855480*b,3);
    return [4.0767416621*l-3.3077115913*m+0.2309699292*s, -1.2684380046*l+2.6097574011*m-0.3413193965*s, -0.0041960863*l-0.7034186147*m+1.7076147010*s]; }
  var c=C, rgb=toRGB(L,c,h), i=0;
  while(i++<30 && rgb.some(function(v){return v<-0.0005||v>1.0005;})){ c*=0.9; rgb=toRGB(L,c,h); }
  return "#"+rgb.map(function(v){ v=Math.max(0,Math.min(1,v)); v=v<=0.0031308?12.92*v:1.055*Math.pow(v,1/2.4)-0.055; return ("0"+Math.round(v*255).toString(16)).slice(-2); }).join("").toUpperCase();
}
function custom(h){
  var o=function(L,C){ return oklch(L,C,h); };
  return {name:"Vlastní",sw:[o(0.30,0.08),o(0.86,0.17)],
    light:P(o(0.965,0.018),o(0.965,0.018),o(0.935,0.028),o(0.25,0.05),o(0.48,0.04),o(0.885,0.03),o(0.32,0.09),o(0.96,0.06),o(0.50,0.15),o(0.25,0.05),o(0.52,0.15),"#FFFFFF",o(0.978,0.01),o(0.915,0.02),o(0.22,0.03),o(0.44,0.03),o(0.58,0.02),FLAT),
    dark: P(o(0.17,0.03),o(0.17,0.03),o(0.17,0.03),o(0.95,0.015),o(0.70,0.03),o(0.28,0.035),o(0.86,0.16),o(0.20,0.04),o(0.86,0.16),o(0.95,0.015),o(0.86,0.16),o(0.21,0.03),o(0.24,0.03),o(0.31,0.035),o(0.95,0.01),o(0.76,0.02),o(0.62,0.02),"none")};
}
var ORDER=["limetka","terakota","ocean","neon","klasika"];
var MODES=[["light","Světlý"],["dark","Tmavý"],["system","Podle systému"]];
function load(){ try{ var o=JSON.parse(localStorage.getItem(K)||"null")||{}; var hue=(typeof o.hue==="number"&&o.hue>=0&&o.hue<360)?o.hue:130; return {scheme:(S[o.scheme]||o.scheme==="vlastni")?o.scheme:"limetka",mode:(o.mode==="light"||o.mode==="dark")?o.mode:"system",hue:hue}; }catch(e){ return {scheme:"limetka",mode:"system",hue:130}; } }
var mq=window.matchMedia?window.matchMedia("(prefers-color-scheme: dark)"):null;
function effDark(st){ return st.mode==="dark"||(st.mode==="system"&&mq&&mq.matches); }
function sch(st){ return st.scheme==="vlastni"?custom(st.hue):S[st.scheme]; }
function css(s,dark){
   if(!s||s.classic) return "";
  var c=dark?s.dark:s.light, tt=s.game?"uppercase":"none";
  var fg=s.game?"'Titan One','Arial Rounded MT Bold',sans-serif":"'Inter',system-ui,sans-serif";
  var v="--bg:"+c.card2+";--surface:"+c.card+";--surface-2:"+c.card2+";--line:"+c.cline+";--line-2:"+c.cline+";--ink:"+c.ink+";--ink-2:"+c.ink2+";--ink-3:"+c.ink3+
    ";--accent:"+c.acc+";--accent-ink:"+(dark?c.hlink:"#FFFFFF")+";--accent-soft:"+c.card2+";--accent-line:"+c.cline+
    ";--hl:"+c.hl+";--hlsh:"+c.hl+";--hlink:"+c.hlink+";--hlts:transparent;--gtitle:"+c.title+";--gink:"+c.cline+
    ";--f-sans:'Inter',system-ui,sans-serif;--f-game:"+fg+";";
  return "html:root[data-theme]{"+v+"}"+
  "body,body::before{background:"+c.frame+"!important}"+
  ".app{background:"+c.frame+"!important}.app::before{display:none!important}"+
  ".head{background:"+c.head+"!important;border-bottom:1px solid "+c.line+"!important;color:"+c.txt+"!important}"+
  ".logo b{color:"+c.txt+"!important;text-shadow:none!important;font-weight:800;letter-spacing:-.01em}"+
  ".logo span,.day small,.side .eyebrow,.side-foot,.clockbox .dt,.prog span,.day.hol small{color:"+c.txt2+"!important}"+
  ".days,.prog,.ibtn{background:transparent!important;border:1px solid "+c.line+"!important;color:"+c.txt+"!important}"+
  ".day{color:"+c.txt+"!important;text-transform:"+tt+"!important;font-weight:700}"+
  ".day[aria-pressed=\"true\"],.nav[aria-current=\"page\"]{background:"+c.hl+"!important;color:"+c.hlink+"!important;box-shadow:none!important}"+
  ".day[aria-pressed=\"true\"] small,.nav[aria-current=\"page\"] .dotc{color:"+c.hlink+"!important}"+
  ".ring-bg{stroke:"+c.line+"!important}.ring-fg{stroke:"+c.acc+"!important}"+
  ".side{background:"+c.side+"!important;border-right:1px solid "+c.line+"!important}"+
  ".nav{color:"+c.txt+"!important;text-transform:"+tt+"!important;letter-spacing:0!important;font-weight:600}"+
  ".nav .dotc{color:"+c.acc+"!important}"+
  ".tabs{background:"+c.head+"!important;border-top:1px solid "+c.line+"!important}.tab{color:"+c.txt2+"!important;text-transform:"+tt+"!important}.tab[aria-current=\"page\"]{color:"+c.txt+"!important}"+
  ".card{border:1px solid "+c.cline+"!important;box-shadow:"+c.cardsh+"!important;border-radius:1rem!important}"+
  ".card-h h2{color:"+c.title+"!important;text-transform:"+tt+"!important;letter-spacing:-.01em!important;font-weight:700}"+
  ".card-h>svg{color:"+c.icon+"!important}"+
  ".btn.primary{background:"+c.hl+"!important;color:"+c.hlink+"!important;box-shadow:none!important}"+
  ".clockbox{color:"+c.txt+"!important}"+
  ".cta{background:"+c.hl+"!important;color:"+c.hlink+"!important}";
}
function frameColor(st,dark){ var s=sch(st); if(!s||s.classic) return dark?"#111722":"#1E1250"; return (dark?s.dark:s.light).frame; }
var styleEl=null;
function apply(){
  var st=load(), dark=effDark(st), de=document.documentElement;
  de.setAttribute("data-theme",dark?"dark":"light"); de.setAttribute("data-scheme",st.scheme);
  if(!styleEl){ styleEl=document.createElement("style"); styleEl.id="look-css"; (document.head||de).appendChild(styleEl); }
  styleEl.textContent=css(sch(st),dark);
  var m=document.querySelectorAll('meta[name="theme-color"]');
  for(var i=0;i<m.length;i++){ m[i].removeAttribute("media"); m[i].setAttribute("content",frameColor(st,dark)); }
}
function set(k,v){ var st=load(); st[k]=v; try{ localStorage.setItem(K,JSON.stringify(st)); }catch(e){} apply(); }
if(mq){ var h=function(){ if(load().mode==="system") apply(); }; mq.addEventListener?mq.addEventListener("change",h):mq.addListener&&mq.addListener(h); }
function esc(s){ return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];}); }
function rainbow(){ var a=[]; for(var h=0;h<=360;h+=30) a.push(oklch(0.72,0.16,h%360)+" "+(h/3.6).toFixed(1)+"%"); return "linear-gradient(90deg,"+a.join(",")+")"; }
function pickerHtml(){
  var st=load();
  return '<div class="lk-row" role="radiogroup" aria-label="Barvy">'+ORDER.map(function(k){ var s=S[k];
      return '<button type="button" class="lk-sc" role="radio" aria-checked="'+(st.scheme===k)+'" data-lookscheme="'+k+'"><span class="lk-sw" style="background:'+s.sw[0]+'"><i style="background:'+s.sw[1]+'"></i></span>'+esc(s.name)+'</button>'; }).join("")+'</div>'+
    '<div class="lk-hue'+(st.scheme==="vlastni"?' on':'')+'"><label for="lkhue">Vlastní barva – posuň šoupátko</label><input id="lkhue" type="range" min="0" max="359" step="1" value="'+st.hue+'" data-lookhue style="background:'+rainbow()+'"></div>'+
    '<div class="lk-seg" role="radiogroup" aria-label="Režim">'+MODES.map(function(m){
      return '<button type="button" role="radio" aria-checked="'+(st.mode===m[0])+'" data-lookmode="'+m[0]+'">'+m[1]+'</button>'; }).join("")+'</div>';
}
function sectionHtml(){ return '<section class="setsec lk-sec" style="margin-bottom:1.4rem"><h3>🎨 Vzhled</h3><p class="muted">Barvy aplikace a světlý / tmavý režim. Dítě si je může přepnout i samo tlačítkem s paletou nahoře.</p>'+pickerHtml()+'</section>'; }
var ov=null;
function open(){ close(); ov=document.createElement("div"); ov.id="lookov"; ov.innerHTML='<div class="lk-box" role="dialog" aria-modal="true" aria-label="Vzhled"><div class="lk-h"><b>Vzhled</b><button type="button" class="lk-x" data-lookclose aria-label="Zavřít">✕</button></div><p class="lk-p">Vyber si barvy a jestli chceš světlý, nebo tmavý režim.</p><div class="lk-pick">'+pickerHtml()+'</div></div>'; document.body.appendChild(ov); }
function close(){ if(ov){ ov.remove(); ov=null; } }
function refresh(){ document.querySelectorAll(".lk-pick,.lk-sec").forEach(function(el){ if(el.classList.contains("lk-pick")) el.innerHTML=pickerHtml(); else el.outerHTML=sectionHtml(); }); }
document.addEventListener("click",function(e){
  var t=e.target.closest&&e.target.closest("[data-lookscheme],[data-lookmode],[data-lookopen],[data-lookclose],#lookov");
  if(!t) return;
  if(t.id==="lookov"){ if(e.target===t) close(); return; }
  e.stopPropagation();
  if(t.hasAttribute("data-lookopen")) return open();
  if(t.hasAttribute("data-lookclose")) return close();
  if(t.dataset.lookscheme) set("scheme",t.dataset.lookscheme);
  if(t.dataset.lookmode) set("mode",t.dataset.lookmode);
  refresh();
},true);
var hueT=0;
document.addEventListener("input",function(e){ var t=e.target; if(!t||!t.hasAttribute||!t.hasAttribute("data-lookhue")) return;
  var st=load(); st.scheme="vlastni"; st.hue=+t.value; try{ localStorage.setItem(K,JSON.stringify(st)); }catch(_){}
  apply(); document.querySelectorAll(".lk-sc").forEach(function(b){ b.setAttribute("aria-checked","false"); }); document.querySelectorAll(".lk-hue").forEach(function(b){ b.classList.add("on"); });
},true);
var st=document.createElement("style"); st.textContent=
 "@font-face{font-family:'Inter';font-style:normal;font-weight:100 900;font-display:swap;src:url(fonts/Inter-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}"+
 "@font-face{font-family:'Inter';font-style:normal;font-weight:100 900;font-display:swap;src:url(fonts/Inter-latinext.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}"+
 "#lookov{position:fixed;inset:0;z-index:9000;background:rgba(0,0,0,.45);display:grid;place-items:center;padding:1rem}"+
 ".lk-box{background:var(--surface);color:var(--ink);border-radius:1.2rem;padding:1.2rem 1.3rem 1.4rem;width:min(34rem,100%);box-shadow:0 20px 50px rgba(0,0,0,.35);font-family:var(--f-sans)}"+
 ".lk-h{display:flex;align-items:center;justify-content:space-between}.lk-h b{font-size:1.3rem}.lk-x{border:none;background:var(--surface-2);color:var(--ink);width:2.75rem;height:2.75rem;border-radius:.8rem;font-size:1.1rem}"+
 ".lk-p{margin:.3rem 0 1rem;color:var(--ink-2)}"+
 ".lk-row{display:grid;grid-template-columns:repeat(auto-fill,minmax(6.5rem,1fr));gap:.6rem;margin-bottom:1rem}"+
 ".lk-sc{display:flex;flex-direction:column;align-items:center;gap:.45rem;padding:.7rem .4rem;border-radius:.9rem;border:2px solid var(--line);background:var(--surface-2);color:var(--ink);font:600 .9rem var(--f-sans);min-height:44px}"+
 ".lk-sc[aria-checked=true]{border-color:var(--ink)}"+
 ".lk-sw{width:2.6rem;height:2.6rem;border-radius:.7rem;display:grid;place-items:center}.lk-sw i{width:1.05rem;height:1.05rem;border-radius:50%;display:block}"+
 ".lk-hue{margin:0 0 1rem;padding:.75rem .9rem;border-radius:.9rem;border:2px solid var(--line);background:var(--surface-2)}.lk-hue.on{border-color:var(--ink)}"+
 ".lk-hue label{display:block;font:600 .9rem var(--f-sans);margin-bottom:.55rem;color:var(--ink)}"+
 ".lk-hue input{-webkit-appearance:none;appearance:none;width:100%;height:28px;border-radius:999px;outline:none;margin:0}"+
 ".lk-hue input::-webkit-slider-thumb{-webkit-appearance:none;width:34px;height:34px;border-radius:50%;background:#fff;border:3px solid var(--ink);box-shadow:0 2px 6px rgba(0,0,0,.3)}"+
 ".lk-hue input::-moz-range-thumb{width:30px;height:30px;border-radius:50%;background:#fff;border:3px solid var(--ink)}"+
 ".lk-seg{display:flex;gap:.3rem;padding:.3rem;border-radius:.9rem;background:var(--surface-2);border:1px solid var(--line)}"+
 ".lk-seg button{flex:1;border:none;background:transparent;color:var(--ink-2);font:600 .95rem var(--f-sans);border-radius:.65rem;min-height:44px}"+
 ".lk-seg button[aria-checked=true]{background:var(--surface);color:var(--ink);box-shadow:0 1px 3px rgba(0,0,0,.15)}";
(document.head||document.documentElement).appendChild(st);
apply();
window.LOOK={apply:apply,open:open,sectionHtml:sectionHtml,load:load,schemes:S};
})();
