// Školní parťák – účty rodin (rodič: e-mail + heslo, dítě: PIN), pozvánky, záloha dat dítěte.
// Úložiště: Upstash Redis (KV_REST_API_URL + KV_REST_API_TOKEN).
const crypto = require("crypto");
const URL_ = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
const TOK = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
const SESSION_TTL = 60 * 60 * 24 * 365; // přihlášení na zařízení vydrží rok

async function redis(cmd) {
  const r = await fetch(URL_, { method: "POST", headers: { Authorization: "Bearer " + TOK, "Content-Type": "application/json" }, body: JSON.stringify(cmd) });
  if (!r.ok) throw new Error("redis " + r.status);
  return (await r.json()).result;
}
const getJ = async k => { const v = await redis(["GET", k]); try { return v ? JSON.parse(v) : null; } catch (e) { return null; } };
const setJ = (k, v, ttl) => redis(ttl ? ["SET", k, JSON.stringify(v), "EX", String(ttl)] : ["SET", k, JSON.stringify(v)]);
const rnd = n => crypto.randomBytes(n).toString("hex");
const hashPw = (pw, salt) => crypto.scryptSync(String(pw), salt, 32).toString("hex");
const same = (a, b) => { const x = Buffer.from(String(a)), y = Buffer.from(String(b)); return x.length === y.length && crypto.timingSafeEqual(x, y); };
const clean = (s, n) => String(s == null ? "" : s).trim().slice(0, n || 80);
const ALPH = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
const inviteCode = () => { const b = crypto.randomBytes(8); let s = ""; for (let i = 0; i < 8; i++) s += ALPH[b[i] % ALPH.length]; return s.slice(0, 4) + "-" + s.slice(4); };

function readBody(req) {
  if (req.body && typeof req.body === "object") return Promise.resolve(req.body);
  return new Promise((res, rej) => { let d = ""; req.on("data", c => { d += c; if (d.length > 1200000) { rej(new Error("big")); req.destroy(); } }); req.on("end", () => { try { res(d ? JSON.parse(d) : {}); } catch (e) { rej(e); } }); });
}
async function limited(key, max, win) { const n = await redis(["INCR", "rl:" + key]); if (n === 1) await redis(["EXPIRE", "rl:" + key, String(win)]); return n > max; }
// pokrok dítěte: XP zvířátka + počet pokusů v testech (obojí jen roste)
function progress(d) { let x = 0; try { const P = JSON.parse(d["skolni-partak.pet.v1"] || "null"); x += (P && P.xp) || 0; } catch (e) {}
  try { const L = JSON.parse(d["skolni-partak.learn.v1"] || "null") || {}; for (const k in L) { const r = L[k]; if (r && typeof r === "object") x += (r.attempts || 0) * 5 + Object.keys(k === "_daily" ? r : {}).length * 5; } } catch (e) {} return x; }
const pubChild = c => ({ id: c.id, name: c.name, gender: c.gender || "m", grade: c.grade || 3, hasPin: !!c.pin, color: c.color || 0, dataAt: c.dataAt || 0, forceAt: c.forceAt || 0 });
const lpush = (k, v, keep) => redis(["LPUSH", k, JSON.stringify(v)]).then(() => redis(["LTRIM", k, "0", String((keep || 10) - 1)]));
const lrange = async (k, n) => ((await redis(["LRANGE", k, "0", String((n || 10) - 1)])) || []).map(x => { try { return JSON.parse(x); } catch (e) { return null; } }).filter(Boolean);
function summary(d) { const o = {}; try { const P = JSON.parse(d["skolni-partak.pet.v1"] || "null"); if (P) { o.pet = P.name || ""; o.xp = P.xp || 0; o.coins = P.coins || 0; o.items = (P.owned || []).length; } } catch (e) {}
  try { const L = JSON.parse(d["skolni-partak.learn.v1"] || "null") || {}; let t = 0; for (const k in L) if (L[k] && L[k].attempts) t += L[k].attempts; o.tests = t; } catch (e) {}
  try { const C = JSON.parse(d["skolni-partak.cfg.v1"] || "null"); if (C) o.child = C.child || ""; } catch (e) {} return o; }

