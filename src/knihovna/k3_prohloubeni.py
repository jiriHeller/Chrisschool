"""Prohloubení lekcí 3. třídy (v115): ke každé lekci s méně než 20 otázkami přidá další otázky.
Otázky se přidávají podle id lekce, duplicity (stejné znění) se přeskočí. Spuštění: python3 src/knihovna/k3_prohloubeni.py"""
import json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")


def mc(q, good, bad, e):
    return {"q": q, "a": [good] + bad, "c": 0, "e": e}


def num(q, ans, e):
    return {"q": q, "w": str(ans), "num": 1, "a": [str(ans)], "c": 0, "e": e}


def dop(word_gap, good, bad, e):  # doplňovačka i/y
    return mc("Doplň: " + word_gap, good, [bad], e)


ADD = {
# ---------------- ČEŠTINA ----------------
"cj-vyjmenovana-l": [
    dop("Na horách jsme jezdili na l_žích.", "lyžích", "ližích", "Lyže je vyjmenované slovo po L → y."),
    dop("Kocour je l_ný.", "líný", "lýný", "Líný není vyjmenované slovo → í."),
    dop("Mlyn_ř mele obilí.", "mlynář", "mlinář", "Mlynář je příbuzné s mlýn → y."),
    dop("Kočka l_že mléko.", "líže", "lýže", "Lízat není vyjmenované slovo → í."),
    dop("Nepl_tvej vodou!", "Neplýtvej", "Neplítvej", "Plýtvat je vyjmenované slovo po L → ý."),
    dop("Dědeček má l_sinu.", "lysinu", "lisinu", "Lysina je příbuzné s lysý → y."),
    dop("Na l_ště sedí motýl.", "listě", "lystě", "List není vyjmenovaný → i."),
    mc("Ve které větě je CHYBA?", "Musel jsem spolikat prášek.", ["Slyšel jsem zvonek.", "Čas rychle plyne."], "Správně je spolykat – příbuzné s polykat → y."),
    mc("Které slovo je příbuzné se slovem plynout?", "plynulý", ["plíce", "plivat"], "Plynulý, plynule – stejný kořen → y."),
]
,
"cj-vyjmenovana-p": [
    dop("Včela sbírá p_l z květů.", "pyl", "pil", "Pyl (prášek z květů) je vyjmenované slovo → y."),
    dop("Pes p_l vodu z misky.", "pil", "pyl", "Pil je od slovesa pít → i. Pozor na rozdíl pyl × pil!"),
    dop("Na p_sku si hrají děti.", "písku", "pýsku", "Písek není vyjmenovaný → í."),
    dop("Král byl velmi p_šný.", "pyšný", "pišný", "Pyšný je příbuzné s pýcha → y."),
    dop("Brambory nosíme v p_tli.", "pytli", "pitli", "Pytel je vyjmenované slovo po P → y."),
    dop("Sníh se na slunci tř_pytí.", "třpytí", "třpití", "Třpytit se je vyjmenované slovo → y."),
    dop("Kůň má na noze k_pyto.", "kopyto", "kopito", "Ups – správně kopyto; vyjmenované slovo po P → y."),
    mc("Které slovo NENÍ vyjmenované po P?", "pilník", ["pytel", "netopýr"], "Pila, pilník nejsou vyjmenovaná → i."),
    mc("Ve které větě je CHYBA?", "Večer létají netopíři.", ["Slepýš není had.", "Dědeček klopýtl o kámen."], "Správně je netopýři – vyjmenované slovo → y."),
],
"cj-vyjmenovana-m": [
    dop("Před jídlem si um_ju ruce.", "umyju", "umiju", "Umýt, umyju – příbuzné s mýt (čistit) → y."),
    dop("Chci m_t psa.", "mít", "mýt", "Mít (vlastnit) není vyjmenované → í. Mýt = čistit."),
    dop("Asi se m_lím.", "mýlím", "mílím", "Mýlit se je vyjmenované slovo → ý."),
    dop("Na louce bzučí hm_z.", "hmyz", "hmiz", "Hmyz je vyjmenované slovo po M → y."),
    dop("Odpoledne si hrajeme s m_čem.", "míčem", "mýčem", "Míč není vyjmenovaný → í."),
    dop("Nezapomeň zam_knout dveře.", "zamknout", "zamyknout", "Zamknout – tady žádné i/y není! Ale zamykat píšeme s y."),
    mc("Které slovo je příbuzné se slovem myslit?", "myšlenka", ["míle", "mísa"], "Myšlenka, vymyslet, smysl – stejný kořen → y."),
    mc("Ve které větě je CHYBA?", "Myška se schovala pod mýsu.", ["Hlemýžď leze pomalu.", "My jdeme ven."], "Mísa není vyjmenovaná → í: pod mísu."),
],
"cj-vyjmenovana-s": [
    dop("Po obědě jsem s_tý.", "sytý", "sitý", "Sytý je vyjmenované slovo po S → y."),
    dop("Babička peče s_rový koláč.", "sýrový", "sírový", "Sýrový je od sýr → ý."),
    dop("Na krmítku je s_korka.", "sýkorka", "síkorka", "Sýkora je vyjmenované slovo → ý."),
    dop("Had s_čí.", "syčí", "sičí", "Syčet je vyjmenované slovo → y."),
    dop("Mouku prosejeme přes s_to.", "síto", "sýto", "Síto není vyjmenované → í."),
    dop("Venku je s_chravo.", "sychravo", "sichravo", "Sychravý je vyjmenované slovo → y."),
    dop("Silák má velkou s_lu.", "sílu", "sýlu", "Síla není vyjmenovaná → í."),
    dop("Maminka s_pe cukr do těsta.", "sype", "sipe", "Sypat je vyjmenované slovo → y."),
    dop("Na poli hvízdá s_sel.", "sysel", "sisel", "Sysel je vyjmenované slovo → y."),
    mc("Které slovo je příbuzné se slovem syn?", "synovec", ["silák", "sirup"], "Synovec, synáček – od syn → y."),
],
"cj-vyjmenovana-v": [
    dop("Na stole leží v_dlička.", "vidlička", "vydlička", "Vidlička není vyjmenovaná → i."),
    dop("Fouká silný v_tr.", "vítr", "výtr", "Vítr není vyjmenovaný → í."),
    dop("V noci houká v_r.", "výr", "vír", "Výr (sova) je vyjmenované slovo → ý. Vír je točící se voda."),
    dop("Ve vodě je nebezpečný v_r.", "vír", "výr", "Vír (točící se voda) není vyjmenovaný → í."),
    dop("Děti v_skají radostí.", "výskají", "vískají", "Výskat je vyjmenované slovo → ý."),
    dop("Dostal jsem žv_kačku.", "žvýkačku", "žvíkačku", "Žvýkačka je od žvýkat → ý."),
    dop("Mám zv_k číst před spaním.", "zvyk", "zvik", "Zvyk je od zvykat → y."),
    mc("Proč píšeme y ve slově VYLETĚT?", "vy- je předpona, ta se píše s y", ["protože je to dlouhé slovo", "po v se vždy píše y"], "Předpona vy-/vý- se píše vždy s y: vyletět, výlet, vybrat."),
    mc("Ve které větě je CHYBA?", "Vysoká víla tančila na louce u výdry.", ["Vydra plave v řece.", "Pes vyje na měsíc."], "Správně je u vydry – vydra je vyjmenované slovo, krátké y."),
],
"k3-vlastni-jmena": [
    mc("Které slovo píšeme s velkým písmenem?", "Vltava", ["řeka", "potok"], "Vltava je jméno řeky – vlastní jméno."),
    mc("Jak správně napíšeš jméno pohoří?", "Krkonoše", ["krkonoše", "KRKONOŠE"], "Názvy hor a pohoří píšeme s velkým písmenem."),
    mc("Které slovo je vlastní jméno?", "Alík", ["pes", "štěně"], "Jména zvířat píšeme s velkým písmenem."),
    mc("Jak správně napíšeš ulici?", "Pražská ulice", ["pražská ulice", "Pražská Ulice"], "Název ulice začíná velkým písmenem, slovo ulice malým."),
    mc("Ve které větě je CHYBA?", "Bydlím v praze.", ["Jedeme do Brna.", "Babička žije v Ostravě."], "Praha je jméno města → Praze s velkým P."),
    mc("Jak napíšeš název státu?", "Česká republika", ["česká republika", "Česká Republika"], "Jen první slovo s velkým písmenem: Česká republika."),
    mc("Které jméno je napsané SPRÁVNĚ?", "Karel IV.", ["karel IV.", "Karel iv."], "Jméno osoby velké, římské číslo s tečkou."),
]
,
"k3-abeceda": [
    mc("Které písmeno je v abecedě hned za H?", "ch", ["i", "g"], "V české abecedě je za h písmeno ch, pak i."),
    mc("Které slovo je v abecedě první?", "auto", ["byt", "cesta"], "a je před b a c."),
    mc("Seřaď podle abecedy: kočka, jablko, dům. Které je první?", "dům", ["jablko", "kočka"], "d – j – k: dům, jablko, kočka."),
    mc("Které slovo je v abecedě dřív: hrad nebo chata?", "hrad", ["chata"], "h je před ch."),
    mc("Které slovo je v abecedě dřív: cibule nebo čaj?", "cibule", ["čaj"], "c je před č."),
    mc("Kolik písmen má česká abeceda (i s ch)?", "42", ["26", "33"], "Česká abeceda má 42 písmen včetně háčků, čárek a ch."),
]
,
"k3-literatura": [
    mc("Jak obvykle začíná pohádka?", "Byl jednou jeden…", ["Vážená paní…", "Ahoj, tvůj…"], "Pohádky začínají Bylo nebylo… nebo Byl jednou jeden…"),
    mc("Jak pohádka obvykle končí?", "dobro zvítězí nad zlem", ["zlo vždycky vyhraje", "nijak, nemá konec"], "V pohádce dobro vítězí."),
    mc("Co je bajka?", "krátký příběh se zvířaty, který má ponaučení", ["dlouhý román o rytířích", "básnička o jaru"], "Zvířata v bajce jednají jako lidé a z příběhu plyne poučení."),
    mc("Co je pověst?", "vyprávění o skutečném místě nebo osobě s kouskem fantazie", ["návod na hru", "zpráva z novin"], "Pověst se váže k místu nebo události – např. o Praotci Čechovi."),
    mc("Jak se říká slovům, která se v básni rýmují?", "rým", ["nadpis", "odstavec"], "Rým: les – pes, máma – sama."),
    mc("Kdo napsal knihu?", "autor (spisovatel)", ["ilustrátor", "čtenář"], "Autor knihu napsal, ilustrátor nakreslil obrázky."),
    mc("Kdo kreslí obrázky do knihy?", "ilustrátor", ["autor", "knihovník"], "Ilustrátor kreslí ilustrace."),
]
,
"k3-vety": [
    mc("Kolik vět je v souvětí „Když prší, sedím doma a čtu si.“?", "3", ["1", "2"], "Prší / sedím doma / čtu si – tři slovesa, tři věty."),
    mc("Které slovo NENÍ spojka?", "pes", ["a", "ale"], "Spojky spojují věty: a, ale, protože, když…"),
    mc("Jaký druh věty je: „Podej mi prosím tužku.“", "rozkazovací", ["tázací", "přací"], "Žádáme, aby někdo něco udělal → rozkazovací."),
    mc("Jak poznáš, kolik vět je v souvětí?", "spočítám slovesa (co kdo dělá)", ["spočítám čárky", "spočítám slova"], "Každá věta má své sloveso."),
]
,
# ---------------- MATEMATIKA ----------------
"k3-obvod": [
    num("Obvod čtverce se stranou 4 cm je … cm", 16, "4 · 4 = 16 cm."),
    num("Obvod čtverce se stranou 10 cm je … cm", 40, "4 · 10 = 40 cm."),
    num("Obvod obdélníku 5 cm × 2 cm je … cm", 14, "5 + 2 + 5 + 2 = 14 cm."),
    num("Obvod obdélníku 7 cm × 4 cm je … cm", 22, "2 · (7 + 4) = 22 cm."),
    num("Obvod trojúhelníku se stranami 4 cm, 5 cm a 6 cm je … cm", 15, "4 + 5 + 6 = 15 cm."),
    num("Čtverec má obvod 20 cm. Jak dlouhá je jeho strana (v cm)?", 5, "20 : 4 = 5 cm."),
    num("Kolik metrů obrubníku je kolem obdélníkového záhonu 6 m × 2 m?", 16, "6 + 2 + 6 + 2 = 16 m."),
],
"k3-slovni-ulohy": [
    num("Ve školní jídelně uvařili 300 obědů. 245 dětí se najedlo. Kolik obědů zbylo?", 55, "300 − 245 = 55."),
    num("Pavel má 6 krabiček, v každé 9 pastelek. Kolik má pastelek?", 54, "6 · 9 = 54."),
    num("Na hřišti bylo 42 dětí. Rozdělily se do 7 stejných družstev. Kolik dětí je v družstvu?", 6, "42 : 7 = 6."),
    num("Míša ušetřila 150 Kč, Jana o 70 Kč víc. Kolik ušetřila Jana?", 220, "150 + 70 = 220."),
    num("Lano měřilo 90 m. Uřízli z něj 35 m. Kolik metrů zbylo?", 55, "90 − 35 = 55."),
    num("Tom koupil 3 sešity po 12 Kč a pero za 25 Kč. Kolik zaplatil?", 61, "3 · 12 = 36, 36 + 25 = 61 Kč (dvoukroková úloha)."),
    num("Jana měla 50 Kč. Koupila 4 rohlíky po 5 Kč. Kolik korun jí zbylo?", 30, "4 · 5 = 20, 50 − 20 = 30 Kč."),
],
"k3-deleni-zbytek": [
    mc("31 : 4 = ?", "7 zbytek 3", ["8 zbytek 1", "7 zbytek 4"], "4 · 7 = 28, 31 − 28 = 3."),
    mc("44 : 6 = ?", "7 zbytek 2", ["6 zbytek 8", "7 zbytek 4"], "6 · 7 = 42, 44 − 42 = 2."),
    mc("58 : 7 = ?", "8 zbytek 2", ["7 zbytek 9", "8 zbytek 3"], "7 · 8 = 56, 58 − 56 = 2."),
    mc("75 : 8 = ?", "9 zbytek 3", ["9 zbytek 5", "8 zbytek 11"], "8 · 9 = 72, 75 − 72 = 3."),
    mc("Na lavici se vejdou 3 děti. Kolik lavic potřebuje 22 dětí?", "8", ["7", "6"], "22 : 3 = 7 zbytek 1 → pro posledního žáka potřebujeme ještě jednu lavici: 8."),
]
,
"k3-nasobeni-mimo": [
    num("12 · 3 =", 36, "10 · 3 = 30, 2 · 3 = 6, dohromady 36."),
    num("15 · 4 =", 60, "10 · 4 = 40, 5 · 4 = 20, dohromady 60."),
    num("23 · 2 =", 46, "20 · 2 = 40, 3 · 2 = 6 → 46."),
    num("7 · 100 =", 700, "Násobím stem: připíšu dvě nuly."),
    num("40 · 10 =", 400, "Násobím deseti: připíšu jednu nulu."),
    num("800 : 100 =", 8, "Dělím stem: škrtnu dvě nuly."),
]
,
"k3-geometrie": [
    mc("Kolik vrcholů má trojúhelník?", "3", ["4", "6"], "Trojúhelník má 3 vrcholy a 3 strany."),
    mc("Jak se jmenuje čára, která nemá začátek ani konec?", "přímka", ["úsečka", "polopřímka"], "Přímka je nekonečná. Úsečka má dva krajní body."),
    mc("Čím narýsujeme kružnici?", "kružítkem", ["pravítkem", "úhloměrem"], "Kružnici rýsujeme kružítkem."),
    mc("Které těleso má tvar míče?", "koule", ["krychle", "válec"], "Míč je koule."),
    mc("Které těleso má tvar kostky na hraní?", "krychle", ["koule", "kužel"], "Hrací kostka je krychle – má 6 stěn."),
    mc("Kolik stěn má krychle?", "6", ["4", "8"], "Krychle má 6 čtvercových stěn."),
]
,
"k3-zaokrouhlovani": [
    mc("Zaokrouhli 47 na desítky.", "50", ["40", "45"], "7 je víc než 5 → nahoru na 50."),
    mc("Zaokrouhli 83 na desítky.", "80", ["90", "85"], "3 je méně než 5 → dolů na 80."),
    mc("Zaokrouhli 65 na desítky.", "70", ["60", "65"], "Pětka se zaokrouhluje nahoru → 70."),
    mc("Zaokrouhli 349 na stovky.", "300", ["400", "350"], "Rozhoduje číslice desítek: 4 → dolů na 300."),
]
,
"k3-pisemne-scitani": [
    num("345 + 232 =", 577, "Jednotky 5 + 2 = 7, desítky 4 + 3 = 7, stovky 3 + 2 = 5."),
    num("468 + 127 =", 595, "8 + 7 = 15, píšu 5, 1 si pamatuju; 6 + 2 + 1 = 9; 4 + 1 = 5."),
    num("756 − 324 =", 432, "6 − 4 = 2, 5 − 2 = 3, 7 − 3 = 4."),
    num("503 − 145 =", 358, "Odčítání s přechodem přes desítku i stovku: 503 − 145 = 358."),
]
,
# ---------------- PRVOUKA ----------------
"pu-nase-vlast": [
    mc("Jak se jmenuje hlavní město České republiky?", "Praha", ["Brno", "Ostrava"], "Praha je hlavní město ČR."),
    mc("Jaké barvy má česká vlajka?", "bílou, červenou a modrou", ["zelenou, bílou a červenou", "žlutou a modrou"], "Bílý a červený pruh a modrý klín."),
    mc("Jak se jmenuje česká hymna?", "Kde domov můj", ["Ach synku, synku", "Holka modrooká"], "Hymna ČR je píseň Kde domov můj."),
    mc("Kdo je v čele státu?", "prezident", ["starosta", "král"], "Hlavou státu je prezident."),
    mc("Která řeka protéká Prahou?", "Vltava", ["Morava", "Odra"], "Prahou teče Vltava."),
    mc("Jak se jmenuje nejvyšší hora ČR?", "Sněžka", ["Říp", "Lysá hora"], "Sněžka (1603 m) v Krkonoších."),
    mc("Se kterým státem ČR NEsousedí?", "s Francií", ["se Slovenskem", "s Rakouskem"], "Sousedé ČR: Německo, Polsko, Slovensko, Rakousko."),
]
,
"pu-cas-kalendar": [
    mc("Kolik dní má týden?", "7", ["5", "10"], "Pondělí až neděle – 7 dní."),
    mc("Kolik měsíců má rok?", "12", ["10", "52"], "Leden až prosinec."),
    mc("Který měsíc je hned po březnu?", "duben", ["únor", "květen"], "Březen → duben → květen."),
    mc("Kolik minut má hodina?", "60", ["100", "30"], "1 hodina = 60 minut."),
    mc("Kolik hodin má den?", "24", ["12", "60"], "Den a noc mají dohromady 24 hodin."),
    mc("Ve kterém ročním období jsou Vánoce?", "v zimě", ["na jaře", "v létě"], "Vánoce jsou v prosinci, v zimě."),
    mc("Který den je po čtvrtku?", "pátek", ["středa", "sobota"], "Čtvrtek → pátek → sobota."),
]
,
"k3-doprava": [
    mc("Kde přecházíme silnici?", "na přechodu pro chodce", ["za zatáčkou", "mezi zaparkovanými auty"], "Nejbezpečněji na přechodu nebo na zelenou."),
    mc("Co si vezmeš na kolo?", "přilbu", ["čepici", "sluneční brýle místo přilby"], "Přilba chrání hlavu – je povinná do 18 let."),
    mc("Proč nosíme reflexní prvky?", "aby nás řidiči viděli ve tmě", ["pro ozdobu", "aby nám bylo teplo"], "Reflexní pásky svítí, když na ně dopadne světlo aut."),
    mc("Na kterou stranu se díváme nejdřív, než vstoupíme do silnice?", "vlevo", ["vpravo", "dozadu"], "Vlevo – vpravo – vlevo: auta nejbližšího pruhu jedou zleva."),
    mc("Co znamená červená na semaforu pro chodce?", "stůj", ["jdi", "běž rychle"], "Červená – stůj, zelená – jdi."),
    mc("Kde smí jít chodec, když není chodník?", "po levé krajnici proti autům", ["prostředkem silnice", "po pravé krajnici zády k autům"], "Chodec jde vlevo, aby viděl auta jedoucí proti němu."),
    mc("Jak se chováš v autobuse?", "držím se a nerušíme řidiče", ["běhám uličkou", "stojím u dveří a opírám se o ně"], "Za jízdy se držíme a sedíme nebo stojíme bezpečně."),
]
,
"k3-minulost": [
    mc("Co je kronika?", "kniha, do které se zapisují důležité události", ["druh jídla", "hudební nástroj"], "Kronikář zapisuje, co se v obci stalo."),
    mc("Kde uvidíme staré věci a nástroje?", "v muzeu", ["v supermarketu", "na poště"], "Muzeum uchovává věci z minulosti."),
    mc("Na kterou horu podle pověsti vystoupil Praotec Čech?", "na Říp", ["na Sněžku", "na Petřín"], "Z hory Říp uviděl zemi oplývající mlékem a strdím."),
    mc("Kdo podle pověsti založil Prahu?", "kněžna Libuše", ["Karel IV.", "Bivoj"], "Libuše věštila slávu Prahy."),
    mc("Co bylo dřív – tablet, nebo psací pero s inkoustem?", "pero s inkoustem", ["tablet"], "Tablety jsou novinka posledních let."),
    mc("Kolik let je jedno století?", "100", ["10", "1000"], "Století = 100 let, desetiletí = 10 let."),
    mc("Kdo nám může nejlépe vyprávět, jak se žilo dřív?", "prarodiče", ["mladší sourozenec", "spolužák"], "Babička a dědeček pamatují dobu, kdy byli malí."),
]
,
"k3-orientace": [
    mc("Kde je na mapě západ?", "vlevo", ["vpravo", "nahoře"], "Sever nahoře, jih dole, východ vpravo, západ vlevo."),
    mc("Co je opakem severu?", "jih", ["východ", "západ"], "Sever × jih, východ × západ."),
    mc("Jakou barvou je na mapě nížina?", "zelenou", ["hnědou", "modrou"], "Zelená nížiny, hnědá hory, modrá voda."),
    mc("Jak se jmenuje přístroj, jehož střelka ukazuje k severu?", "kompas (buzola)", ["teploměr", "barometr"], "Střelka kompasu ukazuje na sever."),
    mc("Mezi jihem a západem je…", "jihozápad", ["severovýchod", "jihovýchod"], "Vedlejší světové strany: SV, JV, JZ, SZ."),
]
,
"k3-lidske-telo": [
    mc("Který orgán pumpuje krev?", "srdce", ["plíce", "žaludek"], "Srdce je sval, který pumpuje krev do těla."),
    mc("Čím dýcháme?", "plícemi", ["srdcem", "játry"], "Vzduch jde nosem do plic."),
    mc("Který orgán řídí celé tělo?", "mozek", ["žaludek", "ledviny"], "Mozek je v lebce a řídí tělo."),
    mc("Kolik máme smyslů?", "5", ["3", "10"], "Zrak, sluch, čich, chuť, hmat."),
    mc("Kterým smyslem vnímáme vůni?", "čichem", ["sluchem", "hmatem"], "Vůně a pachy cítíme nosem – čichem."),
]
,
"k3-zdravi": [
    mc("Jaké je číslo záchranné služby?", "155", ["150", "158"], "155 – záchranka, 150 hasiči, 158 policie, 112 jednotné číslo."),
    mc("Co uděláš s malou odřeninou?", "umyju ji vodou a přelepím náplastí", ["nechám ji špinavou", "zakryju ji hlínou"], "Ránu nejdřív vyčistíme, pak ji chráníme."),
    mc("Kolik hodin spánku potřebuje dítě ve 3. třídě?", "asi 9–11 hodin", ["3 hodiny", "5 hodin"], "Děti ve škole potřebují kolem 10 hodin spánku."),
    mc("Co je zdravá svačina?", "jablko a chléb se sýrem", ["chipsy a limonáda", "bonbony"], "Ovoce, zelenina a celozrnné pečivo dodají sílu."),
    mc("Jak si správně myjeme ruce?", "mýdlem a vodou alespoň 20 vteřin", ["jen vodou rychle", "vůbec, stačí utřít do kalhot"], "Mýdlo smyje bakterie – mydlíme dlaně, hřbety i mezi prsty."),
]
,
# ---------------- ANGLIČTINA ----------------
"k3-aj-hello": [
    mc("Co znamená „Good night!“", "Dobrou noc!", ["Dobré ráno!", "Dobrý den!"], "Good night = dobrou noc."),
    mc("Co znamená „Please.“", "prosím", ["děkuji", "promiň"], "Please = prosím."),
    mc("Co znamená „Sorry.“", "promiň", ["prosím", "ahoj"], "Sorry = promiň."),
    mc("Jak odpovíš na „How are you?“", "I'm fine, thank you.", ["My name is Tom.", "Goodbye."], "Mám se dobře, děkuji."),
    mc("Co znamená „Open your book.“", "Otevři si knihu.", ["Zavři knihu.", "Čti knihu."], "Open = otevři."),
    mc("Co znamená „Be quiet, please.“", "Buď prosím potichu.", ["Mluv nahlas.", "Pojď sem."], "Quiet = tiše."),
    mc("Co znamená „Yes“?", "ano", ["ne", "možná"], "Yes = ano, no = ne."),
]
,
"k3-aj-toys": [
    mc("Co je „a ball“?", "míč", ["panenka", "kolo"], "Ball = míč."),
    mc("Co je „a teddy bear“?", "plyšový medvídek", ["robot", "vlak"], "Teddy bear = medvídek."),
    mc("Co znamená „on“ ve větě „The ball is on the table.“", "na", ["pod", "v"], "On = na, under = pod, in = v."),
    mc("Co znamená „under“?", "pod", ["na", "vedle"], "Under the bed = pod postelí."),
    mc("Co znamená „Where is my car?“", "Kde je moje auto?", ["Co je moje auto?", "Mám auto."], "Where = kde."),
    mc("Co je „a bike“?", "kolo", ["auto", "letadlo"], "Bike = kolo."),
    mc("Jak řekneš „Mám panenku.“?", "I have got a doll.", ["I am a doll.", "I like a ball."], "I have got = mám."),
]
,
"k3-aj-family": [
    mc("Co znamená „grandma“?", "babička", ["dědeček", "maminka"], "Grandma = babička, grandpa = dědeček."),
    mc("Co znamená „brother“?", "bratr", ["sestra", "táta"], "Brother = bratr, sister = sestra."),
    mc("Jak řekneš „To je můj táta.“?", "This is my dad.", ["This is my mum.", "I am dad."], "Dad = táta."),
    mc("Co znamená „How many sisters have you got?“", "Kolik máš sester?", ["Kde je tvoje sestra?", "Máš ráda sestru?"], "How many = kolik."),
    mc("Jak odpovíš, když nemáš bratra?", "I haven't got a brother.", ["I have got a brother.", "I am a brother."], "I haven't got = nemám."),
    mc("Co znamená „family“?", "rodina", ["kamarád", "škola"], "Family = rodina."),
]
,
"k3-aj-colours": [
    mc("Jakou barvu má tráva?", "green", ["red", "blue"], "Tráva je zelená = green."),
    mc("Jakou barvu má sníh?", "white", ["black", "brown"], "Sníh je bílý = white."),
    mc("Co znamená „What colour is it?“", "Jakou to má barvu?", ["Kolik to stojí?", "Kde to je?"], "What colour = jakou barvu."),
    mc("Jakou barvu má nebe za hezkého dne?", "blue", ["green", "pink"], "Modré nebe = blue sky."),
    mc("Co je „orange“ (jako barva)?", "oranžová", ["fialová", "růžová"], "Orange = oranžová i pomeranč."),
]
,
"k3-aj-animals": [
    mc("Co je „a cat“?", "kočka", ["pes", "myš"], "Cat = kočka."),
    mc("Co je „a horse“?", "kůň", ["kráva", "prase"], "Horse = kůň."),
    mc("Jak se řekne anglicky „kachna“?", "duck", ["dog", "fish"], "Duck = kachna."),
    mc("Co znamená „I have got a rabbit.“", "Mám králíka.", ["Jsem králík.", "Nemám králíka."], "Rabbit = králík."),
]
,
"k3-aj-school": [
    mc("Co je „a pencil“?", "tužka", ["pero", "pravítko"], "Pencil = tužka, pen = pero."),
    mc("Co je „a rubber“?", "guma", ["taška", "sešit"], "Rubber = guma (na gumování)."),
    mc("Co je „a ruler“?", "pravítko", ["židle", "nůžky"], "Ruler = pravítko."),
    mc("Co znamená „Close your book.“", "Zavři knihu.", ["Otevři knihu.", "Vezmi knihu."], "Close = zavři."),
]
,
"k3-aj-body": [
    mc("Co je „head“?", "hlava", ["ruka", "noha"], "Head = hlava."),
    mc("Co jsou „eyes“?", "oči", ["uši", "zuby"], "Eyes = oči, ears = uši."),
    mc("Co znamená „Touch your head.“", "Dotkni se hlavy.", ["Zavři oči.", "Zvedni ruku."], "Touch = dotkni se."),
    mc("Jak se anglicky řekne „nos“?", "nose", ["mouth", "hair"], "Nose = nos."),
]
,
"k3-aj-food": [
    mc("Co je „bread“?", "chléb", ["mléko", "sýr"], "Bread = chléb."),
    mc("Co je „milk“?", "mléko", ["voda", "džus"], "Milk = mléko."),
    mc("Jak řekneš „Nemám rád sýr.“?", "I don't like cheese.", ["I like cheese.", "I have got cheese."], "I don't like = nemám rád."),
    mc("Co je „an apple“?", "jablko", ["banán", "hruška"], "Apple = jablko."),
]
,
"k3-aj-numbers": [
    mc("Kolik je „seven“?", "7", ["6", "9"], "Seven = 7."),
    mc("Jak se řekne anglicky 10?", "ten", ["two", "one"], "Ten = 10."),
    mc("Kolik je „three + four“?", "seven", ["six", "eight"], "3 + 4 = 7 = seven."),
]
,
}

