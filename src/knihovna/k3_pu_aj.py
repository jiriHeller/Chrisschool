import json
exec(open('/tmp/k3/a.py').read().split("# ================= ČESKÝ JAZYK")[0])  # helpers
LIB=json.load(open('/tmp/k3/part1.json'))
def lesson(id,subj,mo,title,intro,sections,quiz,watch=None,take=15):
    assert len(quiz)>=10,(id,len(quiz))
    for x in quiz: assert x["a"][0] and len(set(x["a"]))==len(x["a"]),(id,x)
    LIB.append({"id":"k3-"+id,"subject":subj,"grade":3,"lib":1,"mo":mo,"title":title,"source":"Knihovna 3. třídy · "+MN[mo],"added":"2026-12-01","intro":intro,"sections":sections,"watch":watch or [],"quiz":quiz,"take":take})
# ================= PRVOUKA =================
q=[mc("Kde ráno vychází slunce?","na východě",["na západě","na severu"],"Slunce vychází na východě a zapadá na západě."),
   mc("Kde slunce zapadá?","na západě",["na východě","na jihu"],"Večer je slunce na západě."),
   mc("Kde je slunce v poledne?","na jihu",["na severu","na východě"],"V poledne svítí slunce z jihu."),
   mc("Která světová strana je na mapě nahoře?","sever",["jih","východ"],"Na mapě je sever nahoře, jih dole, východ vpravo, západ vlevo."),
   mc("Která světová strana je na mapě vpravo?","východ",["západ","jih"],"Vpravo je východ."),
   mc("Čím určíme sever, když nevidíme slunce?","kompasem (buzolou)",["teploměrem","hodinkami bez ručiček"],"Střelka kompasu ukazuje k severu."),
   mc("Co je plán obce?","zmenšený obrázek obce shora",["fotka jednoho domu","seznam obyvatel"],"Na plánu najdeme ulice, školu, nádraží…"),
   mc("Co nám říká měřítko mapy?","kolikrát je skutečnost zmenšená",["jak je mapa stará","kdo ji nakreslil"],"Díky měřítku spočítáme skutečné vzdálenosti."),
   mc("Jakou barvou jsou na mapě vyznačené řeky a rybníky?","modrou",["zelenou","hnědou"],"Voda je modrá, nížiny zelené, hory hnědé."),
   mc("Jakou barvou jsou na mapě hory?","hnědou",["modrou","zelenou"],"Čím tmavší hnědá, tím vyšší hory."),
   mc("Jak se jmenuje vysvětlivka značek na mapě?","legenda",["měřítko","nadpis"],"Legenda vysvětluje, co která značka znamená."),
   mc("Mezi severem a východem je…","severovýchod",["jihozápad","severozápad"],"Vedlejší světové strany: SV, JV, JZ, SZ."),
   mc("Kterým směrem ukazuje tvůj stín v poledne?","na sever",["na jih","na východ"],"Slunce je na jihu, stín padá opačně – k severu."),
   mc("Co patří k obci?","obecní úřad a starosta",["prezident","král"],"V čele obce stojí starosta, ve městě primátor nebo starosta."),
   mc("Jak se jmenuje vodní značka na mapě pro rybník?","modrá plocha",["zelený trojúhelník","černá tečka"],"Vodní plochy jsou modré.")]
lesson("orientace","pu",9,"Orientace v krajině, mapa a plán","Světové strany, kompas, mapa a plán obce.",
 [P("Světové strany","i-book",["<b>S</b>ever, <b>J</b>ih, <b>V</b>ýchod, <b>Z</b>ápad","Slunce vychází na <b>východě</b>, v poledne je na <b>jihu</b>, zapadá na <b>západě</b>.","Vedlejší: severovýchod, jihovýchod, jihozápad, severozápad."]),
  P("Mapa","i-okc",["Sever je na mapě <b>nahoře</b>.","<b>Legenda</b> vysvětluje značky, <b>měřítko</b> říká, jak je mapa zmenšená.","Barvy: <b>modrá</b> voda, <b>zelená</b> nížiny, <b>hnědá</b> hory."])],q)