async function session(token) {
  if (!token || !/^[a-f0-9]{48}$/.test(token)) return null;
  const s = await getJ("ss:" + token); if (!s) return null;
  const p = await getJ("pa:" + s.pid); if (!p || p.blocked) return null;
  if (!p.seen || Date.now() - p.seen > 3600000) { p.seen = Date.now(); await setJ("pa:" + p.id, p); }
  return p;
}
async function killSessions(pid) { const ts = (await redis(["SMEMBERS", "pss:" + pid])) || []; for (const t of ts) await redis(["DEL", "ss:" + t]); await redis(["DEL", "pss:" + pid]); return ts.length; }
async function children(p) { const out = []; for (const id of p.kids || []) { const c = await getJ("ch:" + id); if (c) out.push(c); } return out; }
async function newSession(p, req, how) { const t = rnd(24); await setJ("ss:" + t, { pid: p.id, at: Date.now() }, SESSION_TTL); await redis(["SADD", "pss:" + p.id, t]);
  const ip = String((req && req.headers["x-forwarded-for"]) || "").split(",")[0].trim(), ua = String((req && req.headers["user-agent"]) || "");
  const dev = /iPad/.test(ua) ? "iPad" : /iPhone/.test(ua) ? "iPhone" : /Android/.test(ua) ? "Android" : /Macintosh/.test(ua) ? "Mac" : /Windows/.test(ua) ? "Windows" : "jiné";
  await lpush("pl:" + p.id, { at: Date.now(), ip, dev, how: how || "login" }, 20); return t; }
async function me(p) { return { parent: { id: p.id, email: p.email, name: p.name, admin: !!p.admin }, kids: (await children(p)).map(pubChild) }; }

