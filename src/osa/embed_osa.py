"""Vloží zkrácenou osu učiva (content/osa/cz-zv-1stupen.json) do index.html jako const OSA."""
import json, os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
d = json.load(open(os.path.join(R, "content/osa/cz-zv-1stupen.json"), encoding="utf-8"))
osa = {g: {s: [[t["id"], t["t"], t["mo"], t.get("les") or []] for t in ts] for s, ts in subs.items()} for g, subs in d["grades"].items()}
p = os.path.join(R, "index.html"); h = open(p, encoding="utf-8").read()
h, n = re.subn(r"const OSA=/\*@OSA\*/.*?/\*@END\*/", lambda m: "const OSA=/*@OSA*/" + json.dumps(osa, ensure_ascii=False, separators=(",", ":")) + "/*@END*/", h, count=1, flags=re.S)
assert n == 1
open(p, "w", encoding="utf-8").write(h); print("OSA vložena")
