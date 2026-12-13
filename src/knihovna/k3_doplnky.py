"""Doplňky knihovny 3. třídy (v115): témata osy RVP, která v aplikaci chyběla.
Spuštění: python3 src/knihovna/k3_doplnky.py  → vloží/aktualizuje lekce v index.html (LESSONS) a lessons.json."""
import json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
MN = {9: "září", 10: "říjen", 11: "listopad", 12: "prosinec", 1: "leden", 2: "únor", 3: "březen", 4: "duben", 5: "květen", 6: "červen"}


def mc(q, good, bad, e):
    return {"q": q, "a": [good] + bad, "c": 0, "e": e}


def P(title, icon, points):
    return {"title": title, "icon": icon, "points": points}


def TB(title, icon, cols, rows, points=None):
    x = {"title": title, "icon": icon, "table": {"cols": cols, "rows": rows}}
    if points:
        x["points"] = points
    return x


OUT = []


def lesson(id, subj, mo, title, intro, sections, quiz, watch=None, take=15):
    assert len(quiz) >= 15, (id, len(quiz))
    for x in quiz:
        assert x["a"][0] and len(set(x["a"])) == len(x["a"]), (id, x)
    OUT.append({"id": "k3-" + id, "subject": subj, "grade": 3, "lib": 1, "mo": mo, "title": title,
                "source": "Knihovna 3. třídy · " + MN[mo], "added": "2026-12-13", "intro": intro,
                "sections": sections, "watch": watch or [], "quiz": quiz, "take": take})


# ================= ČESKÝ JAZYK – SLOH =================
q = [
    mc("Z jakých tří částí má být vypravování?", "úvod, stať (hlavní část), závěr", ["nadpis, podpis, datum", "otázka, odpověď, pozdrav"], "Každé vypravování má začátek (úvod), hlavní část (stať) a konec (závěr)."),
    mc("Co patří do úvodu vypravování?", "kdo, kdy a kde", ["jak to celé dopadlo", "pozdrav a podpis"], "V úvodu představíme postavy, čas a místo."),
    mc("Co patří do závěru vypravování?", "jak příběh skončil", ["kdo jsou postavy", "seznam slov z příběhu"], "Závěr říká, jak to dopadlo, případně co jsme se naučili."),
    mc("Co je osnova?", "plán příběhu v bodech", ["podpis pod dopisem", "nadpis básně"], "Osnova je stručný plán: 1. … 2. … 3. … Podle ní pak píšeme."),
    mc("Proč je důležité dodržet pořadí událostí?", "aby příběhu čtenář rozuměl", ["aby byl příběh delší", "kvůli hezkému písmu"], "Události píšeme tak, jak šly po sobě: nejdřív, potom, nakonec."),
    mc("Která slova pomáhají řadit děje za sebou?", "nejdřív, potom, nakonec", ["modrý, velký, krásný", "a, i, nebo"], "Nejdřív…, potom…, nakonec… – tak čtenář ví, co bylo dřív."),
    mc("Když popisujeme předmět, píšeme hlavně…", "jak vypadá a k čemu slouží", ["co se mu stalo včera", "kdo ho vymyslel a kdy umřel"], "Popis: tvar, barva, velikost, materiál, k čemu se používá."),
    mc("Které slovo se hodí do popisu míče?", "kulatý", ["rychle", "včera"], "Popisujeme vlastnosti: kulatý, gumový, červený…"),
    mc("Co nepatří do popisu zvířete?", "co jsem měl k obědu", ["barva srsti", "jak velké je"], "U zvířete popisujeme vzhled, povahu, co jí, kde žije."),
    mc("Čím začíná dopis kamarádovi?", "oslovením, např. Milý Tome,", ["podpisem", "adresou na obálce"], "Dopis začíná oslovením. Za oslovením píšeme čárku."),
    mc("Čím dopis končí?", "pozdravem a podpisem", ["oslovením", "nadpisem"], "Na konci: Měj se hezky! Ahoj, tvůj Honza."),
    mc("Co nesmí chybět na obálce nebo pohlednici?", "adresa příjemce", ["obrázek zvířete", "dnešní rozvrh"], "Adresa: jméno, ulice a číslo domu, PSČ a obec."),
    mc("Jak napíšeme správně oslovení v dopise?", "Milá babičko,", ["milá babička", "Milá Babička."], "Oslovení píšeme s velkým písmenem na začátku, v 5. pádě a s čárkou."),
    mc("Co je PSČ?", "poštovní směrovací číslo", ["počet slov v článku", "podpis spolužáka"], "PSČ má 5 číslic, např. 110 00 Praha."),
    mc("Na co se hodí pohlednice?", "na krátký pozdrav z výletu", ["na dlouhé vypravování", "na seznam nákupu"], "Pohlednice je krátký pozdrav: Zdravím vás z hor!"),
    mc("Co řekneš, když chceš o něco požádat?", "Prosím, mohl bys…?", ["Dej mi to!", "Nic neříkám."], "Slušná žádost začíná slovem prosím."),
    mc("Co řekneš, když ti někdo pomohl?", "Děkuji.", ["Prosím tě, jdi.", "To nic."], "Poděkování je základ slušnosti."),
    mc("Jak se správně představíš?", "Dobrý den, jmenuji se…", ["Čau, co chceš?", "Kdo jste vy?"], "Pozdravíme a řekneme své jméno."),
    mc("Jak začneš telefonát s dospělým?", "Dobrý den, tady je Honza.", ["Haló, kdo to je?", "Čau!"], "Do telefonu se nejdřív pozdravíme a řekneme, kdo volá."),
    mc("Když mluvíš před třídou, máš…", "mluvit nahlas, zřetelně a dívat se na posluchače", ["mluvit rychle a potichu", "dívat se jen do země"], "Dobrý mluvčí mluví zřetelně a nespěchá."),
    mc("Co je vzkaz?", "krátká zpráva pro někoho, kdo není doma", ["dlouhý příběh", "básnička"], "Vzkaz: komu, co, kdo ho píše (např. Mami, jsem u Tomáše. Honza)."),
    mc("Které pořadí je v dopise správné?", "oslovení – text – pozdrav – podpis", ["podpis – text – oslovení", "text – oslovení – podpis – pozdrav"], "Dopis má pevné pořadí částí."),
]
lesson("sloh", "cj", 10, "Sloh: vypravování, popis, dopis",
       "Jak napsat příběh, popsat věc nebo zvíře a poslat dopis či pohlednici. A jak slušně mluvit s lidmi.",
       [P("Vypravování", "i-book", ["Má <b>úvod</b> (kdo, kdy, kde), <b>stať</b> (co se stalo) a <b>závěr</b> (jak to dopadlo).",
                                     "Nejdřív si napíšu <b>osnovu</b> – plán v bodech.",
                                     "Události řadím slovy <b>nejdřív – potom – nakonec</b>."]),
        P("Popis", "i-okc", ["Popisuji, <b>jak věc nebo zvíře vypadá</b>: tvar, barva, velikost, materiál.",
                             "U věci řeknu, <b>k čemu slouží</b>. U zvířete, co jí a kde žije."]),
        P("Dopis a pohlednice", "i-clip", ["<b>Oslovení</b> s čárkou: <i>Milá babičko,</i>",
                                           "Text → <b>pozdrav</b> → <b>podpis</b>.",
                                           "Na obálku nebo pohlednici patří <b>adresa</b>: jméno, ulice a číslo, <b>PSČ</b> a obec."]),
        P("Mluvíme s lidmi", "i-users", ["Pozdravím, představím se, poprosím, poděkuji, omluvím se.",
                                         "Mluvím <b>nahlas a zřetelně</b> a dívám se na toho, s kým mluvím."])],
       q, ["Za oslovením v dopise patří <b>čárka</b> a pak se pokračuje na dalším řádku."], take=15)