module.exports = async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  res.setHeader("Content-Type", "application/json; charset=utf-8");
  const send = (code, obj) => { res.statusCode = code; res.end(JSON.stringify(obj)); };
  if (!URL_ || !TOK) return send(503, { error: "nostore" });
  if (req.method !== "POST") return send(405, { error: "method" });
  const ip = String(req.headers["x-forwarded-for"] || "").split(",")[0].trim() || "x";
  try {
    const b = await readBody(req), a = b.a;
    if (a === "status") { const n = await redis(["SCARD", "parents"]); return send(200, { bootstrap: !n }); }

    if (a === "register") {
      if (await limited("reg:" + ip, 10, 3600)) return send(429, { error: "Příliš mnoho pokusů, zkus to za hodinu." });
      const email = clean(b.email, 120).toLowerCase(), pw = String(b.pass || ""), name = clean(b.name, 60);
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return send(400, { error: "Zkontroluj e-mail." });
      if (pw.length < 8) return send(400, { error: "Heslo musí mít aspoň 8 znaků." });
      if (await redis(["GET", "em:" + email])) return send(409, { error: "Tenhle e-mail už má účet – přihlas se." });
      const first = !(await redis(["SCARD", "parents"]));
      let inv = null;
      if (!first) {
        const code = clean(b.invite, 20).toUpperCase().replace(/[^A-Z0-9]/g, "").replace(/^(.{4})(.{4})$/, "$1-$2");
        inv = await getJ("inv:" + code);
        if (!inv || inv.used >= inv.max) return send(403, { error: "Pozvánkový kód neplatí nebo už byl použitý." });
        inv.used = (inv.used || 0) + 1; inv.by = (inv.by || []).concat([email]); await setJ("inv:" + code, inv);
      }
      const salt = rnd(16), p = { id: rnd(8), email, name, salt, pw: hashPw(pw, salt), kids: [], admin: first, at: Date.now(), inv: inv ? inv.code : null };
      await setJ("pa:" + p.id, p); await redis(["SET", "em:" + email, p.id]); await redis(["SADD", "parents", p.id]);
      return send(200, Object.assign({ token: await newSession(p, req, "registrace") }, await me(p)));
    }

    if (a === "login") {
      const email = clean(b.email, 120).toLowerCase();
      if (await limited("login:" + ip, 20, 900) || await limited("loginE:" + email, 10, 900)) return send(429, { error: "Příliš mnoho pokusů, zkus to za 15 minut." });
      const pid = await redis(["GET", "em:" + email]); const p = pid && await getJ("pa:" + pid);
      if (!p || !same(hashPw(b.pass || "", p.salt), p.pw)) return send(401, { error: "Špatný e-mail nebo heslo." });
      if (p.blocked) return send(403, { error: "Účet je zablokovaný. Ozvi se správci." });
      return send(200, Object.assign({ token: await newSession(p, req) }, await me(p)));
    }

    // vše dál potřebuje přihlášení rodiny
    const p = await session(b.token);
    if (!p) return send(401, { error: "Přihlášení vypršelo – přihlas se znovu." });

    if (a === "me") return send(200, await me(p));
    if (a === "logout") { await redis(["DEL", "ss:" + b.token]); await redis(["SREM", "pss:" + p.id, b.token]); return send(200, { ok: true }); }
    if (a === "chpw") {
      if (!same(hashPw(b.old || "", p.salt), p.pw)) return send(401, { error: "Současné heslo nesedí." });
      if (String(b.pass || "").length < 8) return send(400, { error: "Nové heslo musí mít aspoň 8 znaků." });
      p.salt = rnd(16); p.pw = hashPw(b.pass, p.salt); await setJ("pa:" + p.id, p); return send(200, { ok: true });
    }
    if (a === "checkPw") { if (await limited("pw:" + p.id, 10, 900)) return send(429, { error: "Příliš mnoho pokusů." }); return same(hashPw(b.pass || "", p.salt), p.pw) ? send(200, { ok: true }) : send(401, { error: "Špatné heslo." }); }

    if (a === "addChild" || a === "updChild") {
      let c;
      if (a === "addChild") { if ((p.kids || []).length >= 8) return send(400, { error: "Maximálně 8 dětí na rodinu." }); c = { id: rnd(8), pid: p.id, at: Date.now() }; }
      else { if (!(p.kids || []).includes(b.id)) return send(404, { error: "Dítě nenalezeno." }); c = await getJ("ch:" + b.id); }
      if (b.name != null) { c.name = clean(b.name, 40); if (!c.name) return send(400, { error: "Napiš jméno." }); }
      if (b.gender != null) c.gender = b.gender === "f" ? "f" : "m";
      if (b.grade != null) { const g = parseInt(b.grade, 10); c.grade = g >= 1 && g <= 9 ? g : 3; }
      if (b.color != null) c.color = parseInt(b.color, 10) % 8 || 0;
      if (b.pin != null) { const pin = String(b.pin); if (pin && !/^\d{4}$/.test(pin)) return send(400, { error: "PIN musí mít 4 číslice." }); if (pin) { c.pinSalt = rnd(8); c.pin = hashPw(pin, c.pinSalt + c.id); } else { delete c.pin; } }
      await setJ("ch:" + c.id, c);
      if (a === "addChild") { p.kids = (p.kids || []).concat([c.id]); await setJ("pa:" + p.id, p); }
      return send(200, Object.assign({ child: pubChild(c) }, await me(p)));
    }
    if (a === "delChild") {
      if (!(p.kids || []).includes(b.id)) return send(404, { error: "Dítě nenalezeno." });
      p.kids = p.kids.filter(x => x !== b.id); await setJ("pa:" + p.id, p); await redis(["DEL", "ch:" + b.id]); await redis(["DEL", "cd:" + b.id]);
      return send(200, await me(p));
    }
    if (a === "pin") {
      if (!(p.kids || []).includes(b.id)) return send(404, { error: "Dítě nenalezeno." });
      if (await limited("pin:" + b.id, 8, 600)) return send(429, { error: "Moc pokusů. Počkej 10 minut nebo zavolej rodiče." });
      const c = await getJ("ch:" + b.id); if (!c.pin) return send(200, { ok: true });
      return same(hashPw(String(b.pin || ""), c.pinSalt + c.id), c.pin) ? send(200, { ok: true }) : send(401, { error: "Špatný PIN." });
    }
    if (a === "save") {
      if (!(p.kids || []).includes(b.id)) return send(404, { error: "Dítě nenalezeno." });
      if (!b.data || typeof b.data !== "object") return send(400, { error: "data" });
      // ochrana: jiné zařízení s menším pokrokem nesmí přepsat data s větším pokrokem
      if (!b.force) { const old = await getJ("cd:" + b.id); if (old && old.data && old.dev !== clean(b.dev, 40) && progress(b.data) < progress(old.data)) return send(409, { error: "older", at: old.at }); }
      const raw = JSON.stringify(b.data); if (raw.length > 950000) return send(413, { error: "Data jsou moc velká." });
      const at = Date.now(); await setJ("cd:" + b.id, { at, dev: clean(b.dev, 40), data: b.data });
      const last = (await lrange("cdh:" + b.id, 1))[0]; if (!last || at - last.at > 3 * 3600000) await lpush("cdh:" + b.id, { at, dev: clean(b.dev, 40), data: b.data }, 12);
      const c = await getJ("ch:" + b.id); if (c) { c.dataAt = at; await setJ("ch:" + b.id, c); }
      return send(200, { ok: true, at });
    }
    if (a === "load") {
      if (!(p.kids || []).includes(b.id)) return send(404, { error: "Dítě nenalezeno." });
      return send(200, (await getJ("cd:" + b.id)) || { at: 0, data: null });
    }

    // správce: najít zálohy „Rodič v telefonu“ (pro obnovu ztracených dat dítěte)
    if (a === "snaps") {
      if (!p.admin) return send(403, { error: "Jen pro správce." });
      let cur = "0", keys = [], guard = 0;
      do { const r = await redis(["SCAN", cur, "MATCH", "pp:snap:*", "COUNT", "500"]); cur = String(r[0]); keys = keys.concat(r[1] || []); } while (cur !== "0" && ++guard < 40);
      const out = [];
      for (const k of keys.slice(0, 60)) { const v = await getJ(k); if (!v) continue; out.push({ k: k.slice(8), at: v.srvAt || v.at || 0, child: v.child || "", pet: v.pet || null, tests: (v.recent || []).length }); }
      out.sort((x, y) => y.at - x.at);
      return send(200, { snaps: out });
    }
    // ===== správa uživatelů (jen správce) =====
    if (a.indexOf("adm_") === 0) {
      if (!p.admin) return send(403, { error: "Jen pro správce." });
      const target = b.pid ? await getJ("pa:" + b.pid) : null;
      if (a === "adm_list") {
        const ids = (await redis(["SMEMBERS", "parents"])) || [], out = [];
        for (const id of ids) { const q = await getJ("pa:" + id); if (!q) continue; const kids = [];
          for (const c of await children(q)) kids.push(Object.assign(pubChild(c), { hist: await redis(["LLEN", "cdh:" + c.id]) }));
          const lg = (await lrange("pl:" + id, 1))[0];
          out.push({ id, email: q.email, name: q.name, at: q.at, admin: !!q.admin, blocked: !!q.blocked, seen: q.seen || 0, lastLogin: lg ? lg.at : 0, inv: q.inv, sessions: await redis(["SCARD", "pss:" + id]), kids }); }
        out.sort((x, y) => (y.seen || y.at) - (x.seen || x.at));
        return send(200, { families: out, me: p.id });
      }
      if (a === "adm_logins") { if (!target) return send(404, { error: "Účet nenalezen." }); return send(200, { logins: await lrange("pl:" + target.id, 20) }); }
      if (a === "adm_setpw") { if (!target) return send(404, { error: "Účet nenalezen." }); if (String(b.pass || "").length < 8) return send(400, { error: "Heslo musí mít aspoň 8 znaků." });
        target.salt = rnd(16); target.pw = hashPw(b.pass, target.salt); await setJ("pa:" + target.id, target); const n = await killSessions(target.id); return send(200, { ok: true, killed: n }); }
      if (a === "adm_block") { if (!target) return send(404, { error: "Účet nenalezen." }); if (target.id === p.id) return send(400, { error: "Sebe zablokovat nejde." });
        target.blocked = !!b.blocked; await setJ("pa:" + target.id, target); if (target.blocked) await killSessions(target.id); return send(200, { ok: true }); }
      if (a === "adm_kill") { if (!target) return send(404, { error: "Účet nenalezen." }); return send(200, { ok: true, killed: await killSessions(target.id) }); }
      if (a === "adm_del") { if (!target) return send(404, { error: "Účet nenalezen." }); if (target.id === p.id) return send(400, { error: "Sebe smazat nejde." });
        for (const id of target.kids || []) { await redis(["DEL", "ch:" + id]); await redis(["DEL", "cd:" + id]); await redis(["DEL", "cdh:" + id]); }
        await killSessions(target.id); await redis(["DEL", "pa:" + target.id]); await redis(["DEL", "em:" + target.email]); await redis(["DEL", "pl:" + target.id]); await redis(["SREM", "parents", target.id]); return send(200, { ok: true }); }
      if (a === "adm_hist") { const c = await getJ("ch:" + b.cid); if (!c) return send(404, { error: "Dítě nenalezeno." });
        const cur = await getJ("cd:" + b.cid), hist = await lrange("cdh:" + b.cid, 12);
        return send(200, { child: pubChild(c), current: cur && cur.data ? Object.assign({ at: cur.at, dev: cur.dev }, summary(cur.data)) : null, hist: hist.map((h, i) => Object.assign({ i, at: h.at, dev: h.dev }, summary(h.data))) }); }
      if (a === "adm_restore") { const c = await getJ("ch:" + b.cid); if (!c) return send(404, { error: "Dítě nenalezeno." });
        const h = (await lrange("cdh:" + b.cid, 12))[parseInt(b.i, 10)]; if (!h) return send(404, { error: "Záloha nenalezena." });
        const cur = await getJ("cd:" + b.cid); if (cur && cur.data) await lpush("cdh:" + b.cid, { at: Date.now(), dev: "před obnovou", data: cur.data }, 12);
        const at = Date.now(); await setJ("cd:" + b.cid, { at, dev: "správce", data: h.data }); c.dataAt = at; c.forceAt = at; await setJ("ch:" + b.cid, c); return send(200, { ok: true }); }
      if (a === "adm_export") { // úplný export dat (přesun na jiný server / záloha) – bez přihlášení a počítadel
        let cur = "0", keys = [], guard = 0;
        do { const r = await redis(["SCAN", cur, "COUNT", "500"]); cur = String(r[0]); keys = keys.concat(r[1] || []); } while (cur !== "0" && ++guard < 200);
        const out = [];
        for (const k of keys) { if (/^(rl|ss|pss):/.test(k)) continue; const t = await redis(["TYPE", k]); let ttl = await redis(["TTL", k]); ttl = ttl > 0 ? ttl : null;
          if (t === "string") out.push({ k, t, v: await redis(["GET", k]), ttl });
          else if (t === "set") out.push({ k, t, v: (await redis(["SMEMBERS", k])) || [], ttl });
          else if (t === "list") out.push({ k, t, v: (await redis(["LRANGE", k, "0", "-1"])) || [], ttl }); }
        return send(200, { v: 1, at: Date.now(), from: "upstash", keys: out });
      }
      if (a === "adm_invdel") { await redis(["DEL", "inv:" + clean(b.code, 20)]); await redis(["SREM", "invites", clean(b.code, 20)]); return send(200, { ok: true }); }
      return send(400, { error: "akce" });
    }
    // správa pozvánek – jen správce (první registrovaný účet)
    if (a === "invite" || a === "invites") {
      if (!p.admin) return send(403, { error: "Jen pro správce." });
      if (a === "invite") { const code = inviteCode(), inv = { code, max: Math.min(20, Math.max(1, parseInt(b.max, 10) || 1)), used: 0, note: clean(b.note, 60), at: Date.now() }; await setJ("inv:" + code, inv); await redis(["SADD", "invites", code]); }
      const codes = (await redis(["SMEMBERS", "invites"])) || []; const list = [];
      for (const c of codes) { const i = await getJ("inv:" + c); if (i) list.push(i); }
      list.sort((x, y) => y.at - x.at);
      return send(200, { invites: list.slice(0, 50), families: await redis(["SCARD", "parents"]) });
    }
    return send(400, { error: "akce" });
  } catch (e) {
    return send(500, { error: "Chyba serveru, zkus to znovu." });
  }
};