q=[mc("Kolik kostí má dospělý člověk přibližně?","206",["50","1000"],"Dospělý má asi 206 kostí."),
   mc("Které kosti chrání mozek?","lebka",["žebra","pánev"],"Lebka je jako přilba."),
   mc("Co chrání srdce a plíce?","hrudník (žebra)",["lebka","kolena"],"Žebra tvoří hrudní koš."),
   mc("Čím dýcháme?","plícemi",["žaludkem","ledvinami"],"V plicích se do krve dostává kyslík."),
   mc("Co pumpuje krev do celého těla?","srdce",["plíce","mozek"],"Srdce je sval, který stále pracuje."),
   mc("Co řídí celé tělo?","mozek",["srdce","žaludek"],"Mozek řídí pohyb, myšlení i city."),
   mc("Kde se tráví potrava?","v žaludku a střevech",["v plicích","v srdci"],"Trávení začíná už v ústech."),
   mc("Kolik má člověk smyslů?","5",["3","10"],"Zrak, sluch, čich, chuť, hmat."),
   mc("Kterým smyslem poznáme vůni?","čichem (nosem)",["sluchem","hmatem"],"Nos = čich."),
   mc("Čím slyšíme?","ušima",["očima","jazykem"],"Uši = sluch."),
   mc("Čím cítíme chuť?","jazykem",["ušima","kůží"],"Jazyk = chuť: sladká, slaná, kyselá, hořká."),
   mc("Co nám umožňuje hýbat se?","svaly a kostra",["jen vlasy","nehty"],"Svaly hýbou kostmi."),
   mc("Které období života je nejdřív?","dětství",["dospělost","stáří"],"Narození – dětství – dospívání – dospělost – stáří."),
   mc("Co pokrývá celé naše tělo?","kůže",["kosti","svaly"],"Kůže nás chrání a cítíme jí hmat."),
   mc("Kde je loket?","na ruce",["na noze","na hlavě"],"Loket je kloub uprostřed ruky; koleno je na noze.")]
lesson("lidske-telo","pu",4,"Lidské tělo","Kostra, svaly, orgány a smysly – jak naše tělo funguje.",
 [TB("Orgány","i-book",["orgán","co dělá"],[["mozek","řídí tělo"],["srdce","pumpuje krev"],["plíce","dýchání"],["žaludek, střeva","trávení"],["kůže","chrání tělo, hmat"]]),
  TB("Smysly","i-okc",["smysl","orgán"],[["zrak","oči"],["sluch","uši"],["čich","nos"],["chuť","jazyk"],["hmat","kůže"]])],q)

q=[mc("Jaké je číslo tísňové linky pro celou Evropu?","112",["155","100"],"112 funguje v celé EU."),
   mc("Jaké číslo má záchranná služba (sanitka)?","155",["150","158"],"155 = záchranka."),
   mc("Jaké číslo mají hasiči?","150",["155","158"],"150 = hasiči."),
   mc("Jaké číslo má policie?","158",["150","155"],"158 = policie."),
   mc("Co řekneš, když voláš záchranku?","kdo volá, co se stalo a kde",["jen „pomoc“ a zavěsíš","vtip"],"Mluv klidně a nezavěsíš, dokud ti to neřeknou."),
   mc("Co uděláš při malém odřenině?","umyju ji čistou vodou a přelepím náplastí",["nechám ji špinavou","dám na ni hlínu"],"Ránu je potřeba vyčistit."),
   mc("Co dělat, když teče krev z nosu?","předklonit hlavu a stisknout nosní křídla",["zaklonit hlavu","skákat"],"Hlava dopředu, studený obklad na zátylek."),
   mc("Co uděláš při popálení?","chladím popáleninu studenou vodou",["dám na ni máslo","propíchnu puchýř"],"Chladit asi 15 minut."),
   mc("Kolikrát denně si čistíme zuby?","aspoň dvakrát (ráno a večer)",["jednou týdně","nikdy"],"Čištění zubů 2× denně."),
   mc("Co patří do zdravé svačiny?","ovoce, zelenina a celozrnné pečivo",["bonbony a limonáda","jen čokoláda"],"Sladkosti jen občas."),
   mc("Co je nejlepší na pití?","voda nebo neslazený čaj",["slazená limonáda","energetický nápoj"],"Děti potřebují hodně vody."),
   mc("Proč si myjeme ruce před jídlem?","aby se do těla nedostaly bakterie",["aby byly voňavé","nemyjeme"],"Mýdlo a teplá voda."),
   mc("Kolik hodin by měl spát školák?","asi 10 hodin",["4 hodiny","20 hodin"],"Spánek je důležitý pro růst a učení."),
   mc("Co uděláš, když najdeš lék nebo injekční stříkačku?","nesahám a řeknu dospělému",["ochutnám","vezmu domů"],"Na neznámé věci nesaháme."),
   mc("Co je v pyramidě zdravé výživy dole (nejvíc)?","obiloviny, pečivo, voda",["sladkosti","tuky"],"Sladkostí a tuků jíme nejméně.")]