# ================= PRVOUKA – ŠKOLA A OBEC =================
q = [
    mc("Jak se jmenuje člověk, který stojí v čele obce?", "starosta", ["ředitel", "prezident"], "Obec vede starosta (ve velkém městě primátor)."),
    mc("Kdo stojí v čele hlavního města Prahy?", "primátor", ["král", "ředitel školy"], "Praha má primátora a její části mají své starosty."),
    mc("Kde se v obci vyřizují úřední věci?", "na obecním (městském) úřadě", ["v kině", "v cukrárně"], "Na úřadě si lidé vyřizují doklady, poplatky a další věci."),
    mc("Kdo vede školu?", "ředitel nebo ředitelka", ["starosta", "školník"], "Školu řídí ředitel, učí učitelé, o budovu se stará školník."),
    mc("Na čem se na přechodu přecházíme?", "na zelenou, a když nic nejede", ["na červenou, když spěchám", "kdekoli mezi auty"], "I na zelenou se rozhlédneme: vlevo, vpravo, vlevo."),
    mc("Jaké je číslo tísňového volání pro celou Evropu?", "112", ["123", "911"], "112 funguje v celé Evropě, i bez kreditu."),
    mc("Na jakém čísle jsou hasiči?", "150", ["155", "158"], "150 hasiči, 155 záchranka, 158 policie."),
    mc("Na jakém čísle je záchranná služba (sanitka)?", "155", ["150", "158"], "155 – zdravotnická záchranná služba."),
    mc("Na jakém čísle je policie?", "158", ["155", "150"], "158 – Policie ČR. Městská policie má 156."),
    mc("Co patří do adresy?", "ulice, číslo domu, PSČ a obec", ["oblíbená barva a jídlo", "jméno učitelky"], "Adresu by mělo každé dítě znát zpaměti."),
    mc("Čím se liší město od vesnice?", "město je větší a žije v něm víc lidí", ["ve městě nejsou domy", "na vesnici nejsou lidé"], "Ve městě je víc obchodů, úřadů a dopravy."),
    mc("Kam si půjdeme půjčit knížky?", "do knihovny", ["na poštu", "do lékárny"], "Knihovna knihy půjčuje, knihkupectví je prodává."),
    mc("Kde koupíme léky?", "v lékárně", ["v knihovně", "na nádraží"], "Léky prodává lékárna."),
    mc("Kam jdeme poslat dopis nebo balík?", "na poštu", ["do školy", "na hřiště"], "Pošta doručuje dopisy a balíky."),
    mc("Co uděláš, když se ztratíš ve městě?", "požádám o pomoc policistu nebo prodavačku a řeknu svou adresu", ["odejdu s cizím člověkem", "budu bloudit sám"], "Obrátím se na policistu, prodavače nebo jinou dospělou osobu v práci a řeknu své jméno a adresu."),
    mc("Proč máme ve škole pravidla (školní řád)?", "aby se všem dobře a bezpečně učilo", ["aby se nikdo nesměl smát", "aby se nemuselo učit"], "Pravidla chrání nás i ostatní."),
    mc("Jak se chováš ke spolužákům?", "ohleduplně – pomáhám a neubližuji", ["posmívám se jim", "beru jim věci"], "Ke spolužákům se chováme kamarádsky a s respektem."),
    mc("Co je plán obce?", "zmenšený obrázek obce shora", ["seznam obyvatel", "fotka starosty"], "Na plánu najdeme ulice, školu, úřad, nádraží…"),
    mc("Kde je nejbezpečnější cesta do školy?", "po chodníku a přes přechody", ["po silnici mezi auty", "přes koleje"], "Vyber si s rodiči bezpečnou cestu a choď po ní každý den."),
    mc("Co je obec?", "místo, kde lidé společně žijí – vesnice nebo město", ["jen jeden dům", "jen škola"], "Obec může být malá vesnice i velké město."),
]
lesson("skola-obec", "pu", 9, "Škola a obec, kde žiju",
       "Škola, pravidla a bezpečná cesta. Obec, kdo ji vede, kam pro co jít a čísla, na která voláme v nouzi.",
       [P("Škola", "i-book", ["Školu vede <b>ředitel</b>, učí <b>učitelé</b>.",
                              "<b>Školní řád</b> jsou pravidla, aby se všem dobře a bezpečně učilo.",
                              "Cesta do školy: po <b>chodníku</b>, přes <b>přechod</b>, rozhlédnu se vlevo – vpravo – vlevo."]),
        P("Obec", "i-users", ["Obec je <b>vesnice</b> nebo <b>město</b>. Vede ji <b>starosta</b>, Prahu <b>primátor</b>.",
                              "Na <b>obecním úřadě</b> se vyřizují úřední věci.",
                              "Moje <b>adresa</b>: ulice, číslo domu, PSČ, obec – umím ji zpaměti."]),
        TB("Kam pro co", "i-okc", ["Místo", "Co tam"], [["pošta", "dopisy a balíky"], ["knihovna", "půjčování knih"], ["lékárna", "léky"], ["nádraží", "vlaky a autobusy"], ["úřad", "úřední věci"]]),
        TB("Tísňová čísla", "i-alert", ["Číslo", "Kdo"], [["112", "jednotné evropské číslo"], ["150", "hasiči"], ["155", "záchranka"], ["158", "policie"], ["156", "městská policie"]])],
       q, ["Tísňová čísla: <b>150</b> hasiči, <b>155</b> záchranka, <b>158</b> policie, <b>112</b> všude v Evropě."], take=15)


def save():
    p = os.path.join(ROOT, "index.html")
    h = open(p, encoding="utf-8").read()
    m = re.search(r"const LESSONS=/\*@LESSONS\*/(\[.*?\])/\*@END\*/", h, re.S)
    L = json.loads(m.group(1))
    ids = {l["id"] for l in OUT}
    L = [l for l in L if l["id"] not in ids] + OUT
    js = json.dumps(L, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    h = h[:m.start(1)] + js + h[m.end(1):]
    open(p, "w", encoding="utf-8").write(h)
    pj = os.path.join(ROOT, "lessons.json")
    if os.path.exists(pj):
        d = json.load(open(pj, encoding="utf-8"))
        d["lessons"] = [l for l in d.get("lessons", []) if l["id"] not in ids] + OUT
        json.dump(d, open(pj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(OUT), "lekcí,", sum(len(l["quiz"]) for l in OUT), "otázek →", len(L), "lekcí celkem")


if __name__ == "__main__":
    save()