ADD["pu-nase-vlast"] += [
    mc("Co je na státním znaku ČR?", "český lev, moravská a slezská orlice", ["jen orel", "medvěd a vlk"], "Velký státní znak má lva a dvě orlice."),
    mc("Ze kterých tří zemí se skládá ČR?", "Čechy, Morava, Slezsko", ["Čechy, Slovensko, Polsko", "Praha, Brno, Ostrava"], "Historické země: Čechy, Morava a Slezsko."),
    mc("Které město je druhé největší v ČR?", "Brno", ["Plzeň", "Kladno"], "Největší je Praha, druhé Brno."),
    mc("Jak se jmenuje sídlo prezidenta v Praze?", "Pražský hrad", ["Karlštejn", "Vyšehrad"], "Prezident sídlí na Pražském hradě."),
    mc("Jakou měnou platíme v ČR?", "korunou českou", ["eurem", "dolarem"], "Platidlem je koruna česká (Kč)."),
]
ADD["pu-cas-kalendar"] += [
    mc("Kolik dní má přestupný únor?", "29", ["28", "30"], "Obyčejný únor má 28 dní, přestupný 29."),
    mc("Kolik je půl hodiny?", "30 minut", ["15 minut", "50 minut"], "Půl hodiny = 30 minut, čtvrt hodiny = 15 minut."),
    mc("Které roční období začíná v prosinci?", "zima", ["jaro", "podzim"], "Zima začíná kolem 21. prosince."),
    mc("Který měsíc má jen 28 nebo 29 dní?", "únor", ["březen", "leden"], "Únor je nejkratší měsíc."),
    mc("Kolik týdnů má přibližně rok?", "52", ["12", "100"], "Rok má asi 52 týdnů."),
]
# opravy textů v otázkách výše (bez sebekomentářů)
ADD["cj-vyjmenovana-p"][6] = dop("Kůň má na noze k_pyto.", "kopyto", "kopito", "Kopyto je vyjmenované slovo po P → y.")
ADD["cj-vyjmenovana-p"][6]["q"] = "Doplň: Kůň má na noze kop_to."
ADD["cj-vyjmenovana-m"][5] = dop("Nezapomeň zam_kat dveře.", "zamykat", "zamikat", "Zamykat je vyjmenované slovo po M → y.")


def save():
    p = os.path.join(ROOT, "index.html")
    h = open(p, encoding="utf-8").read()
    m = re.search(r"const LESSONS=/\*@LESSONS\*/(\[.*?\])/\*@END\*/", h, re.S)
    L = json.loads(m.group(1)); byid = {l["id"]: l for l in L}; added = 0
    for lid, qs in ADD.items():
        l = byid[lid]; have = {q["q"] + "|" + q["a"][q["c"]] for q in l.get("quiz", [])}
        for q in qs:
            assert len(set(q["a"])) == len(q["a"]), q
            k = q["q"] + "|" + q["a"][q["c"]]
            if k in have: continue
            l.setdefault("quiz", []).append(q); have.add(k); added += 1
        if l.get("take") and l["take"] < 15: l["take"] = 15
    js = json.dumps(L, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    h = h[:m.start(1)] + js + h[m.end(1):]
    open(p, "w", encoding="utf-8").write(h)
    print("přidáno otázek:", added)
    for lid in ADD: print(" ", lid, len(byid[lid]["quiz"]))


if __name__ == "__main__":
    save()