lesson("zdravi","pu",5,"Zdraví a první pomoc","Jak žít zdravě a co dělat, když se něco stane.",
 [TB("Důležitá čísla","i-alert",["číslo","kdo přijede"],[["112","tísňová linka (celá Evropa)"],["150","hasiči"],["155","záchranná služba"],["158","policie"]]),
  P("Zdravý život","i-okc",["Pestrá strava: <b>ovoce, zelenina</b>, pečivo, mléčné výrobky.","Pij hlavně <b>vodu</b>.","Pohyb každý den a dost <b>spánku</b>.","Zuby čistíme <b>ráno a večer</b>, ruce myjeme před jídlem."]),
  P("První pomoc","i-info",["Odřenina: umýt, náplast.","Krev z nosu: hlavu <b>předklonit</b>.","Popálenina: <b>chladit vodou</b>."])],q)

q=[mc("Kudy chodí chodec?","po chodníku",["po silnici uprostřed","po kolejích"],"Chodník je pro chodce."),
   mc("Kudy jde chodec, když chodník není?","po levé straně silnice, proti jedoucím autům",["po pravé straně","uprostřed silnice"],"Vlevo – vidíš auta, která jedou proti tobě."),
   mc("Kde přecházíme silnici?","na přechodu pro chodce",["kdekoli","mezi zaparkovanými auty"],"Přechod = zebra."),
   mc("Co uděláš před přechodem silnice?","zastavím, rozhlédnu se vlevo, vpravo a znovu vlevo",["rozběhnu se","zavřu oči"],"Vlevo – vpravo – vlevo."),
   mc("Na jakou barvu semaforu smí chodec přecházet?","zelenou",["červenou","oranžovou"],"Červená = stůj."),
   mc("Co musí mít cyklista do 18 let na hlavě?","přilbu",["čepici","sluchátka"],"Přilba je pro děti povinná."),
   mc("Proč nosíme ve tmě reflexní prvky?","aby nás řidiči viděli",["aby nám byla zima","kvůli módě"],"Odrazky vidí řidič už z dálky."),
   mc("Kde má sedět dítě v autě?","v autosedačce a připoutané",["na klíně u řidiče","volně vzadu"],"Pás a autosedačka zachraňují život."),
   mc("Jaký tvar mají výstražné značky?","trojúhelník s červeným okrajem",["modrý kruh","zelený čtverec"],"Výstražné značky upozorňují na nebezpečí."),
   mc("Co znamená značka STOP?","zastav a dej přednost",["jeď rychle","parkoviště"],"Osmiúhelník STOP."),
   mc("Kde si můžeme hrát s míčem?","na hřišti, ne u silnice",["na silnici","na přechodu"],"Míč může vběhnout do silnice."),
   mc("Jak vystupujeme z autobusu?","počkáme, až odjede, a pak přejdeme",["hned vběhneme před autobus","vyskočíme za jízdy"],"Za stojícím autobusem nás řidiči nevidí."),
   mc("Co znamená blikající oranžové světlo na semaforu?","dávej pozor",["můžeš běžet","stůj navždy"],"Oranžová = pozor.")]
