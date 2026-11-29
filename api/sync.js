// Školní parťák – synchronizace pro rodiče (iPad dítěte ⇄ telefon rodiče).
// Úložiště: Upstash Redis z Vercel Marketplace (proměnné KV_REST_API_URL + KV_REST_API_TOKEN
// nebo UPSTASH_REDIS_REST_URL + UPSTASH_REDIS_REST_TOKEN). Klíč k = 32 hex znaků, zná ho jen iPad a odkaz rodiče.
const URL_ = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
const TOK = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
const TTL = 60 * 60 * 24 * 120; // data vyprší po 120 dnech bez aktualizace

async function redis(cmd) {
  const r = await fetch(URL_, { method: "POST", headers: { Authorization: "Bearer " + TOK, "Content-Type": "application/json" }, body: JSON.stringify(cmd) });
  if (!r.ok) throw new Error("redis " + r.status);
  return (await r.json()).result;
}
async function getJ(key) { const v = await redis(["GET", key]); try { return v ? JSON.parse(v) : null; } catch (e) { return null; } }
async function setJ(key, val) { return redis(["SET", key, JSON.stringify(val), "EX", String(TTL)]); }
function readBody(req) {
  if (req.body && typeof req.body === "object") return Promise.resolve(req.body);
  return new Promise((res, rej) => { let d = ""; req.on("data", c => { d += c; if (d.length > 300000) { rej(new Error("big")); req.destroy(); } }); req.on("end", () => { try { res(d ? JSON.parse(d) : {}); } catch (e) { rej(e); } }); });
}

module.exports = async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  res.setHeader("Content-Type", "application/json; charset=utf-8");
  const send = (code, obj) => { res.statusCode = code; res.end(JSON.stringify(obj)); };
  if (!URL_ || !TOK) return send(503, { error: "nostore" });
  try {
    const q = new URL(req.url, "http://x").searchParams;
    const body = req.method === "POST" ? await readBody(req) : {};
    const k = String(body.k || q.get("k") || "");
    if (!/^[a-f0-9]{32}$/.test(k)) return send(400, { error: "key" });
    const SK = "pp:snap:" + k, PK = "pp:patch:" + k;
    if (req.method === "GET") {
      const [snap, patch] = await Promise.all([getJ(SK), getJ(PK)]);
      return send(200, { snap, patch });
    }
    if (req.method !== "POST") return send(405, { error: "method" });
    if (body.snap) { // iPad posílá stav, dostane zpět změny od rodiče
      if (JSON.stringify(body.snap).length > 250000) return send(413, { error: "big" });
      body.snap.srvAt = Date.now();
      await setJ(SK, body.snap);
      return send(200, { ok: true, patch: await getJ(PK) });
    }
    if (body.patch) { // rodič mění nastavení nebo posílá vzkaz
      const P = (await getJ(PK)) || {}, p = body.patch, now = Date.now();
      if (p.fitEvery != null && [0, 2, 3, 4, 5].includes(+p.fitEvery)) P.fitEvery = +p.fitEvery;
      if (p.msg && typeof p.msg.t === "string" && p.msg.t.trim()) P.msg = { t: p.msg.t.trim().slice(0, 300), from: String(p.msg.from || "Táta").slice(0, 30), ts: now };
      if (p.coins != null && +p.coins > 0 && +p.coins <= 100) P.gift = { coins: Math.round(+p.coins), ts: now, why: String(p.why || "").slice(0, 80) };
      P.ts = now;
      await setJ(PK, P);
      return send(200, { ok: true, patch: P });
    }
    return send(400, { error: "empty" });
  } catch (e) {
    return send(500, { error: "server" });
  }
};
