"""AJ – lekce 2: rodina, hračky, big/small/old/new (Explore Together 2, Lesson 5–6), z Chrisových sešitů 13. 12. 2026.
Domácí úkol do 18. 12. Spuštění: python3 src/knihovna/aj_lekce2.py"""
import json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
EN = "en-GB"


def mc(q, good, bad, e, col, say=None):
    x = {"q": q, "a": [good] + bad, "c": 0, "e": e, "col": col}
    if say:
        x["say"] = say; x["sayLang"] = EN
    return x


def write_word(word, cz, col):
    return {"q": "Poslechni a napiš anglicky: " + cz, "say": word, "sayLang": EN, "w": word, "a": [word], "c": 0,
            "e": "Správně: " + word + " = " + cz, "col": col}


def write_sent(sent, hint, col):
    return {"q": hint + "  Napiš celou větu.", "say": sent, "sayLang": EN, "w": sent, "wl": 1, "a": [sent], "c": 0,
            "e": "Správně: " + sent, "col": col}


F = [("grandad", "dědeček"), ("granny", "babička"), ("dad", "táta"), ("mum", "máma"), ("brother", "bratr"), ("sister", "sestra"), ("me", "já")]
T = [("car", "auto 🚗"), ("bike", "kolo 🚲"), ("scooter", "koloběžka 🛴"), ("guitar", "kytara 🎸"), ("ball", "míč ⚽"), ("doll", "panenka 🪆")]

Q = []
# --- 1 Rodina ---
Q += [mc("Co znamená grandad?", "dědeček", ["táta", "bratr"], "grandad = dědeček, dad = táta.", 1, "grandad"),
      mc("Co znamená granny?", "babička", ["máma", "sestra"], "granny = babička, mum = máma.", 1, "granny"),
      mc("Jak se řekne anglicky táta?", "dad", ["grandad", "brother"], "dad = táta. Grandad je dědeček – je v něm „grand“ (velký).", 1),
      mc("Jak se řekne anglicky máma?", "mum", ["granny", "sister"], "mum = máma.", 1),
      mc("Co znamená brother?", "bratr", ["sestra", "táta"], "brother = bratr, sister = sestra.", 1, "brother"),
      mc("Co znamená sister?", "sestra", ["bratr", "babička"], "sister = sestra.", 1, "sister"),
      mc("Co znamená „This is my granny.“?", "To je moje babička.", ["To je můj dědeček.", "Mám babičku."], "This is my … = To je můj / moje …", 1, "This is my granny."),
      mc("Jak řekneš „To je můj bratr.“?", "This is my brother.", ["This is my sister.", "I've got a brother."], "This is my brother.", 1),
      write_word("grandad", "dědeček", 1), write_word("granny", "babička", 1), write_word("brother", "bratr", 1), write_word("sister", "sestra", 1),
      write_sent("This is my mum.", "👩 To je moje máma.", 1)]
# --- 2 Hračky a I've got ---
Q += [mc("Co je a guitar?", "kytara", ["koloběžka", "panenka"], "guitar = kytara. Pozor na psaní: g-u-i-t-a-r.", 2, "guitar"),
      mc("Co je a scooter?", "koloběžka", ["kolo", "auto"], "scooter = koloběžka, bike = kolo.", 2, "scooter"),
      mc("Co je a doll?", "panenka", ["míč", "kytara"], "doll = panenka.", 2, "doll"),
      mc("Co znamená „I've got a bike.“?", "Mám kolo.", ["Nemám kolo.", "Jedu na kole."], "I've got = I have got = mám.", 2, "I've got a bike."),
      mc("Co znamená „I haven't got a ball.“?", "Nemám míč.", ["Mám míč.", "Hraju s míčem."], "I haven't got = nemám.", 2, "I haven't got a ball."),
      mc("Která věta je napsaná SPRÁVNĚ?", "I haven't got a car.", ["I havent got car.", "I have n't got a car."], "haven't = have + not, apostrof místo o. A před věcí je „a“.", 2),
      write_word("guitar", "kytara", 2), write_word("scooter", "koloběžka", 2), write_word("ball", "míč", 2), write_word("doll", "panenka", 2),
      write_sent("I've got a guitar.", "🎸 ✅ Mám kytaru.", 2), write_sent("I haven't got a bike.", "🚲 ❌ Nemám kolo.", 2),
      write_sent("I've got a scooter.", "🛴 ✅ Mám koloběžku.", 2)]