lesson("doprava","pu",6,"Bezpečně v dopravě","Jak bezpečně chodit, jezdit na kole a cestovat.",
 [P("Chodec","i-book",["Chodím po <b>chodníku</b>, kde není, po <b>levé</b> straně silnice.","Přecházím na <b>přechodu</b>: zastavím, rozhlédnu se <b>vlevo – vpravo – vlevo</b>.","Ve tmě nosím <b>reflexní prvky</b>."]),
  P("Cyklista","i-okc",["Do 18 let musím mít <b>přilbu</b>.","Kolo má mít brzdy, zvonek, světla a odrazky."])],q)

q=[mc("Jak se podle pověsti jmenoval vůdce, který přivedl Čechy do naší země?","Praotec Čech",["Krakonoš","Karel IV."],"Praotec Čech vystoupil na horu Říp."),
   mc("Který panovník založil v Praze univerzitu a postavil Karlův most?","Karel IV.",["Praotec Čech","Bivoj"],"Karel IV. žil ve 14. století."),
   mc("Jak se svítilo v domech před elektřinou?","svíčkami a petrolejovými lampami",["žárovkami","telefonem"],"Elektřina byla v domech až zhruba před 100 lety."),
   mc("Čím se dříve psalo ve škole?","perem a inkoustem, na břidlicovou tabulku",["na tabletu","fixou na počítači"],"Žáci měli kalamáře s inkoustem."),
   mc("Jak se lidé dříve dopravovali na delší cesty?","pěšky, na koni nebo v kočáře",["letadlem","elektrokoloběžkou"],"Vlaky přišly až v 19. století."),
   mc("Co je kronika?","kniha, kam se zapisují důležité události",["kuchařka","pohádka"],"Kroniky mají obce i školy."),
   mc("Kde se dozvíme o minulosti naší obce?","v muzeu, kronice, od prarodičů",["v obchodě","v cukrárně"],"Staré fotky a vyprávění pamětníků."),
   mc("Co znamená „před naším letopočtem“?","před narozením Krista – velmi dávno",["minulý týden","letos"],"Roky počítáme od narození Krista."),
   mc("Jak se jmenují věci z minulosti, které zkoumají vědci?","památky a archeologické nálezy",["hračky","reklamy"],"Archeologové hledají v zemi stopy dávných lidí."),
   mc("Které období je nejdelší?","století",["rok","desetiletí"],"Století = 100 let, desetiletí = 10 let."),
   mc("Kolik let má století?","100",["10","1000"],"Sto let."),
   mc("Kdo jsou tvoji prarodiče?","babička a dědeček",["sestřenice a bratranec","teta a strýc"],"Rodiče tvých rodičů."),
   mc("Co patří do minulosti?","včera",["zítra","příští rok"],"Minulost = co už se stalo.")]
lesson("minulost","pu",3,"Jak se žilo dřív","Minulost, pověsti a jak se život lišil od dneška.",
 [P("Čas","i-book",["<b>minulost</b> – co bylo, <b>přítomnost</b> – co je, <b>budoucnost</b> – co bude","desetiletí = <b>10 let</b>, století = <b>100 let</b>"]),
  P("Dříve","i-okc",["Svítilo se <b>svíčkami</b> a lampami, vařilo na kamnech.","Psalo se <b>perem a inkoustem</b>.","Cestovalo se pěšky, na koni, v kočáře."]),
  P("Kde hledat","i-flag",["muzeum, <b>kronika</b>, staré fotky, vyprávění prarodičů"])],q)

# ================= ANGLIČTINA – první rok =================
def lis(en,cz,others,e=None):
    return {"q":"Poslechni si anglické slovo. Co znamená?","say":en,"sayLang":"en-GB","a":[cz]+others,"c":0,"e":e or (en+" = "+cz)}
def tr(en,cz,others): return mc("Co znamená anglicky „"+en+"“?",cz,others,en+" = "+cz)
def rv(cz,en,others): return mc("Jak se řekne anglicky „"+cz+"“?",en,others,cz+" = "+en)
C=[("red","červená 🔴"),("blue","modrá 🔵"),("green","zelená 🟢"),("yellow","žlutá 🟡"),("black","černá ⚫"),("white","bílá ⚪"),("orange","oranžová 🟠"),("pink","růžová 🩷"),("brown","hnědá 🟤"),("purple","fialová 🟣")]
N=[("one","1"),("two","2"),("three","3"),("four","4"),("five","5"),("six","6"),("seven","7"),("eight","8"),("nine","9"),("ten","10")]
def build(items,kind,R0):
    out=[]; rr=random.Random(R0)
    for i,(en,cz) in enumerate(items):
        oth=[c for e,c in items if c!=cz]; rr.shuffle(oth)
        if i%2==0: out.append(lis(en,cz,oth[:2]))
        else: out.append(tr(en,cz,oth[:2]))
    for en,cz in items[:5]:
        oth=[e for e,c in items if e!=en]; rr.shuffle(oth); out.append(rv(cz.split(" ")[0],en,oth[:2]))
    return out
