import json, random
R=random.Random(3)
MON=["","","","","","","","","","září","říjen","listopad","prosinec"]; MON+=[]
MN={9:"září",10:"říjen",11:"listopad",12:"prosinec",1:"leden",2:"únor",3:"březen",4:"duben",5:"květen",6:"červen"}
def mc(q,good,bad,e): return {"q":q,"a":[good]+bad,"c":0,"e":e}
def num(q,ans,e): return {"q":q,"w":str(ans),"num":1,"a":[str(ans)],"c":0,"e":e}
def wr(q,ans,e): return {"q":q,"w":ans,"a":[ans],"c":0,"e":e}
LIB=[]
def lesson(id,subj,mo,title,intro,sections,quiz,watch=None,take=15):
    assert len(quiz)>=10,(id,len(quiz))
    for x in quiz: assert x["a"][0] and len(set(x["a"]))==len(x["a"]),(id,x)
    LIB.append({"id":"k3-"+id,"subject":subj,"grade":3,"lib":1,"mo":mo,"title":title,"source":"Knihovna 3. třídy · "+MN[mo],"added":"2026-12-01","intro":intro,"sections":sections,"watch":watch or [],"quiz":quiz,"take":take})
P=lambda t,ic,pts:{"title":t,"icon":ic,"points":pts}
TB=lambda t,ic,cols,rows:{"title":t,"icon":ic,"table":{"cols":cols,"rows":rows}}

# ================= ČESKÝ JAZYK =================
AB="a b c č d ď e f g h ch i j k l m n ň o p q r ř s š t ť u v w x y z ž".split()
q=[mc("Které písmeno je v abecedě hned za H?","ch",["i","g"],"Po h následuje ch, teprve pak i."),
   mc("Kolik písmen má česká abeceda (i s ch)?","42",["26","33"],"Česká abeceda má 42 písmen i s ch a písmeny s háčky a čárkami."),
   mc("Které písmeno je v abecedě dřív?","č",["d","ch"],"Pořadí je c, č, d."),
   mc("Které písmeno je v abecedě před R?","q",["ř","s"],"…p, q, r, ř, s…")]
def order(ws): return sorted(ws,key=lambda w:[AB.index("ch") if w[i:i+2]=="ch" else (AB.index(w[i]) if w[i] in AB else 0) for i in range(len(w))])
sets=[["myš","kočka","auto"],["chleba","houska","ibis"],["řeka","rak","sova"],["čáp","cesta","dub"],["žába","zebra","vlak"],["šašek","sova","tygr"],["lipa","list","lev"],["koza","kolo","kost"]]
for s in sets:
    first=order([w.replace("ivan","Ivan") if False else w for w in s])[0]
    q.append(mc("Které slovo bude v abecedním pořadí první: "+", ".join(s)+"?",first,[w for w in s if w!=first],"Porovnáváme první písmena, když jsou stejná, tak druhá: "+", ".join(order(s))+"."))
q+= [mc("Proč se řadí slova podle abecedy?","aby se v seznamu (slovníku, telefonu) dalo rychle najít",["aby byla slova hezčí","aby se dala lépe vyslovit"],"Podle abecedy jsou seřazené slovníky, rejstříky, třídní kniha i kontakty."),
     mc("Když mají slova stejné první písmeno, podle čeho je seřadíme?","podle druhého písmene",["podle délky slova","podle posledního písmene"],"Např. kolo – kost – koza: rozhoduje až třetí písmeno."),
     mc("Které písmeno je poslední v abecedě?","ž",["z","y"],"Abeceda končí …x, y, z, ž.")]
lesson("abeceda","cj",9,"Abeceda a řazení slov","Naučíš se celou abecedu i s „ch“ a seřadit slova jako ve slovníku.",
 [P("Abeceda","i-book",["a, b, c, <b>č</b>, d, ď, e, f, g, h, <b>ch</b>, i, j, k, l, m, n, ň, o, p, q, r, <b>ř</b>, s, <b>š</b>, t, ť, u, v, w, x, y, z, <b>ž</b>","<b>ch</b> je jedno písmeno a stojí <b>za h</b>.","Písmena s háčkem stojí hned za písmenem bez háčku: c → č, r → ř, s → š, z → ž."]),
  P("Jak řadit slova","i-okc",["Porovnej <b>první písmeno</b>.","Když je stejné, porovnej <b>druhé</b>, pak třetí…","Příklad: <b>kolo – kost – koza</b>."])],q,["Nezapomeň: <b>ch</b> je až za <b>h</b>."])

