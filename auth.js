/* Portál školáka – přihlášení rodiny, výběr dítěte s PINem a záloha dat dítěte do cloudu.
   Data dítěte = všechny klíče "skolni-partak.*" v localStorage kromě klíčů zařízení.
   Přepnutí dítěte = uložit data do cloudu, nahradit klíče daty jiného dítěte, znovu načíst stránku. */
(function(){
"use strict";
const K_DEV="skolni-partak.dev.v1", K_PRE="skolni-partak.prefill", K_BAK="skolni-partak.devbak.v1", DEVICE_KEYS=[K_DEV,K_PRE,K_BAK,"skolni-partak.reloadfor"];
const API="/api/auth";
const LS=window.localStorage, _set=Storage.prototype.setItem, _rem=Storage.prototype.removeItem;
let dev=(()=>{ try{ return JSON.parse(LS.getItem(K_DEV)||"null")||{}; }catch(e){ return {}; } })();
if(!dev.id){ dev.id=Math.random().toString(36).slice(2,10); }
function saveDev(){ try{ _set.call(LS,K_DEV,JSON.stringify(dev)); }catch(e){} }
saveDev();
const isChildKey=k=>k&&k.indexOf("skolni-partak.")===0&&DEVICE_KEYS.indexOf(k)<0;
const childKeys=()=>Object.keys(LS).filter(isChildKey);
function snapshot(){ const o={}; childKeys().forEach(k=>{ o[k]=LS.getItem(k); }); return o; }
function hasLocalData(){ try{ const c=JSON.parse(LS.getItem("skolni-partak.cfg.v1")||"null"); return !!(c&&c.child)||!!LS.getItem("skolni-partak.onboarded")||!!LS.getItem("skolni-partak.learn.v1"); }catch(e){ return false; } }
async function api(a,body){ const r=await fetch(API,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(Object.assign({a,token:dev.token},body||{}))}); let j={}; try{ j=await r.json(); }catch(e){} if(!r.ok){ const err=new Error(j.error||("Chyba "+r.status)); err.status=r.status; throw err; } return j; }

/* ---------- záloha (sledování změn) ---------- */
let dirtyT=null, uploading=false;
function markDirty(k){ if(!isChildKey(k)||!dev.child||!dev.token) return; dev.dirty=1; clearTimeout(dirtyT); dirtyT=setTimeout(upload,12000); }
Storage.prototype.setItem=function(k,v){ const r=_set.call(this,k,v); if(this===LS) markDirty(k); return r; };
Storage.prototype.removeItem=function(k){ const r=_rem.call(this,k); if(this===LS) markDirty(k); return r; };
async function upload(){ if(!dev.child||!dev.token||uploading) return; uploading=true; dev.dirty=0;
  try{ const j=await api("save",{id:dev.child.id,data:snapshot(),dev:dev.id,force:!!dev.force}); dev.syncAt=j.at; dev.force=0; saveDev(); }
  catch(e){ if(e.status===409){ // jiné zařízení má víc pokroku – vzít jeho data
      try{ const cl=await api("load",{id:dev.child.id}); if(cl&&cl.data){ uploading=false; apply(dev.child,cl); return; } }catch(x){} }
    dev.dirty=1; if(e.status===401){ dev.token=null; saveDev(); } } finally{ uploading=false; saveDev(); } }
document.addEventListener("visibilitychange",()=>{ if(document.hidden&&dev.dirty) upload(); });
setInterval(()=>{ if(dev.dirty&&navigator.onLine!==false) upload(); },60000);

/* ---------- UI ---------- */
const COLORS=["#ff8a3d","#5b8def","#4caf50","#e05297","#9b6ad8","#16a3a3","#e0b000","#8d6e63"];
const st=document.createElement("style");
st.textContent=`
#spauth{position:fixed;inset:0;z-index:9999;display:flex;align-items:center;justify-content:center;background:radial-gradient(120% 80% at 50% -10%,#1f3a30 0%,#12201B 55%,#0b1511 100%);overflow:auto;font-family:'Inter',system-ui,-apple-system,sans-serif;color:#12201B;-webkit-font-smoothing:antialiased}
#spauth::before{content:"";position:fixed;width:520px;height:520px;right:-160px;bottom:-200px;border-radius:50%;border:2px solid rgba(212,255,58,.18);pointer-events:none}
#spauth::after{content:"";position:fixed;width:300px;height:300px;left:-120px;top:-110px;border-radius:50%;border:2px solid rgba(212,255,58,.12);pointer-events:none}
#spauth .spbox{display:block;height:auto;min-height:0;position:relative;z-index:1;box-sizing:border-box;background:#F4F4F1;border-radius:26px;box-shadow:0 24px 70px rgba(0,0,0,.45);padding:30px 32px 26px;width:min(460px,92vw);margin:28px 16px;text-align:center}
#spauth .spbox img:first-child,#spauth .spbox svg:first-child{border-radius:12px}
#spauth h1{position:static;line-height:1.1;font-family:'Inter',system-ui,sans-serif;font-weight:800;letter-spacing:-.02em;font-size:28px;margin:.25em 0 .25em;color:#12201B}
#spauth p{margin:.4em 0;line-height:1.45}
#spauth .spm{color:#55625C;font-size:.92rem}
#spauth form{display:flex;flex-direction:column;gap:.65rem;margin:1.1rem 0 .8rem;text-align:left}
#spauth label{display:flex;flex-direction:column;gap:.3rem;font-weight:600;font-size:.86rem;color:#2c3a34}
#spauth input,#spauth select{font:inherit;font-weight:400;font-size:17px;padding:.75rem .85rem;border-radius:12px;border:1.5px solid #DDE2DE;background:#fff;color:#12201B;-webkit-appearance:none;appearance:none}
#spauth select{background-image:linear-gradient(45deg,transparent 50%,#55625C 50%),linear-gradient(135deg,#55625C 50%,transparent 50%);background-position:calc(100% - 18px) 52%,calc(100% - 13px) 52%;background-size:5px 5px;background-repeat:no-repeat;padding-right:2.2rem}
#spauth input:focus,#spauth select:focus{outline:none;border-color:#12201B;box-shadow:0 0 0 3px rgba(212,255,58,.75)}
#spauth .spb{font:inherit;font-weight:700;font-size:17px;border:0;border-radius:14px;padding:.85rem 1.15rem;background:#12201B;color:#D4FF3A;box-shadow:none;cursor:pointer;transition:transform .08s}
#spauth .spb:active{transform:scale(.98)}
#spauth .spb.s{background:#E4E8E5;color:#12201B}
#spauth .spb.g{background:#D4FF3A;color:#12201B}
#spauth .splnk{background:none;border:0;color:#0E5C46;font:inherit;font-weight:600;text-decoration:underline;text-underline-offset:3px;cursor:pointer;padding:.35rem}
#spauth .sperr{color:#B3261E;font-weight:600;min-height:1.2em}
#spauth .spkids{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,170px));justify-content:center;gap:12px;margin:1.1rem 0}
#spauth .spkid{border:1.5px solid #DDE2DE;border-radius:20px;padding:16px 8px;background:#fff;box-shadow:none;cursor:pointer;font:inherit;color:#12201B;text-align:center}
#spauth .spkid:hover{border-color:#12201B}
#spauth .spav{width:64px;height:64px;border-radius:50%;margin:0 auto 10px;line-height:1;display:flex;align-items:center;justify-content:center;font-size:34px;color:#fff}
#spauth .spkid b{display:block;font-size:18px}#spauth .spkid small{color:#55625C}
#spauth .sppin{display:flex;justify-content:center;gap:14px;margin:14px 0}
#spauth .sppin i{width:18px;height:18px;border-radius:50%;border:2.5px solid #12201B}#spauth .sppin i.on{background:#12201B;box-shadow:0 0 0 3px #D4FF3A}
#spauth .sppad{display:grid;grid-template-columns:repeat(3,72px);gap:12px;justify-content:center;margin:10px 0}
#spauth .sppad button{height:72px;border-radius:50%;border:1.5px solid #DDE2DE;background:#fff;box-shadow:none;font:700 26px 'Inter',system-ui;color:#12201B;cursor:pointer;text-align:center;padding:0;display:flex;align-items:center;justify-content:center}
#spauth .sppad button:active{background:#D4FF3A;border-color:#12201B}
#spauth .sprow{display:flex;gap:.6rem;justify-content:center;flex-wrap:wrap;margin-top:.6rem}
#spauth .spinv{text-align:left;font-size:.92rem;border-top:1px solid #DDE2DE;padding:.5rem 0}
#spauth .spinv code{font-size:1.1rem;font-weight:700;letter-spacing:1px}
#spauth .shake{animation:spsh .35s}@keyframes spsh{25%{transform:translateX(-8px)}75%{transform:translateX(8px)}}
@media (max-width:480px){#spauth{align-items:flex-start}#spauth .spbox{padding:24px 20px 20px;margin:20px 12px;border-radius:22px}#spauth h1{font-size:24px}#spauth .sppad{grid-template-columns:repeat(3,64px);gap:10px}#spauth .sppad button{height:64px;font-size:24px}#spauth .spkids{grid-template-columns:repeat(2,minmax(0,1fr))}}
`;
document.head.appendChild(st);
let root=null;
function open(html){ if(!root){ root=document.createElement("div"); root.id="spauth"; (document.body||document.documentElement).appendChild(root); } root.innerHTML='<div class="spbox">'+html+'</div>'; SP.blocking=true; }
function close(){ if(root){ root.remove(); root=null; } SP.blocking=false; if(window.__onbCheck) try{ window.__onbCheck(); }catch(e){} }
const esc=s=>String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const $=s=>root&&root.querySelector(s);
function busy(on){ root&&root.querySelectorAll("button,input,select").forEach(b=>b.disabled=on); }
function err(m){ const e=$(".sperr"); if(e){ e.textContent=m||""; if(m){ const bx=$(".spbox"); bx.classList.remove("shake"); void bx.offsetWidth; bx.classList.add("shake"); } } }
const gradeTxt=g=>(g||3)+". třída";
const av=c=>'<div class="spav" style="background:'+COLORS[(c.color||0)%8]+'">'+(c.gender==="f"?"👧":"👦")+'</div>';

function screenLogin(msg){
  open('<img src="favicon.svg" alt="" width="56" height="56" style="display:block;margin:0 auto .7rem;border-radius:13px"><h1>Portál školáka</h1><p>Přihlas se e-mailem rodiče.</p><form id="spf"><label>E-mail<input name="email" type="email" autocomplete="email" required></label><label>Heslo<input name="pass" type="password" autocomplete="current-password" required></label><div class="sperr">'+esc(msg||"")+'</div><button class="spb" type="submit">Přihlásit se</button></form><p class="spm">Ještě nemáte účet? <button class="splnk" data-go="reg">Mám pozvánku</button></p>'+(hasLocalData()?'<p><button class="splnk" data-go="later">Teď ne – pokračovat bez přihlášení</button></p>':''));
  if($("[data-go=later]")) $("[data-go=later]").onclick=()=>{ dev.later=Date.now(); saveDev(); close(); };
  $("#spf").onsubmit=async e=>{ e.preventDefault(); const f=e.target.elements; busy(true); try{ const j=await api("login",{email:f.email.value,pass:f.pass.value}); loggedIn(j); }catch(x){ busy(false); err(x.message); } };
  $("[data-go=reg]").onclick=()=>screenReg();
}
async function screenReg(){
  let boot=false; try{ boot=(await api("status")).bootstrap; }catch(e){}
  open('<img src="favicon.svg" alt="" width="56" height="56" style="display:block;margin:0 auto .7rem;border-radius:13px"><h1>Nový účet rodiny</h1><p>'+(boot?'Jsi první – tvůj účet bude <b>správce</b> a bude moct zvát další rodiny.':'Portál školáka je zatím jen na pozvánku. Kód ti pošle správce.')+'</p><form id="spf">'+(boot?'':'<label>Pozvánkový kód<input name="invite" required placeholder="ABCD-1234" autocapitalize="characters"></label>')+'<label>Jméno rodiče<input name="name" autocomplete="name" placeholder="např. Jirka"></label><label>E-mail<input name="email" type="email" autocomplete="email" required></label><label>Heslo (aspoň 8 znaků)<input name="pass" type="password" autocomplete="new-password" minlength="8" required></label><div class="sperr"></div><button class="spb" type="submit">Vytvořit účet</button></form><p class="spm"><button class="splnk" data-go="login">Už mám účet – přihlásit</button></p>');
  const q=new URLSearchParams(location.search).get("pozvanka"); if(q&&$("[name=invite]")) $("[name=invite]").value=q;
  $("#spf").onsubmit=async e=>{ e.preventDefault(); const f=e.target.elements; busy(true); try{ const j=await api("register",{invite:f.invite?f.invite.value:"",name:f.name.value,email:f.email.value,pass:f.pass.value}); loggedIn(j); }catch(x){ busy(false); err(x.message); } };
  $("[data-go=login]").onclick=()=>screenLogin();
}
function loggedIn(j){ dev.token=j.token; dev.parent=j.parent; dev.kids=j.kids; dev.pwAt=Date.now(); saveDev(); screenKids(); }
function screenKids(note){
  const kids=dev.kids||[];
  open('<h1>Kdo jsi?</h1>'+(note?'<p>'+note+'</p>':'')+(kids.length?'<div class="spkids">'+kids.map(c=>'<button class="spkid" data-kid="'+c.id+'">'+av(c)+'<b>'+esc(c.name)+'</b><small>'+gradeTxt(c.grade)+'</small></button>').join("")+'</div>':'<p>V rodině zatím není žádné dítě. Přidej první.</p>')+
   '<div class="sprow"><button class="spb'+(kids.length?' s':'')+'" data-go="add">+ Přidat dítě</button>'+(dev.child?'<button class="spb s" data-go="back">Zpět</button>':'')+'</div>'+
   '<p class="spm" style="margin-top:1rem">Rodina: '+esc((dev.parent||{}).email||"")+' · <button class="splnk" data-go="parent">Pro rodiče</button></p>');
  root.querySelectorAll("[data-kid]").forEach(b=>b.onclick=()=>{ const c=kids.find(k=>k.id===b.dataset.kid); if(dev.child&&dev.child.id===c.id) return close(); c.hasPin?screenPin(c):choose(c); });
  $("[data-go=add]").onclick=()=>needParent(()=>screenAdd());
  if($("[data-go=back]")) $("[data-go=back]").onclick=()=>close();
  $("[data-go=parent]").onclick=()=>needParent(()=>screenParent());
}
function screenPin(c){
  let v=""; open(av(c)+'<h1>Ahoj, '+esc(c.name)+'!</h1><p>Zadej svůj PIN.</p><div class="sppin">'+'<i></i>'.repeat(4)+'</div><div class="sperr"></div><div class="sppad">'+[1,2,3,4,5,6,7,8,9,"←",0,"✓"].map(k=>'<button data-k="'+k+'">'+k+'</button>').join("")+'</div><p><button class="splnk" data-go="back">← Jiné dítě</button></p>');
  const dots=()=>root.querySelectorAll(".sppin i").forEach((d,i)=>d.classList.toggle("on",i<v.length));
  const go=async()=>{ busy(true); try{ await api("pin",{id:c.id,pin:v}); choose(c); }catch(x){ busy(false); v=""; dots(); err(x.message); } };
  root.querySelectorAll("[data-k]").forEach(b=>b.onclick=()=>{ const k=b.dataset.k; if(k==="←") v=v.slice(0,-1); else if(k==="✓"){ if(v.length===4) go(); return; } else if(v.length<4) v+=k; dots(); if(v.length===4) go(); });
  $("[data-go=back]").onclick=()=>screenKids();
}
function needParent(fn){ if(Date.now()-(dev.pwAt||0)<10*60*1000) return fn();
  open('<h1>Jen pro rodiče</h1><p>Zadej heslo rodičovského účtu.</p><form id="spf"><label>Heslo<input name="pass" type="password" autocomplete="current-password" required></label><div class="sperr"></div><button class="spb" type="submit">Pokračovat</button></form><p><button class="splnk" data-go="back">← Zpět</button></p>');
  $("#spf").onsubmit=async e=>{ e.preventDefault(); busy(true); try{ await api("checkPw",{pass:e.target.elements.pass.value}); dev.pwAt=Date.now(); saveDev(); fn(); }catch(x){ busy(false); err(x.message); } };
  $("[data-go=back]").onclick=()=>screenKids(); }
function screenAdd(edit){
  let pre={}; if(!edit&&hasLocalData()&&!dev.child){ try{ const c=JSON.parse(LS.getItem("skolni-partak.cfg.v1")||"{}"); pre={name:c.child,gender:c.gender,grade:parseInt(c.cls,10)||3}; }catch(e){} }
  const c=edit||{}, g=c.grade||pre.grade||3;
  open('<h1>'+(edit?'Upravit dítě':'Přidat dítě')+'</h1><form id="spf"><label>Jméno<input name="name" required value="'+esc(c.name||pre.name||"")+'"></label><label>Je to<select name="gender"><option value="m">kluk</option><option value="f"'+((c.gender||pre.gender)==="f"?" selected":"")+'>holka</option></select></label><label>Ročník (třída)<select name="grade">'+[1,2,3,4,5,6,7,8,9].map(n=>'<option value="'+n+'"'+(n===g?" selected":"")+'>'+n+'. třída</option>').join("")+'</select></label><label>PIN dítěte – 4 číslice'+(edit?' (prázdné = beze změny)':'')+'<input name="pin" inputmode="numeric" pattern="\\d{4}" maxlength="4" '+(edit?'':'required')+' placeholder="např. 1234"></label><label>Barva<select name="color">'+["oranžová","modrá","zelená","růžová","fialová","tyrkysová","žlutá","hnědá"].map((n,i)=>'<option value="'+i+'"'+(i===(c.color||0)?" selected":"")+'>'+n+'</option>').join("")+'</select></label><div class="sperr"></div><button class="spb" type="submit">'+(edit?'Uložit':'Přidat')+'</button></form><p><button class="splnk" data-go="back">← Zpět</button></p>');
  $("#spf").onsubmit=async e=>{ e.preventDefault(); const f=e.target.elements; if(f.pin.value&&!/^\d{4}$/.test(f.pin.value)) return err("PIN musí mít přesně 4 číslice.");
    busy(true); try{ const body={name:f.name.value,gender:f.gender.value,grade:f.grade.value,color:f.color.value}; if(f.pin.value) body.pin=f.pin.value; if(edit) body.id=edit.id;
      const j=await api(edit?"updChild":"addChild",body); dev.kids=j.kids; saveDev();
      if(edit){ if(dev.child&&dev.child.id===edit.id){ dev.child=j.child; saveDev(); } screenParent(); } else choose(j.child,true);
    }catch(x){ busy(false); err(x.message); } };
  $("[data-go=back]").onclick=()=>edit?screenParent():screenKids();
}
async function screenParent(){
  const p=dev.parent||{}; let inv="";
  open('<h1>Pro rodiče</h1><p class="spm">'+esc(p.email||"")+'</p><div class="spkids">'+(dev.kids||[]).map(c=>'<button class="spkid" data-ed="'+c.id+'">'+av(c)+'<b>'+esc(c.name)+'</b><small>'+gradeTxt(c.grade)+' · upravit</small></button>').join("")+'</div>'+
   (p.admin?'<div id="spinv"><p><b>Pozvánky pro další rodiny</b></p><div class="sprow"><button class="spb g" data-go="newinv">+ Nová pozvánka</button></div><div id="spinvl" class="spm">Načítám…</div></div>':'')+
   (LS.getItem(K_BAK)?'<p class="spm">Záloha z tohoto zařízení před posledním přepnutím: '+new Date(JSON.parse(LS.getItem(K_BAK)).at).toLocaleString("cs-CZ")+' <button class="splnk" data-go="restore">Obnovit ji</button></p>':'')+(p.admin?'<p><a class="spb g" style="display:inline-block;text-decoration:none" href="admin.html">🛠 Správa uživatelů</a></p>':'')+'<p><button class="splnk" data-go="chpw">Změnit heslo</button></p>'+'<div class="sprow" style="margin-top:1rem"><button class="spb s" data-go="back">← Zpět</button><button class="spb s" data-go="out">Odhlásit toto zařízení</button></div>');
  root.querySelectorAll("[data-ed]").forEach(b=>b.onclick=()=>screenAdd((dev.kids||[]).find(k=>k.id===b.dataset.ed)));
  $("[data-go=back]").onclick=()=>dev.child?close():screenKids();
  if($("[data-go=restore]")) $("[data-go=restore]").onclick=()=>{ if(!confirm("Obnovit data z poslední zálohy tohoto zařízení do aktuálního dítěte"+(dev.child?" ("+dev.child.name+")":"")+"? Současná data se nahradí.")) return; const B=JSON.parse(LS.getItem(K_BAK)); childKeys().forEach(k=>_rem.call(LS,k)); Object.keys(B.data).forEach(k=>{ if(isChildKey(k)) _set.call(LS,k,B.data[k]); }); dev.dirty=1; saveDev(); upload().then(()=>location.reload()); };
  $("[data-go=chpw]").onclick=()=>{ open('<h1>Změnit heslo</h1><form id="spf"><label>Současné heslo<input name="old" type="password" autocomplete="current-password" required></label><label>Nové heslo (aspoň 8 znaků)<input name="pass" type="password" autocomplete="new-password" minlength="8" required></label><div class="sperr"></div><button class="spb" type="submit">Uložit</button></form><p><button class="splnk" data-go="back">← Zpět</button></p>');
    $("#spf").onsubmit=async e=>{ e.preventDefault(); const f=e.target.elements; busy(true); try{ await api("chpw",{old:f.old.value,pass:f.pass.value}); alert("Heslo změněno."); screenParent(); }catch(x){ busy(false); err(x.message); } };
    $("[data-go=back]").onclick=()=>screenParent(); };
  $("[data-go=out]").onclick=async()=>{ if(!confirm("Odhlásit toto zařízení? Data dítěte zůstanou uložená v cloudu i tady.")) return; if(dev.dirty) await upload(); try{ await api("logout"); }catch(e){} dev.token=null; dev.parent=null; dev.kids=null; dev.child=null; saveDev(); screenLogin("Odhlášeno."); };
  if(p.admin){ const show=j=>{ const base=location.origin+"/?pozvanka="; $("#spinvl").innerHTML='<p>Rodin celkem: '+j.families+'</p>'+(j.invites.length?j.invites.map(i=>'<div class="spinv"><code>'+i.code+'</code> · použito '+i.used+'/'+i.max+(i.by&&i.by.length?' ('+esc(i.by.join(", "))+')':'')+'<br><small>'+esc(base+i.code)+'</small></div>').join(""):'<p>Zatím žádné pozvánky.</p>'); };
    api("invites").then(show).catch(e=>{ $("#spinvl").textContent=e.message; });
    $("[data-go=newinv]").onclick=async()=>{ try{ const j=await api("invite",{max:1}); show(j); const code=j.invites[0].code, link=location.origin+"/?pozvanka="+code; if(navigator.share) navigator.share({title:"Pozvánka do Portálu školáka",text:"Pozvánkový kód: "+code,url:link}).catch(()=>{}); else if(navigator.clipboard) navigator.clipboard.writeText(link).catch(()=>{}); }catch(e){ alert(e.message); } }; }
}
/* výběr dítěte na tomto zařízení */
async function choose(c,isNew){
  busy(true);
  // 1) uložit data dítěte, které tu bylo dosud
  if(dev.child&&dev.child.id!==c.id){ try{ await api("save",{id:dev.child.id,data:snapshot(),dev:dev.id}); }catch(e){ busy(false); err("Nepodařilo se uložit data – zkontroluj internet."); return; } }
  // 2) první přihlášení na iPadu, kde už aplikace běžela – nabídnout převzetí dat
  if(!dev.child&&hasLocalData()){
    let cloud=null; if(!isNew){ try{ cloud=await api("load",{id:c.id}); }catch(e){} }
    const useLocal=!cloud||!cloud.data?confirm("Na tomto iPadu už jsou data (morče, výsledky, nastavení). Převést je do profilu „"+c.name+"“?\n\nOK = převést · Zrušit = začít načisto"):!confirm("„"+c.name+"“ už má data uložená v cloudu ("+new Date(cloud.at).toLocaleString("cs-CZ")+").\n\nOK = použít data z cloudu · Zrušit = ponechat data z tohoto iPadu");
    if(useLocal){ dev.child=c; saveDev(); try{ const j=await api("save",{id:c.id,data:snapshot(),dev:dev.id}); dev.syncAt=j.at; }catch(e){ dev.dirty=1; } saveDev(); location.reload(); return; }
    if(cloud&&cloud.data){ apply(c,cloud); return; }
    wipe(); setPrefill(c); dev.child=c; dev.syncAt=0; saveDev(); location.reload(); return;
  }
  // 3) běžné přepnutí: načíst data dítěte z cloudu
  let cloud=null; if(!isNew){ try{ cloud=await api("load",{id:c.id}); }catch(e){ busy(false); err("Nepodařilo se načíst data – zkontroluj internet."); return; } }
  if(cloud&&cloud.data) return apply(c,cloud);
  wipe(); setPrefill(c); dev.child=c; dev.syncAt=0; saveDev(); location.reload();
}
function progress(d){ let x=0; try{ const P=JSON.parse(d["skolni-partak.pet.v1"]||"null"); x+=(P&&P.xp)||0; }catch(e){}
  try{ const L=JSON.parse(d["skolni-partak.learn.v1"]||"null")||{}; for(const k in L){ const r=L[k]; if(r&&typeof r==="object") x+=(r.attempts||0)*5+Object.keys(k==="_daily"?r:{}).length*5; } }catch(e){} return x; }
function wipe(){ // pojistka: před přepsáním uložit poslední data zařízení (obnova v Pro rodiče)
  if(hasLocalData()){ try{ _set.call(LS,K_BAK,JSON.stringify({at:Date.now(),child:dev.child?dev.child.name:null,data:snapshot()})); }catch(e){} }
  childKeys().forEach(k=>_rem.call(LS,k)); }
function apply(c,cloud){ wipe(); Object.keys(cloud.data).forEach(k=>{ if(isChildKey(k)&&cloud.data[k]!=null) _set.call(LS,k,cloud.data[k]); }); dev.child=c; dev.syncAt=cloud.at; dev.dirty=0; saveDev(); location.reload(); }
function setPrefill(c){ try{ _set.call(LS,K_PRE,JSON.stringify({child:c.name,gender:c.gender,cls:(c.grade||3)+". třída"})); }catch(e){} }

/* ---------- veřejné rozhraní pro aplikaci ---------- */
const SP=window.SP_AUTH={blocking:false,
  grade:()=>dev.child?(dev.child.grade||3):3,
  child:()=>dev.child||null,
  prefill:()=>{ try{ const p=JSON.parse(LS.getItem(K_PRE)||"null"); return p; }catch(e){ return null; } },
  clearPrefill:()=>{ try{ _rem.call(LS,K_PRE); }catch(e){} },
  open:()=>{ if(!dev.token) screenLogin(); else screenKids(); },
  parent:()=>{ if(!dev.token) screenLogin(); else needParent(()=>screenParent()); },
  syncNow:()=>upload(),
  forceSave:()=>{ dev.force=1; dev.dirty=1; saveDev(); return upload(); },
  isAdmin:()=>!!(dev.parent&&dev.parent.admin&&dev.token),
  snaps:()=>api("snaps"),
  settingsHtml:()=>{ const c=dev.child, p=dev.parent||{}; return '<section class="setsec" style="margin-bottom:1.4rem"><h3>👤 Účet rodiny</h3>'+(dev.token?'<p class="spm">Přihlášeno: <b>'+esc(p.email||"")+'</b>'+(c?' · dítě: <b>'+esc(c.name)+'</b> ('+gradeTxt(c.grade)+')':'')+'</p><p class="spm">Data dítěte se samy zálohují do cloudu'+(dev.syncAt?' – naposledy '+new Date(dev.syncAt).toLocaleString("cs-CZ",{day:"numeric",month:"numeric",hour:"2-digit",minute:"2-digit"}):'')+'.</p><div class="addrow"><button type="button" class="btn primary" data-spauth="spkids">Přepnout / přidat dítě</button><button type="button" class="btn" data-spauth="parent">Pro rodiče'+(p.admin?' a pozvánky':'')+'</button><button type="button" class="btn" data-spauth="sync">Zálohovat teď</button></div>':'<p class="spm">Zařízení není přihlášené.</p><div class="addrow"><button type="button" class="btn primary" data-spauth="spkids">Přihlásit</button></div>')+'</section>'; }
};
document.addEventListener("click",e=>{ const t=e.target.closest&&e.target.closest("[data-spauth]"); if(!t) return; e.preventDefault(); e.stopPropagation(); const a=t.dataset.spauth;
  if(a==="spkids") SP.open(); else if(a==="parent") SP.parent(); else if(a==="sync"){ const note=m=>{ try{ if(typeof window.toast==="function") return window.toast(m); }catch(x){} const d=document.createElement("div"); d.textContent=m; d.style.cssText="position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#12201B;color:#fff;padding:.7rem 1.1rem;border-radius:999px;font-weight:600;z-index:99999"; document.body.appendChild(d); setTimeout(()=>d.remove(),2600); }; note("Zálohuji…"); dev.dirty=1; upload().then(()=>{ note(dev.syncAt&&Date.now()-dev.syncAt<60000?"Zálohováno ✔":"Zálohu se nepodařilo odeslat – zkontroluj internet."); const el=document.querySelector("[data-spauth=sync]"); if(el&&window.render) try{ render(); }catch(x){} }); } },true);

/* ---------- start ---------- */
function start(){
  if(!dev.token){ if(hasLocalData()&&dev.later&&Date.now()-dev.later<20*3600*1000){ SP.blocking=false; return; } screenLogin(); return; }
  if(!dev.child){ screenKids(); return; }
  // na pozadí: obnovit údaje a zjistit, jestli jiné zařízení neuložilo novější data
  api("me").then(j=>{ dev.parent=j.parent; dev.kids=j.kids; const c=j.kids.find(k=>k.id===dev.child.id);
    if(!c){ dev.child=null; saveDev(); screenKids("Tento profil už v rodině není."); return; }
    const g=dev.child.grade; dev.child=c; saveDev();
    if(c.forceAt&&c.forceAt>(dev.syncAt||0)){ api("load",{id:c.id}).then(cl=>{ if(cl&&cl.data) apply(c,cl); }).catch(()=>{}); return; }
    if(c.dataAt&&c.dataAt>(dev.syncAt||0)+2000&&!dev.dirty){ api("load",{id:c.id}).then(cl=>{ if(cl&&cl.data&&cl.at>(dev.syncAt||0)){ if(progress(cl.data)>=progress(snapshot())) apply(c,cl); else upload(); } }).catch(()=>{}); }
    else if(g!==c.grade) location.reload();
    else if(!dev.syncAt) upload();
  }).catch(e=>{ if(e.status===401){ dev.token=null; saveDev(); screenLogin("Přihlášení vypršelo – přihlas se znovu."); } });
}
if(new URLSearchParams(location.search).get("pozvanka")&&!dev.token){ document.readyState==="loading"?document.addEventListener("DOMContentLoaded",()=>screenReg()):screenReg(); SP.blocking=true; }
else if(document.readyState==="loading"){ if((!dev.token&&!(hasLocalData()&&dev.later&&Date.now()-dev.later<20*3600*1000))||(dev.token&&!dev.child)) SP.blocking=true; document.addEventListener("DOMContentLoaded",start); } else start();
})();