# --- 3 big, small, old, new ---
Q += [mc("Co znamená big?", "velký", ["malý", "starý"], "big = velký, small = malý.", 3, "big"),
      mc("Co znamená small?", "malý", ["nový", "velký"], "small = malý.", 3, "small"),
      mc("Co znamená old?", "starý", ["nový", "malý"], "old = starý, new = nový.", 3, "old"),
      mc("Co znamená new?", "nový", ["starý", "velký"], "new = nový.", 3, "new"),
      mc("Doplň: I've got ___ old doll.", "an", ["a", "the"], "Před old píšeme an – old začíná samohláskou (a, e, i, o, u).", 3),
      mc("Doplň: I've got ___ big ball.", "a", ["an", "–"], "big začíná souhláskou, proto a big ball.", 3),
      mc("Doplň: It's ___ new scooter.", "a", ["an", "–"], "new začíná souhláskou → a new scooter.", 3),
      mc("Jak řekneš „Je to malé auto.“?", "It's a small car.", ["It's a car small.", "It's small a car."], "Anglicky je vlastnost PŘED věcí: a small car.", 3),
      mc("Co znamená „It's small.“?", "Je malé.", ["Je velké.", "Je nové."], "It's = it is = je (to).", 3, "It's small."),
      mc("Které spojení je SPRÁVNĚ?", "an old guitar", ["a old guitar", "an new guitar"], "an old, ale a new.", 3),
      write_sent("It's a small car.", "🚗 Je to malé auto.", 3), write_sent("I've got an old doll.", "🪆 Mám starou panenku.", 3),
      write_sent("It's a big ball.", "⚽ Je to velký míč.", 3)]
for x in Q:
    assert len(set(x["a"])) == len(x["a"]), x

L = {"id": "aj-lekce2-rodina-hracky", "subject": "aj", "grade": 3,
     "title": "Lekce 2: rodina, hračky, big / small / old / new",
     "source": "Angličtina – Explore Together 2, Lesson 5–6 (sešit), domácí úkol do 18. 12. 2026",
     "added": "2026-12-13",
     "intro": "Členové rodiny, hračky, věty I've got / I haven't got a slova big, small, old, new. Tablet ti každé slovo přečte – poslouchej a piš.",
     "sections": [
         {"title": "Rodina – family", "icon": "i-users", "table": {"cols": ["anglicky", "česky"], "rows": [[e, c] for e, c in F]},
          "points": ["<b>This is my granny.</b> = To je moje babička.", "<b>grand</b>dad a <b>grand</b>ma/granny jsou dědeček a babička – „grand“ = o generaci výš."]},
         {"title": "Hračky – toys", "icon": "i-book", "table": {"cols": ["anglicky", "česky"], "rows": [[e, c] for e, c in T]},
          "points": ["<b>I've got a guitar.</b> = Mám kytaru. (I've = I have)", "<b>I haven't got a bike.</b> = Nemám kolo. (haven't = have not)", "Před věcí vždycky <b>a</b>: a car, a ball, a doll."]},
         {"title": "Jaké to je? big, small, old, new", "icon": "i-okc",
          "table": {"cols": ["anglicky", "česky", "s věcí"], "rows": [["big", "velký", "a big car"], ["small", "malý", "a small ball"], ["old", "starý", "an old doll"], ["new", "nový", "a new scooter"]]},
          "points": ["Před <b>old</b> je <b>an</b> (začíná samohláskou): <b>an old</b> doll.", "Vlastnost je <b>před</b> věcí: <b>It's small.</b> → <b>It's a small car.</b>"]},
         {"title": "Plán do pátku 18. 12.", "icon": "i-flag", "points": [
             "<b>Po:</b> Rodina – Učit se, pak test „Rodina“. Do sešitu 2× přepiš: grandad, granny, dad, mum, brother, sister.",
             "<b>Út:</b> Hračky – test „Hračky a I've got“. Do sešitu 3 věty I've got… a 3 věty I haven't got…",
             "<b>St:</b> big, small, old, new – test „Jaké to je?“. Do sešitu: a big car, a small ball, an old doll, a new scooter.",
             "<b>Čt:</b> Namíchat ze všech – celý test. Co nešlo, opravit.",
             "<b>Pá ráno:</b> 5 minut – Opravit chyby, nebo jen Učit se."]}],
     "watch": ["<b>grandad</b> = dědeček, <b>dad</b> = táta – v sešitě se to spletlo.",
               "<b>guitar</b> se píše g-u-i-t-a-r, <b>ball</b> má na konci dvě l.",
               "<b>haven't</b> = have + not, apostrof místo o: I haven't got. Ne „I have n't“.",
               "Před věcí nezapomeň <b>a</b>: and <b>a</b> pencil. Před old je <b>an</b>.",
               "Psaná podoba se liší od výslovnosti – slovo si vždycky poslechni a pak napiš."],
     "cols": [{"c": 1, "n": "Rodina", "s": "13 otázek"}, {"c": 2, "n": "Hračky a I've got", "s": "13 otázek"}, {"c": 3, "n": "Jaké to je?", "s": "13 otázek"}],
     "take": 20, "quiz": Q}


def save():
    p = os.path.join(ROOT, "index.html"); h = open(p, encoding="utf-8").read()
    m = re.search(r"const LESSONS=/\*@LESSONS\*/(\[.*?\])/\*@END\*/", h, re.S)
    A = [l for l in json.loads(m.group(1)) if l["id"] != L["id"]] + [L]
    js = json.dumps(A, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    open(p, "w", encoding="utf-8").write(h[:m.start(1)] + js + h[m.end(1):])
    print(L["id"], len(Q), "otázek")


if __name__ == "__main__":
    save()