q=[]
D=[("pes","podstatné jméno"),("strom","podstatné jméno"),("Praha","podstatné jméno"),("radost","podstatné jméno"),
   ("běhá","sloveso"),("spí","sloveso"),("psát","sloveso"),("zpíváme","sloveso"),
   ("modrý","přídavné jméno"),("veselá","přídavné jméno"),("velké","přídavné jméno"),("rychlý","přídavné jméno"),
   ("pět","číslovka"),("druhý","číslovka"),("já","zájmeno"),("on","zájmeno"),
   ("na","předložka"),("pod","předložka"),("a","spojka"),("ale","spojka"),("rychle","příslovce"),("včera","příslovce"),("haf","citoslovce"),("au","citoslovce")]
kinds=["podstatné jméno","sloveso","přídavné jméno","číslovka","zájmeno","předložka","spojka","příslovce","citoslovce"]
R.shuffle(D)
for w,k in D[:18]:
    bad=[x for x in kinds if x!=k]; R.shuffle(bad)
    q.append(mc("Jaký slovní druh je slovo „"+w+"“?",k,bad[:2],"„"+w+"“ je "+k+"."))
q+=[mc("Na co se ptáme u podstatných jmen?","kdo? co?",["co dělá?","jaký?"],"Podstatná jména jsou názvy osob, zvířat, věcí: kdo? co?"),
    mc("Na co se ptáme u sloves?","co dělá? co se s ním děje?",["kdo? co?","jaký? který?"],"Slovesa vyjadřují činnost nebo stav."),
    mc("Na co se ptáme u přídavných jmen?","jaký? který? čí?",["kdo? co?","kolik?"],"Přídavná jména říkají, jaká věc je."),
    mc("Kolik je v češtině slovních druhů?","10",["5","8"],"Slovních druhů je deset.")]
lesson("slovni-druhy","cj",1,"Slovní druhy","Každé slovo patří k nějakému slovnímu druhu. Naučíš se je poznávat podle otázek.",
 [TB("Slovní druhy","i-book",["slovní druh","otázka / příklad"],[["1. podstatná jména","kdo? co? – pes, Praha"],["2. přídavná jména","jaký? – modrý, veselá"],["3. zájmena","já, ty, on, my"],["4. číslovky","kolik? – pět, druhý"],["5. slovesa","co dělá? – běhá, spí"],["6. příslovce","jak? kde? kdy? – rychle, včera"],["7. předložky","na, pod, v, za"],["8. spojky","a, ale, nebo, protože"],["9. částice","ať, kéž, ano"],["10. citoslovce","haf, au, bum"]])],q,["Slovo <b>rychle</b> je příslovce (jak?), <b>rychlý</b> je přídavné jméno (jaký?)."],take=16)

q=[]
PJ=[("strom","mužský"),("hrad","mužský"),("pes","mužský"),("stůl","mužský"),("kluk","mužský"),
    ("kniha","ženský"),("růže","ženský"),("kost","ženský"),("píseň","ženský"),("škola","ženský"),
    ("město","střední"),("moře","střední"),("kuře","střední"),("nádraží","střední"),("auto","střední")]
for w,r in PJ: q.append(mc("Jaký rod má podstatné jméno „"+w+"“?",r,[x for x in ["mužský","ženský","střední"] if x!=r],"Řekneš: "+{"mužský":"ten","ženský":"ta","střední":"to"}[r]+" "+w+" → rod "+r+"."))
for jd,mn,bad in [("kočka","kočky",["kočkové","kočkami"]),("dům","domy",["dúmy","dómy"]),("auto","auta",["autové","autky"]),("dítě","děti",["dítěte","dítěty"]),("oko","oči",["oky","okové"]),("ucho","uši",["ucha","uchové"])]:
    q.append(mc("Jaké je množné číslo slova „"+jd+"“?",mn,bad,"Jeden kus: "+jd+", více kusů: "+mn+"."))