q=[mc("Jak pozdravíš anglicky?","Hello!",["Goodbye!","Thank you!"],"Hello = ahoj."),
   mc("Jak se anglicky rozloučíš?","Goodbye!",["Hello!","Please!"],"Goodbye / Bye = na shledanou."),
   mc("Co znamená „What's your name?“","Jak se jmenuješ?",["Kolik ti je?","Kde bydlíš?"],"Odpověď: My name is…"),
   mc("Jak řekneš „Jmenuji se Chris.“?","My name is Chris.",["I am Chris years.","Name Chris is."],"My name is …"),
   mc("Co znamená „How are you?“","Jak se máš?",["Kdo jsi?","Co je to?"],"Odpověď: I'm fine, thank you."),
   mc("Co znamená „Thank you“?","děkuji",["prosím","promiň"],"Thank you = děkuji."),
   mc("Co znamená „Good morning“?","dobré ráno",["dobrou noc","dobrou chuť"],"Morning = ráno."),
   lis("Hello","ahoj",["děkuji","na shledanou"]),lis("Goodbye","na shledanou",["ahoj","prosím"]),lis("Thank you","děkuji",["dobré ráno","jak se máš"]),
   mc("Co znamená „Sit down, please.“","Sedni si, prosím.",["Postav se.","Otevři knihu."],"Sit down = sednout si, stand up = postavit se."),
   mc("Co znamená „Stand up.“","Postav se.",["Sedni si.","Poslouchej."],"Stand up = vstaň."),
   mc("Co znamená „Listen!“","Poslouchej!",["Piš!","Kresli!"],"Listen = poslouchej, look = podívej se.")]
lesson("aj-hello","aj",9,"Hello! – pozdravy a ve třídě","První anglická slovíčka: pozdravy, jméno a pokyny ve třídě. Poslouchej a opakuj!",
 [TB("Pozdravy","i-book",["anglicky","česky"],[["Hello! / Hi!","Ahoj!"],["Goodbye! / Bye!","Na shledanou!"],["Good morning!","Dobré ráno!"],["What's your name?","Jak se jmenuješ?"],["My name is …","Jmenuji se …"],["How are you? – I'm fine.","Jak se máš? – Mám se dobře."],["Thank you. / Please.","Děkuji. / Prosím."]]),
  TB("Ve třídě","i-okc",["anglicky","česky"],[["Sit down.","Sedni si."],["Stand up.","Postav se."],["Listen.","Poslouchej."],["Look.","Podívej se."]])],q,["Anglicky se píše jinak, než se čte – vždycky si slovo <b>poslechni</b>."])
lesson("aj-colours","aj",10,"Colours – barvy","Deset barev anglicky. Klepni na reproduktor a poslouchej výslovnost.",
 [TB("Barvy","i-book",["anglicky","česky"],[[e,c] for e,c in C])],build(C,"c",11))
lesson("aj-numbers","aj",11,"Numbers 1–10 – čísla","Počítáme anglicky do deseti.",
 [TB("Čísla","i-book",["číslo","anglicky"],[[c,e] for e,c in N])],build(N,"n",12)+[mc("Kolik je „two + three“?","five",["four","six"],"2 + 3 = 5 = five."),mc("Kolik je „ten − one“?","nine",["eight","seven"],"10 − 1 = 9 = nine.")])