q+=[mc("Jak poznáme rod podstatného jména?","dosadíme ten / ta / to",["podle délky slova","podle prvního písmene"],"Ten = mužský, ta = ženský, to = střední.")]
lesson("podstatna-jmena","cj",2,"Podstatná jména – rod a číslo","Podstatná jména mají rod (ten, ta, to) a číslo (jeden nebo více).",
 [TB("Rod","i-book",["rod","pomocné slovo","příklad"],[["mužský","ten","ten strom, ten pes"],["ženský","ta","ta kniha, ta růže"],["střední","to","to město, to kuře"]]),
  P("Číslo","i-okc",["<b>jednotné</b> = jeden: kočka, dům","<b>množné</b> = více: kočky, domy","Pozor na výjimky: dítě → <b>děti</b>, oko → <b>oči</b>, ucho → <b>uši</b>."])],q)

q=[]
SL=[("píšu","1. osoba","jednotné","přítomný"),("píšeš","2. osoba","jednotné","přítomný"),("píše","3. osoba","jednotné","přítomný"),
    ("píšeme","1. osoba","množné","přítomný"),("píšete","2. osoba","množné","přítomný"),("píšou","3. osoba","množné","přítomný"),
    ("běžel jsem","1. osoba","jednotné","minulý"),("budeme číst","1. osoba","množné","budoucí"),("skočíš","2. osoba","jednotné","budoucí"),("hráli","3. osoba","množné","minulý")]
for f,o,c,t in SL:
    q.append(mc("V jaké osobě je sloveso „"+f+"“?",o,[x for x in ["1. osoba","2. osoba","3. osoba"] if x!=o],"„"+f+"“: "+o+", číslo "+c+"."))
for f,o,c,t in SL[5:]+SL[:2]:
    q.append(mc("V jakém čase je sloveso „"+f+"“?",t,[x for x in ["minulý","přítomný","budoucí"] if x!=t],"„"+f+"“ je čas "+t+"."))
q+=[mc("Co je infinitiv?","neurčitý tvar slovesa – končí na -t",["sloveso v minulém čase","rozkaz"],"Infinitiv: psát, číst, běžet, péct."),
    mc("Které sloveso je v infinitivu?","zpívat",["zpívám","zpíval"],"Infinitiv končí na -t (-ct)."),
    mc("Které sloveso je v čase budoucím?","budu kreslit",["kreslím","kreslil jsem"],"Čas budoucí: budu, budeš, bude… + infinitiv.")]
lesson("slovesa","cj",3,"Slovesa – osoba, číslo, čas","Slovesa říkají, co kdo dělá. Mají osobu, číslo a čas.",
 [TB("Osoba a číslo","i-book",["osoba","jednotné","množné"],[["1. (já / my)","píšu","píšeme"],["2. (ty / vy)","píšeš","píšete"],["3. (on / oni)","píše","píšou"]]),
  P("Čas","i-okc",["<b>minulý</b> – co se stalo: psal jsem","<b>přítomný</b> – co se děje teď: píšu","<b>budoucí</b> – co bude: budu psát / napíšu","<b>infinitiv</b> – neurčitý tvar: psát, číst, péct"])],q)

q=[]
VT=[("Venku prší.","oznamovací","."),("Půjdeš ven?","tázací","?"),("Zavři okno!","rozkazovací","!"),("Kéž by už byly prázdniny!","přací","!"),
    ("Máme nového psa.","oznamovací","."),("Kolik je hodin?","tázací","?"),("Pojď sem!","rozkazovací","!"),("Ať se ti daří!","přací","!")]
for v,d,z in VT: q.append(mc("Jaký druh věty je: „"+v+"“",d,[x for x in ["oznamovací","tázací","rozkazovací","přací"] if x!=d][:2],"„"+v+"“ – věta "+d+"."))
for v,d,z in VT[:4]: q.append(mc("Jaké znaménko patří za větu "+d+"?",z if d!="rozkazovací" else "vykřičník (nebo tečka)",["čárka","dvojtečka"],"Oznamovací → tečka, tázací → otazník, rozkazovací a přací → většinou vykřičník." ))
q+=[mc("Kolik vět je v souvětí „Šel jsem ven a potkal jsem kamaráda.“?","2",["1","3"],"Dvě slovesa (šel jsem, potkal jsem) → dvě věty → souvětí."),
    mc("Co je souvětí?","spojení dvou a více vět",["velmi dlouhé slovo","věta bez slovesa"],"Kolik je v souvětí sloves (přísudků), tolik je v něm vět."),
    mc("Čím začíná každá věta?","velkým písmenem",["malým písmenem","čárkou"],"Na začátku věty píšeme velké písmeno."),
    mc("Které slovo spojuje věty v souvětí: „Prší, proto zůstanu doma.“","proto",["prší","doma"],"Spojovací výraz je „proto“.")]