A=[("dog","pes 🐶"),("cat","kočka 🐱"),("fish","ryba 🐟"),("bird","pták 🐦"),("mouse","myš 🐭"),("horse","kůň 🐴"),("cow","kráva 🐮"),("pig","prase 🐷"),("rabbit","králík 🐰"),("duck","kachna 🦆")]
lesson("aj-animals","aj",12,"Animals – zvířata","Domácí zvířata anglicky. Víš, jak se řekne pes nebo králík?",
 [TB("Zvířata","i-book",["anglicky","česky"],[[e,c] for e,c in A])],build(A,"a",13)+[mc("Co znamená „I have got a dog.“","Mám psa.",["Jsem pes.","Nemám psa."],"I have got = mám.")])
S=[("pen","pero 🖊️"),("pencil","tužka ✏️"),("book","kniha 📕"),("bag","taška 🎒"),("ruler","pravítko 📏"),("rubber","guma"),("desk","lavice"),("chair","židle 🪑"),("crayon","pastelka 🖍️"),("scissors","nůžky ✂️")]
lesson("aj-school","aj",1,"School things – věci ve škole","Co máš v aktovce? Anglicky!",
 [TB("Ve škole","i-book",["anglicky","česky"],[[e,c] for e,c in S])],build(S,"s",14)+[mc("Co znamená „Open your book.“","Otevři si knihu.",["Zavři tašku.","Vezmi si tužku."],"Open = otevři, close = zavři.")])
F=[("mum","maminka"),("dad","tatínek"),("sister","sestra"),("brother","bratr"),("grandma","babička"),("grandpa","dědeček"),("baby","miminko 👶"),("family","rodina 👨‍👩‍👧‍👦")]
lesson("aj-family","aj",2,"My family – rodina","Představ svou rodinu anglicky: This is my mum.",
 [TB("Rodina","i-book",["anglicky","česky"],[[e,c] for e,c in F]),P("Věta","i-okc",["<b>This is my mum.</b> = To je moje maminka."])],build(F,"f",15)+[mc("Co znamená „This is my brother.“","To je můj bratr.",["Tohle je moje sestra.","Mám bratra rád."],"This is my… = to je můj/moje…")])
B=[("head","hlava"),("eyes","oči 👀"),("ears","uši 👂"),("nose","nos 👃"),("mouth","pusa 👄"),("hands","ruce ✋"),("legs","nohy 🦵"),("arms","paže"),("hair","vlasy"),("feet","chodidla 🦶")]
lesson("aj-body","aj",3,"My body – tělo","Head, shoulders, knees and toes! Části těla anglicky.",
 [TB("Tělo","i-book",["anglicky","česky"],[[e,c] for e,c in B])],build(B,"b",16)+[mc("Co uděláš na pokyn „Touch your nose.“?","dotknu se nosu",["zavřu oči","zvednu nohu"],"Touch = dotkni se.")])
FD=[("apple","jablko 🍎"),("banana","banán 🍌"),("bread","chléb 🍞"),("milk","mléko 🥛"),("water","voda 💧"),("cake","dort 🎂"),("egg","vejce 🥚"),("cheese","sýr 🧀"),("orange","pomeranč 🍊"),("ice cream","zmrzlina 🍦")]
lesson("aj-food","aj",4,"Food – jídlo","Co rád jíš? I like apples!",
 [TB("Jídlo","i-book",["anglicky","česky"],[[e,c] for e,c in FD]),P("Věty","i-okc",["<b>I like</b> … = Mám rád …","<b>I don't like</b> … = Nemám rád …"])],build(FD,"d",17)+[mc("Co znamená „I like bananas.“","Mám rád banány.",["Nemám rád banány.","Jím banán."],"I like = mám rád.")])
T=[("ball","míč ⚽"),("doll","panenka"),("car","auto 🚗"),("teddy bear","plyšový medvídek 🧸"),("kite","drak (pouštěcí) 🪁"),("bike","kolo 🚲"),("train","vlak 🚂"),("robot","robot 🤖")]
lesson("aj-toys","aj",5,"Toys – hračky","Jaké hračky máš? I've got a ball!",
 [TB("Hračky","i-book",["anglicky","česky"],[[e,c] for e,c in T])],build(T,"t",18))
json.dump(LIB,open('/tmp/k3/lib.json','w'),ensure_ascii=False)
print(len(LIB),sum(len(l['quiz']) for l in LIB))
print([(l['id'],len(l['quiz'])) for l in LIB[15:]])