lesson("vety","cj",4,"Věta a souvětí, druhy vět","Poznáš druhy vět, správná znaménka a rozdíl mezi větou a souvětím.",
 [TB("Druhy vět","i-book",["věta","co dělá","znaménko"],[["oznamovací","něco sděluje","."],["tázací","ptá se","?"],["rozkazovací","přikazuje, prosí","! (.)"],["přací","vyjadřuje přání","!"]]),
  P("Věta a souvětí","i-okc",["<b>Věta</b> má jedno sloveso: Pes štěká.","<b>Souvětí</b> má dvě a více vět: Pes štěká, protože slyší zvonek.","Věty spojujeme slovy <b>a, ale, protože, když, proto</b>…"])],q)

q=[]
VJ=[("praha","Praha","město"),("vltava","Vltava","řeka"),("eva","Eva","jméno"),("sněžka","Sněžka","hora"),("alík","Alík","jméno zvířete"),("česko","Česko","stát"),("novák","Novák","příjmení"),("brno","Brno","město")]
for low,up,k in VJ: q.append(mc("Jak správně napíšeš: "+low+" ("+k+")?",up,[low,low.upper()],k.capitalize()+" je vlastní jméno → velké písmeno: "+up+"."))
for good,bad,e in [("Bydlím v Praze u řeky Vltavy.","Bydlím v praze u řeky vltavy.","Praha i Vltava jsou vlastní jména."),
                   ("Náš pes Rex rád běhá.","Náš Pes rex rád běhá.","Velké R má jméno psa, ne slovo pes."),
                   ("V létě pojedeme k moři.","V Létě pojedeme k Moři.","Léto a moře nejsou vlastní jména."),
                   ("Moje sestra Jana chodí do 1. třídy.","Moje Sestra jana chodí do 1. třídy.","Jana je jméno, sestra není.")]:
    q.append(mc("Která věta je napsaná správně?",good,[bad],e))
q+=[mc("Co je vlastní jméno?","jméno jedné konkrétní osoby, místa nebo zvířete",["každé podstatné jméno","jméno, které je dlouhé"],"Vlastní jména (Eva, Praha, Alík) píšeme s velkým písmenem."),
    mc("Které slovo píšeme s velkým písmenem?","Krkonoše",["hory","sníh"],"Krkonoše jsou jméno pohoří.")]
lesson("vlastni-jmena","cj",10,"Vlastní jména","Jména lidí, zvířat, měst, řek a hor píšeme s velkým písmenem.",
 [P("Velké písmeno píšeme","i-book",["<b>jména a příjmení</b>: Eva Nováková","<b>jména zvířat</b>: Alík, Micka","<b>města a obce</b>: Praha, Brno","<b>řeky, hory, státy</b>: Vltava, Sněžka, Česko","na <b>začátku věty</b>"]),P("Pozor","i-alert",["pes, město, řeka, hora – obecná jména → <b>malé</b> písmeno"])],q)

q=[mc("Kdo vystupuje v bajkách?","zvířata, která mluví a jednají jako lidé",["jen princezny","skuteční historičtí lidé"],"Bajky mají zvířecí hrdiny a na konci ponaučení."),
   mc("Co má bajka na konci?","ponaučení",["rým","obrázek"],"Bajka nás učí, jak se (ne)chovat."),
   mc("Jak často začíná pohádka?","Bylo nebylo…",["Vážení cestující…","Dne 5. května…"],"Typický pohádkový začátek."),
   mc("Co je typické pro pohádku?","kouzla a dobro nad zlem vítězí",["skutečná událost s datem","jen čísla"],"V pohádce se děje něco kouzelného a dobro vyhraje."),
   mc("Co je pověst?","vyprávění o skutečném místu nebo postavě, ale s vymyšlenými prvky",["vtip","návod na hru"],"Např. pověst o Praotci Čechovi."),
   mc("Na které hoře podle pověsti stál Praotec Čech?","na Řípu",["na Sněžce","na Blaníku"],"Z Řípu se rozhlédl po krajině."),
   mc("Kdo podle pověsti věštila slávu Prahy?","kněžna Libuše",["Popelka","Bivoj"],"Libuše prý viděla „město, jehož sláva hvězd se dotýká“."),
   mc("Koho si Libuše vzala za muže?","Přemysla Oráče",["Bivoje","Krakonoše"],"Přemysl orával pole ve Stadicích."),
   mc("Kdo podle pověsti spí v hoře Blaník?","blaničtí rytíři",["vodník","Krakonoš"],"Rytíři vyjedou na pomoc, až bude Čechům nejhůř."),
   mc("Co je verš?","jeden řádek básně",["celá kniha","nadpis"],"Verše se skládají do slok."),
   mc("Co je sloka?","skupina veršů v básni",["jedno slovo","ilustrace"],"Báseň mívá více slok."),
   mc("Co je rým?","zvukově stejný konec veršů",["první slovo básně","jméno autora"],"Např. pes – les, kočka – očka."),
   mc("Které slovo se rýmuje se slovem „myš“?","plyš",["kočka","dům"],"myš – plyš."),
   mc("Kdo napsal knihu?","autor (spisovatel)",["ilustrátor","čtenář"],"Obrázky kreslí ilustrátor."),
   mc("Jak se jmenuje vládce hor v Krkonoších z pověstí a pohádek?","Krakonoš",["Hloupý Honza","Rumcajs"],"Krakonoš hlídá Krkonoše.")]
lesson("literatura","cj",5,"Čtení: pohádka, bajka, pověst, báseň","Poznáš druhy vyprávění a básní a naučíš se slova verš, sloka a rým.",
 [TB("Druhy textů","i-book",["druh","poznáš podle"],[["pohádka","kouzla, dobro vítězí, „Bylo nebylo…“"],["bajka","mluvící zvířata, ponaučení"],["pověst","skutečné místo nebo postava + vymyšlený příběh"],["báseň","verše, sloky, rýmy"]]),
  P("Staré pověsti české","i-flag",["<b>Praotec Čech</b> přivedl lid na horu <b>Říp</b>.","<b>Libuše</b> věštila slávu Prahy a vzala si <b>Přemysla Oráče</b>.","V hoře <b>Blaník</b> spí rytíři."])],q)

# ================= MATEMATIKA =================
q=[]
for n in [347,508,690,912,75,406]:
    s,d,j=n//100,(n//10)%10,n%10
    q.append(mc("Kolik stovek, desítek a jednotek má číslo "+str(n)+"?",f"{s} S, {d} D, {j} J",[f"{d} S, {s} D, {j} J",f"{s} S, {j} D, {d} J"],f"{n} = {s} stovek + {d} desítek + {j} jednotek."))
for s,d,j in [(4,2,6),(7,0,3),(1,5,0),(9,9,9)]:
    n=s*100+d*10+j; q.append(num(f"Napiš číslo: {s} stovky, {d} desítky, {j} jednotky",n,f"{s}×100 + {d}×10 + {j} = {n}."))
for a,b in [(468,486),(709,790),(355,353),(1000,999),(640,604)]:
    z=">" if a>b else "<"
    q.append(mc(f"Doplň znaménko: {a} __ {b}",z,["<" if z==">" else ">","="],f"{a} {z} {b} – porovnáváme stovky, pak desítky, pak jednotky."))
for n in [299,500,860]:
    q.append(num(f"Které číslo následuje po čísle {n}?",n+1,f"Po {n} je {n+1}."))
    q.append(num(f"Které číslo je před číslem {n}?",n-1,f"Před {n} je {n-1}."))
lesson("cisla-1000","ma",10,"Čísla do 1000","Čteš, píšeš a porovnáváš trojmístná čísla.",
 [P("Trojmístné číslo","i-book",["<b>S</b>tovky – <b>D</b>esítky – <b>J</b>ednotky","<b>347</b> = 3 stovky, 4 desítky, 7 jednotek","Největší trojmístné číslo je <b>999</b>, pak <b>1000</b> (tisíc)."]),
  P("Porovnávání","i-okc",["Nejdřív porovnej <b>stovky</b>, když jsou stejné, <b>desítky</b>, pak <b>jednotky</b>.","468 <b>&lt;</b> 486 (stovky stejné, 6 D &lt; 8 D)"])],q,take=16)

q=[]
def rnd10(n): return int((n+5)//10*10)
def rnd100(n): return int((n+50)//100*100)
for n in [34,67,125,455,798,603,45,996]: q.append(num(f"Zaokrouhli na desítky: {n}",rnd10(n),f"Rozhoduje číslice jednotek {n%10}: {'0–4 dolů' if n%10<5 else '5–9 nahoru'} → {rnd10(n)}."))
for n in [349,350,712,1, 851,449,650,74]: 
    if n<10: continue
    q.append(num(f"Zaokrouhli na stovky: {n}",rnd100(n),f"Rozhoduje číslice desítek {(n//10)%10}: {'0–4 dolů' if (n//10)%10<5 else '5–9 nahoru'} → {rnd100(n)}."))
q+=[mc("Kdy zaokrouhlujeme nahoru?","když je rozhodující číslice 5, 6, 7, 8 nebo 9",["vždy","jen u čísla 9"],"0–4 dolů, 5–9 nahoru.")]
lesson("zaokrouhlovani","ma",11,"Zaokrouhlování na desítky a stovky","Naučíš se zaokrouhlit číslo, když stačí přibližná hodnota.",
 [P("Pravidlo","i-book",["Číslice <b>0, 1, 2, 3, 4</b> → zaokrouhlíme <b>dolů</b>.","Číslice <b>5, 6, 7, 8, 9</b> → zaokrouhlíme <b>nahoru</b>.","Na <b>desítky</b> rozhodují <b>jednotky</b>: 67 ≐ 70.","Na <b>stovky</b> rozhodují <b>desítky</b>: 349 ≐ 300, 350 ≐ 400."])],q)

q=[]
for a,b in [(345,278),(126,357),(408,295),(237,486),(519,384),(65,178),(299,301)]: q.append(num(f"Písemně sečti: {a} + {b} =",a+b,f"{a} + {b} = {a+b}. Sčítej od jednotek a nezapomeň přenést desítku."))
for a,b in [(612,385),(500,247),(843,159),(731,426),(406,128),(900,365),(254,97)]: q.append(num(f"Písemně odečti: {a} − {b} =",a-b,f"{a} − {b} = {a-b}. Zkouška: {a-b} + {b} = {a}."))
q+=[mc("Jak ověříš výsledek odčítání 500 − 247 = 253?","253 + 247 = 500",["500 + 247","253 − 247"],"Zkouška odčítání je sčítání."),
    mc("Odkud začínáme při písemném sčítání?","od jednotek (zprava)",["od stovek (zleva)","od prostředka"],"Čísla píšeme pod sebe: jednotky pod jednotky.")]
lesson("pisemne-scitani","ma",12,"Písemné sčítání a odčítání","Čísla píšeš pod sebe a počítáš od jednotek. Výsledky napiš sám.",
 [P("Postup","i-book",["Napiš čísla <b>pod sebe</b>: jednotky pod jednotky, desítky pod desítky.","Počítej <b>od jednotek</b>.","Když je součet 10 a víc, napiš jednotky a <b>1 si přenes</b> k desítkám.","U odčítání, když nestačí, <b>půjč si desítku</b>.","<b>Zkouška</b> odčítání: výsledek + menšitel = menšenec."])],q,take=14)

q=[]
for a,b in [(17,5),(23,4),(38,6),(29,3),(45,7),(52,8),(61,9),(19,2),(34,5),(47,6),(70,8),(25,3)]:
    q.append(mc(f"{a} : {b} = ?",f"{a//b} zbytek {a%b}",[f"{a//b+1} zbytek {a%b}",f"{a//b} zbytek {a%b+1 if a%b+1<b else a%b-1 if a%b>0 else 1}"],f"{b} · {a//b} = {b*(a//b)}, do {a} chybí {a%b} → {a//b} zbytek {a%b}."))
q+=[mc("Může být zbytek větší než dělitel?","ne, zbytek je vždy menší než dělitel",["ano","jen u sudých čísel"],"Kdyby byl větší, vešel by se dělitel ještě jednou."),
    mc("Maminka rozdělila 20 bonbonů 3 dětem. Kolik dostalo každé a kolik zbylo?","6 a 2 zbyly",["7 a 1 zbyl","5 a 5 zbylo"],"20 : 3 = 6 zbytek 2."),
    mc("Do auta se vejdou 4 děti. Kolik aut potřebujeme pro 18 dětí?","5",["4","6"],"18 : 4 = 4 zbytek 2 → zbylé 2 děti potřebují ještě jedno auto.")]
lesson("deleni-zbytek","ma",2,"Dělení se zbytkem","Když se číslo nedá rozdělit beze zbytku, něco zbude.",
 [P("Jak na to","i-book",["Hledám největší násobek dělitele, který se vejde: <b>17 : 5</b> → 5 · 3 = 15.","Co chybí do 17, je <b>zbytek</b>: 17 − 15 = 2.","Píšeme: <b>17 : 5 = 3 (zb. 2)</b>.","Zbytek je vždy <b>menší než dělitel</b>."])],q)

q=[]
for a,b in [(14,3),(23,4),(31,5),(16,6),(42,2),(25,4),(13,7),(18,5),(34,3),(27,3),(12,8),(45,2)]:
    q.append(num(f"{a} · {b} =",a*b,f"{a} · {b} = {a//10*10}·{b} + {a%10}·{b} = {a//10*10*b} + {a%10*b} = {a*b}."))
for a,b in [(20,4),(30,7),(40,6)]: q.append(num(f"{a} · {b} =",a*b,f"{a//10}·{b} = {a//10*b}, přidej nulu → {a*b}."))
lesson("nasobeni-mimo","ma",3,"Násobení mimo malou násobilku","Násobíš dvojciferné číslo jednociferným: rozložíš ho na desítky a jednotky.",
 [P("Rozklad","i-book",["<b>23 · 4</b> = 20 · 4 + 3 · 4 = 80 + 12 = <b>92</b>","Násobení desítek: <b>30 · 7</b> = 3 · 7 = 21 → přidám nulu → <b>210</b>."])],q)

q=[num("Petr má 245 Kč. Dostal ještě 130 Kč. Kolik korun má teď?",375,"245 + 130 = 375 Kč."),
   num("V knihovně bylo 520 knih. 160 si lidé půjčili. Kolik knih zůstalo?",360,"520 − 160 = 360."),
   num("Jeden lístek do kina stojí 9 Kč… ne, 90 Kč. Kolik zaplatí 3 děti?",270,"3 · 90 = 270 Kč."),
   num("24 žáků se rozdělilo do 4 stejných skupin. Kolik žáků je v jedné skupině?",6,"24 : 4 = 6."),
   num("Ve sklepě je 6 beden po 8 jablkách. Kolik je to jablek?",48,"6 · 8 = 48."),
   num("Anička má 35 nálepek, Tom o 18 víc. Kolik nálepek má Tom?",53,"35 + 18 = 53. „O víc“ = přičítám."),
   num("Vlak jel 300 km. Auto ujelo o 120 km méně. Kolik km ujelo auto?",180,"300 − 120 = 180. „O méně“ = odečítám."),
   num("Kuba má 7 kuliček, Ondra 4krát víc. Kolik kuliček má Ondra?",28,"7 · 4 = 28. „Krát víc“ = násobím."),
   num("Babička má 36 vajec, maminka 3krát méně. Kolik vajec má maminka?",12,"36 : 3 = 12. „Krát méně“ = dělím."),
   num("Ve třídě je 14 holek a 13 kluků. Kolik je v ní dětí?",27,"14 + 13 = 27."),
   num("Šárka čte knihu, která má 120 stran. Přečetla 75. Kolik stran jí zbývá?",45,"120 − 75 = 45."),
   num("Za 5 rohlíků jsme zaplatili 20 Kč. Kolik stojí jeden rohlík?",4,"20 : 5 = 4 Kč."),
   mc("Co znamená „o 5 víc“?","přičtu 5",["vynásobím 5","odečtu 5"],"o víc → +, o méně → −, krát víc → ·, krát méně → :"),
   mc("Co znamená „3krát méně“?","vydělím 3",["odečtu 3","vynásobím 3"],"Krát méně → dělení.")]
q[2]["q"]="Jeden lístek do kina stojí 90 Kč. Kolik zaplatí 3 děti?"
lesson("slovni-ulohy","ma",4,"Slovní úlohy","Přečti úlohu, zjisti, co víš a na co se ptají, a vyber správný počet.",
 [P("Postup","i-book",["1. Přečti si úlohu pozorně.","2. Co <b>vím</b>? Na co se <b>ptají</b>?","3. Zápis a výpočet.","4. Odpověď celou větou."]),
  TB("Kouzelná slovíčka","i-okc",["v úloze","počítám"],[["o … víc","+"],["o … méně","−"],["… krát víc","·"],["… krát méně",":"]])],q,["„O 5 víc“ není „5krát víc“!"])

q=[mc("Kolik krajních bodů má úsečka?","2",["1","žádný"],"Úsečka AB má krajní body A a B."),
   mc("Která čára nemá začátek ani konec?","přímka",["úsečka","polopřímka"],"Přímka pokračuje do nekonečna na obě strany."),
   mc("Co má polopřímka?","jeden počáteční bod",["dva krajní body","žádný bod"],"Polopřímka začíná v bodě a pokračuje jedním směrem."),
   mc("Kolik stran má trojúhelník?","3",["4","5"],"Troj-úhelník: 3 strany, 3 vrcholy."),
   mc("Který útvar má 4 stejně dlouhé strany a pravé úhly?","čtverec",["obdélník","trojúhelník"],"Obdélník má stejné jen protější strany."),
   mc("Kolik stěn má krychle?","6",["4","8"],"Krychle: 6 stěn (čtverců), 8 vrcholů, 12 hran."),
   mc("Kolik vrcholů má krychle?","8",["6","12"],"4 nahoře a 4 dole."),
   mc("Kolik hran má krychle?","12",["8","6"],"4 nahoře, 4 dole a 4 svislé."),
   mc("Které těleso se kutálí na všechny strany?","koule",["krychle","kvádr"],"Koule nemá žádnou hranu."),
   mc("Jaký tvar má plechovka?","válec",["kužel","jehlan"],"Válec má 2 podstavy ve tvaru kruhu."),
   mc("Jaký tvar má kornout zmrzliny?","kužel",["válec","kvádr"],"Kužel má jednu podstavu a špičku."),
   mc("Jaký tvar má krabice od bot?","kvádr",["krychle","koule"],"Kvádr má stěny obdélníky."),
   mc("Čím rýsujeme kružnici?","kružítkem",["pravítkem","úhloměrem"],"Kružítko zapíchneme do středu."),
   mc("Které písmeno píšeme pro body?","velká tiskací (A, B, C)",["malá psací","číslice"],"Body označujeme velkými tiskacími písmeny."),
   mc("Jaký útvar je rovinný (plochý)?","čtverec",["krychle","koule"],"Krychle a koule jsou tělesa (prostorová).")]
lesson("geometrie","ma",5,"Geometrie: čáry, útvary a tělesa","Bod, přímka, úsečka, rovinné útvary a tělesa kolem nás.",
 [TB("Čáry","i-book",["čára","konce"],[["úsečka AB","2 krajní body"],["polopřímka","1 počáteční bod"],["přímka","bez konců"]]),
  TB("Tělesa","i-okc",["těleso","příklad"],[["krychle","kostka"],["kvádr","krabice"],["koule","míč"],["válec","plechovka"],["kužel","kornout"],["jehlan","pyramida"]])],q)

q=[]
for a in [3,5,7,12]: q.append(num(f"Obvod čtverce se stranou {a} cm je … cm",4*a,f"4 · {a} = {4*a} cm."))
for a,b in [(4,2),(6,3),(10,5),(8,1)]: q.append(num(f"Obvod obdélníku {a} cm × {b} cm je … cm",2*(a+b),f"{a}+{b}+{a}+{b} = {2*(a+b)} cm."))
for a,b,c in [(3,4,5),(6,6,6),(5,7,8)]: q.append(num(f"Obvod trojúhelníku se stranami {a} cm, {b} cm a {c} cm je … cm",a+b+c,f"{a}+{b}+{c} = {a+b+c} cm."))
q+=[mc("Co je obvod?","součet délek všech stran",["plocha uvnitř","nejdelší strana"],"Obvod = kolik měří „plot“ kolem útvaru."),
    num("Kolik metrů pletiva potřebujeme na plot kolem čtvercové zahrádky se stranou 9 m?",36,"4 · 9 = 36 m.")]
lesson("obvod","ma",6,"Obvod útvarů","Obvod spočítáš, když sečteš délky všech stran.",
 [P("Obvod","i-book",["<b>trojúhelník</b>: a + b + c","<b>čtverec</b>: 4 · a","<b>obdélník</b>: a + b + a + b = 2 · (a + b)","Délky měříme v <b>mm, cm, dm, m</b>. 1 cm = 10 mm, 1 m = 100 cm."])],q)
json.dump(LIB,open('/tmp/k3/part1.json','w'),ensure_ascii=False)
print(len(LIB),[ (l['id'],len(l['quiz'])) for l in LIB])
