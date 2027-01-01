# ISPRAVKE — evidencija ispravljenih tvrdnji

Ova datoteka vodi **svaku tvrdnju koja je iznesena javno, a kasnije se pokazala netočnom ili nepotpunom**.
Pravilo knjige: pogreška se ne briše — bilježi se (što je pisalo, što je točno, odakle to znamo, gdje je ispravljeno).
Datum u zagradi = datum provjere na primarnom izvoru.

---

## ISPRAVAK-001 · 14. 9. 2026. · METR-ov vremenski horizont

- **Pisalo je:** METR-ov vremenski horizont za frontier model u veljači 2026. iznosi ~13–14,5 h. (izlaganje IUC Dubrovnik, 11. 9. 2026., slajd 16)
- **Točno je:** prvotna METR-ova procjena za **Claude Opus 4.6** (20. 2. 2026.) bila je **~14,5 h**, ali je METR **3. 3. 2026. ispravio bug** u svom modeliranju i vrijednost spustio na **~12 h**.
- **Uz to:** METR uz graf navodi: *„Measurements above 16 hrs are unreliable with our current task suite."* **Claude Mythos** (ožujak 2026.) ocijenjen je na **16+ h** — što je gornja granica skupa zadataka, a ne novi plato.
- **Izvor:** METR (2025), arXiv:2503.14499 (NeurIPS 2025); METR-ova napomena uz graf (2026.); A. Cotra (METR), *I underestimated AI capabilities (again)*, 3. 3. 2026.
- **Posljedica za tekst:** horizont se navodi kao **~12 h (nakon ispravka, 3. 3. 2026.)**, a svako navođenje brojke iznad 16 h mora nositi napomenu o nepouzdanosti mjerenja.
- **Ispravljeno u:** `referencije/REFERENCE_BASE.md` (skupina G) · `data/fakti.csv` (`metr_horizon_2026`, novi `metr_unreliable_above`)

## ISPRAVAK-002 · 14. 9. 2026. · Strop GPQA

- **Pisalo je:** strop GPQA („nesporno točni" odgovori) ≈ **90 %**. (izlaganje, slajd 17)
- **Točno je:** strop je **~80 %** (zavisi od podskupa); GPQA je **zasićen 11/2025** (Gemini 3 Pro @ 93,8 %), a **Anthropic ga prestaje izvještavati od 6/2026**.
- **Izvor:** A. D. Thompson, *Mapping IQ, MMLU, MMLU-Pro, GPQA, HLE*, LifeArchitect.ai (ažurirano 4. 8. 2026.); Rein et al. (2023), arXiv:2311.12022.
- **Ispravljeno u:** `referencije/REFERENCE_BASE.md` (skupina H) · `data/fakti.csv` (`gpqa_ceiling` = 80, uz novi `mmlu_ceiling` 91 i `mmlu_pro_ceiling` 90 za kontekst)

## ISPRAVAK-003 · 14. 9. 2026. · Strop HLE (nepotpuna tvrdnja)

- **Pisalo je:** strop HLE = **25,6 %**. (izlaganje, slajd 17)
- **Nepotpuno je:** postoje **dva izvora s različitim vrijednostima** — **~51,3 %** (FutureHouse, 7/2025) i **25,6 %** (Alibaba, 2/2026, arXiv:2602.13964v2). HLE je **gotovo zasićen 12/2025** (GPT-5.2 @ 50 %).
- **Izvor:** Thompson (2026), *Mapping*; HLE (2026), *Nature* 649:1139–1146, DOI 10.1038/s41586-025-09962-4.
- **Posljedica za tekst:** nikad se ne navodi jedan strop kao jedini — navode se **oba, s izvorom i datumom**.
- **Ispravljeno u:** `referencije/REFERENCE_BASE.md` (skupina G) · `data/fakti.csv` (`hle_ceiling` = 51.3 + napomena o Alibabi)

---

## Zašto ovo postoji

Knjiga tvrdi da se razine razlučuju **po vrsti dokaza**, a ne po uvjerljivosti izvora. Ako autor ne bilježi vlastite ispravke, tvrdnja o razlučivanju razina nije vjerodostojna. Zato:

1. **Brojka bez datuma i vrste (mjereno / procjena) nije brojka.**
2. **Ako se dvije mjerne vrijednosti razilaze, navode se obje** — čitatelj dobiva stanje spora, ne autorov izbor.
3. **Ispravak se objavljuje, ne skriva.** Ova datoteka je javna.

## ISPRAVAK-004 — tekst izvan okvira na ploči `fig_omlcc_s1` i potpisi koji su citirali taj tekst

- **Što je pisalo:** na prvoj ploči ljestvice (`fig_omlcc_s1.png`) tekst zaglavlja nedovršenih
  domena glasio je „PSYCHOLOGICAL — reveal on the next click · mental facts · Searle 1995" i
  **prelazio je desni rub panela za 19 px** (tinta do x = 1888, panel do x = 1869). Potpisi
  slika 2.2 i 2.3 citirali su taj tekst („reveal on the next click").
- **Što je točno:** tekst je skraćen na „PSYCHOLOGICAL · mental facts · Searle 1995" (isto kao
  u otkrivenim pločama), pa prekoračenje iznosi **0 px** (mjereno: tinta do x = 1869 = rub
  panela). Nedovršene domene ostaju vidljive kao prigušeni stupci s brojevima 09–16.
- **Zašto je i sadržajno bolje:** „reveal on the next click" uputa je za predavanje (klik), a
  knjiga se ne klika — u tiskanoj slici takva uputa nema smisla.
- **Gdje je ispravljeno:** `figure/fig_omlcc_s1.png` (ponovno izrađeno iz
  `figure/izvori/fig_omlcc_stage.py`), potpisi slika 2.2 i 2.3 u `rukopis/poglavlje-02.md`.
- **Kako je nađeno:** neovisni vizualni pregled 19 figura (3 subagenta) + vlastito mjerenje
  tinte prema rubu panela. Ostalih 18 figura: bez prelijevanja i bez pokvarenih znakova.

## ISPRAVAK-005 — vlastiti pretvarač dijagrama spajao je razlomljene natpise u jedan red

- **Što je bilo:** alat `kod/mermaid_render.py` prevodio je Mermaidov `<foreignObject>` u SVG
  `<text>`, ali je **više redova natpisa spajao u jedan** — natpis je postao širi od kućice i
  tekst je izlazio iz okvira (uočio Benedikt na poslanim slikama).
- **Što je točno:** svaki `<p>` (i svaki `<br/>`) sada je **zaseban** `<text>` uz okomito
  centriranje; PNG za pregled traži se od poslužitelja (crta ga isti Chromium koji je mjerio
  okvire), a SVG za tisak ima ugrađenu sigurnosnu marginu od 8 %.
- **Dokaz:** alat `kod/check_figure_overflow.py` — mjeri prelijevanje pikselima i **provjeren je
  kontrolnim slikama** (tekst unutra → bez nalaza; preko desnoga ruba → nalaz; ispod ruba →
  nalaz; oznaka brida podalje → bez nalaza). Rezultat: 4/4 dijagrama čisto i u Chromiumovu i u
  tiskarskom putu (SVG → resvg).
- **Gdje je ispravljeno:** `kod/mermaid_render.py`, `figure/dijagram-*.svg|png`,
  novi alat `kod/check_figure_overflow.py`.

## ISPRAVAK-006 — iz natpisa dijagrama nestajale su strelice (→) i srednja točka (·)

- **Što je bilo:** filtar koji je iz Mermaid izvora uklanjao emoji bio je napisan kao popis
  **dopuštenih** raspona znakova; sve izvan njih se brisalo. Strelice (`→`, kategorija Sm),
  srednja točka (`·`, Po) i znak `×` (Sm) **nisu** bili u dopuštenome, pa je u dijagramu 13.1
  natpis „Čovjek → agent" ispao kao „Čovjek agent" — tvrdnja je promijenila smisao.
- **Što je točno:** filtar sada uklanja **samo prave emoji** (Unicode kategorija `So`),
  varijacijske selektore i nevidljive spojnike; interpunkcija, strelice i matematički znakovi
  ostaju. Provjera: u 13.1 sada stoje tri natpisa s `→`, u 12.1 dva s `·`.
- **Gdje je ispravljeno:** `kod/mermaid_render.py` (filtar `EMOJI`) i ponovno izrađeni
  `figure/dijagram-*.svg|png`.

## ISPRAVAK-007 — naslovi skupina preklapali su se s okvirima (13.1) i prekratki lomovi

- **Što je bilo:** u dijagramu 13.1 `subgraph` naslovi („Čovjek do agenta", „Agent do čovjeka",
  „Agent do agenta") **preklapali su se s okvirima** čvorova; u 12.1 i 12.4 natpisi su se lomili
  u 5–7 redaka, a slike su bile 4:1 stripovi — na 150 mm širine tekst bi ispao oko 5 pt.
- **Što je točno:** 13.1 više ne rabi `subgraph` (tri konfiguracije su čvorovi u mreži),
  12.4 je prebačen u uspravno stablo, lomovi natpisa kontroliraju se zapisom `%% wrap: N` u
  izvoru dijagrama. Izmjereno: tekst sada 8,5–17 pt na 150 mm (prije ~5 pt), bez stripova.
- **Kako je nađeno:** vlastitim pregledom slika nakon uključivanja `model.supports_vision`
  (→ ISPRAVAK-008); mjerilo prelijevanja te stvari **ne vidi** jer tekst nije izlazio iz okvira.

## ISPRAVAK-008 — Hermes je vision prosljeđivao lokalnom modelu iako glavni model ima vision

- **Što je bilo:** `auxiliary.vision` bio je postavljen na `custom:gemma4`
  (`gemma-4-26b-a4b-nvfp4`), a `model.supports_vision` nije bio deklariran — pa je svaki
  `vision_analyze` išao na lokalni Gemma 4 i vraćao **opis u tekstu**, umjesto da sliku priloži
  glavnome modelu. Posljedica: tri pogrešne prosudbe o figurama („pokvaren znak" = glava
  strelice) i prešućeni stvarni kvarovi (preklapanje naslova, nestale strelice).
- **Dokaz da glavni model ima vision:** slika poslana izravno na `deepseek-flash`
  (`/v1/chat/completions`, `image_url`) vraća točan odgovor („7391" i „donjoj").
- **Što je točno:** `hermes config set model.supports_vision true` (kopija configa:
  `config.yaml.prije-vision.bak`). Sada `vision_analyze` prilaže sliku izravno.
- **Napomena:** promjena vrijedi za nove sesije; u tekućoj je već stupila na snagu.

## ISPRAVAK-009 — tri figure ispod tiskarske rezolucije zamijenjene vektorskim dijagramima

- **Što je bilo:** tri PNG figure bile su ispod granice za tisak (~1800 px za 150 mm pri 300 dpi):
  `fig_razine` (891 × 832), `fig_emerg_hijerarhija` (873 × 437), `fig_voda` (952 × 672). U tisku
  bi bile mutne, a skaliranje rastra ne pomaže.
- **Što je točno:** sve tri zamijenjene su **vektorskim dijagramima** (SVG + PNG ~2000 px):
  `dijagram-1-5-slojevi-stvarnosti` (Slika 1.2), `dijagram-3-3-emergentna-hijerarhija`
  (Slika 3.1) i `dijagram-3-4-voda` (Slika 3.2). Stare PNG datoteke **uklonjene** su iz repoa,
  a potpisi prepisani prema onome što se na novim slikama stvarno vidi (npr. Slika 1.2 sada
  nosi i zaglavlja ljestvica — Hartmann 1940 te Novikoff 1945 · Feibleman 1954 — kojih na
  staroj slici nije bilo, pa se nije znalo čija je koja ljestvica).
- **Napomena o kriteriju:** vektorski dijagram nema „rezoluciju"; mjerilo je sada **veličina
  teksta na stranici** (traženo ≥ 8 pt pri širini 150 mm). Izmjereno za sve dijagrame:
  8,2–28 pt.

## ISPRAVAK-010 — četiri nova dijagrama ondje gdje je tekst tražio sliku

- **Dodano:** Slika 4.2 (`dijagram-4-5-vrste-dokaza`, trijaža mjereno/procjena/izvedeno),
  Slika 7.1 (`dijagram-7-5-pet-uvjeta`, pet uvjeta komunikacijskoga čina), Slika 8.1
  (`dijagram-8-1-statusna-funkcija`, X broji kao Y u kontekstu C) i Slika 14.1
  (`dijagram-14-6-funkcionalno-intrinzicno`, funkcionalno i intrinzično po razinama 12–16).
- **Zašto:** to su mjesta na kojima čitatelj mora držati nekoliko odnosa istodobno (trijaža,
  pet kumulativnih uvjeta, tri mjesta formule, dvije vrste prisutnosti kroz pet razina) —
  upravo ondje slika radi posao koji rečenica radi sporije.
- **Provjera:** svaki dijagram pregledan je vizualno (`model.supports_vision` uključen) i
  izmjeren (`check_figure_overflow.py`); vrijednosti u Slici 14.1 prepisane su iz tablice 14.6.

## ISPRAVAK-011 — rukopis je o sebi tvrdio nešto netočno (pogl. 16)

- **Što je bilo:** na kraju 16. poglavlja, u bloku „Otvoreno za provjeru u ovoj datoteci", stajale su
  dvije tvrdnje koje su u međuvremenu postale netočne: (3) da poglavlje 9 **nema** odjeljak
  „Kako bismo znali da griješimo" i (4) da u rukopisu **nema** poglavlja 4 i 15, pa se upute na 4.x i
  15.x odnose na plan, a ne na tekst.
- **Što je točno (17. 9. 2026.):** poglavlje 9 **ima** taj odjeljak, a poglavlja 4 (7.113 riječi) i 15
  (6.488 riječi) **postoje** i dovršena su.
- **Kako je ispravljeno:** tvrdnje nisu obrisane nego prepisane kao **riješene stavke** s datumom, uz
  uputu na ovaj zapis. Razlog je isti kao i za sve ostale ispravke: pogreška se ne briše, jer brisanje
  skriva i samu činjenicu da je rukopis jedno vrijeme bio nepotpun.
- **Uz to:** `check_fakti.py --strict` upozorio je na brojku **300 dimenzija** (fastText cc.hr.300) u
  potpisu slike 10.2 koje nije bilo u evidenciji; dodan je zapis `fasttext_hr_dim` u `data/fakti.csv`.
  Alat `check_lit.py` proširen je tako da provjerava i dijelove rukopisa **bez** popisa literature
  (uvod, zaključak, predgovor, studija slučaja) — u smjeru citat → baza.

## ISPRAVAK-012 — bibliografski podaci provjereni na primarnim izvorima (17. 9. 2026.)

**Što je bilo:** baza referenci navodila je četiri protokola (MCP, A2A, AP2, x402) i šest izvještaja
(GreyNoise, Tenable, Chroma, Knight, t-SNE/UMAP, Perak & Ban Kirigin 2023) **bez punih bibliografskih
podataka**, s oznakom ❓. Uz to je popis literature poglavlja 5 sadržavao **„Perak 2018, 2019"** —
radove kojih nema (OMLCC je izlaganje 2017a; 2017b, kako stoji i u odjeljku K baze).

**Što je utvrđeno (provjereno na primarnim izvorima, ne preko posrednika):**

| jedinica | utvrđeno |
|---|---|
| Anthropic 2024 (MCP) | *Introducing the Model Context Protocol*, spec. rev. 2024-11-05, objavljeno 25. 11. 2024. |
| Google 2025 (A2A) | *Announcing the Agent2Agent Protocol (A2A)*, Google Developers Blog, 9. 4. 2025. |
| Google 2025 (AP2) | *Powering AI commerce with the new Agent Payments Protocol (AP2)*, Google Cloud Blog, 16. 9. 2025. |
| Coinbase 2025 (x402) | *Introducing x402*, Coinbase Developer Platform, 6. 5. 2025. |
| Knight 2025 | *Levels of Autonomy for AI Agents*, **autori Feng, McDonald i Zhang**, 25-15 Knight First Amend. Inst., 28. 7. 2025.; pet razina autonomije |
| Chroma 2025 | Hong, Troynikov i Huber, *Context Rot*, Chroma Technical Report, 14. 7. 2025. |
| GreyNoise 2026 | *Agents Gone Wild…*, 9. 9. 2026. (potvrđene i brojke: 395 organizacija, 440 instanci, 48 zemalja) |
| Tenable 2026 | Research Special Operations, *The Agentic AI threat cluster…*, 14. 8. 2026. |
| t-SNE | van der Maaten & Hinton 2008, *JMLR* 9(86): 2579–2605 |
| UMAP | McInnes, Healy i Melville 2018, arXiv:1802.03426 (DOI 10.48550/arXiv.1802.03426) |
| Perak & Ban Kirigin 2023 | *Natural Language Engineering* 29(3): 584–614, DOI 10.1017/S1351324922000274 (Crossref) |

**Što je ispravljeno u rukopisu:**
1. poglavlje 5 — popis literature: „Perak 2014, 2018, 2019, 2025, 2026" → **„Perak 2014 · Perak 2025 · Perak 2026 · Perak, OMLCC - izlaganja 2017a; 2017b"**;
2. poglavlje 10 — t-SNE i UMAP više se ne navode samo imenom: dodani su citati i oba rada u popis;
3. poglavlja 3, 6 i 4 — ukinute napomene da se „puni podaci preuzimaju iz autorove bibliografije" (podaci su sada u bazi);
4. poglavlja 12 i 14 — ❓ blokovi skraćeni: riješene stavke (bibliografije, Knight) premještene u „Zatvoreno", ostaju samo one koje nisu bibliografske (vrsta brojke; nalazi o odsutnosti).

**Što ostaje otvoreno:** tipološka replikacija ljestvice (pogl. 2), nalazi o odsutnosti (pogl. 11, 14, 15, 16) i Perak 2025 (naslov i izdanje iz autorove bibliografije).

## ISPRAVAK-013 — popis literature 11. poglavlja bio je u drugom formatu, pa nije bio provjeravan (27. 9. 2026.)

**Što je bilo:** 11. poglavlje imalo je popis literature u **vlastitome formatu** — pune bibliografske
jedinice, jedna po retku s critom (`- Autor, I. (godina). Naslov…`) — dok sva ostala poglavlja rabe
jednoredni oblik `Autor godina · Autor godina` pod naslovom `### Literatura poglavlja`.
**Posljedica:** `kod/check_lit.py` čita popis iz **prvoga retka** iza naslova, pa je u tome poglavlju
provjeravao **1 jedinicu umjesto 24**: ostalih 23 nisu bile ni provjerene prema tekstu (smjer A), a u
repozitoriju su **dvostruko** stajali podaci koji pripadaju isključivo `referencije/REFERENCE_BASE.md`.

**Dokaz da je riječ o stvarnome propustu, a ne o stilu:** prije ispravka `check_lit.py` je izvješćivao
*425 jedinica / 909 citata*; nakon pretvorbe **459 jedinica / 926 citata** — razlika od 23 jedinice
u poglavlju 11 je upravo ono što nije bilo obuhvaćeno.

**Što je ispravljeno:** popis 11. poglavlja pretvoren je u standardni oblik (23 postojeće jedinice +
novi `Li et al. 2026`), a pune bibliografske jedinice ostaju samo u `REFERENCE_BASE.md`, kako pravilo
i nalaže. Nakon pretvorbe **sve jedinice prolaze oba smjera provjere** (nijedna nije prijavljena kao
„u popisu, a ne u tekstu", što je i kontrola da popis nije nabujao).

**Napomena za buduće unose:** nova poglavlja i dodaci moraju rabiti jednoredni oblik; ako se u nekom
popisu pojavi crita na početku retka, provjera ga **neće** obuhvatiti — a to je tišina koja izgleda
kao čistoća.

## ZAPIS-001 — dopuna izvora iz *Naturea* i njegovih časopisa (27. 9. 2026.)

Nije ispravak, nego zapis o dopuni: u knjigu je uneseno **dvanaest provjerenih izvora** iz *Naturea*
i časopisa u njegovu portfelju (odjeljak **M** u `referencije/REFERENCE_BASE.md`; puni popis ondje).
Svi su pročitani na primarnom izvoru, a bibliografski su podaci provjereni i u **Crossrefu**
(autori, volumen, stranice, DOI, datumi). Tri najveće dopune nisu citati nego **dokumentirani
slučajevi**: sustav **Robin** (autorstvo koje je preuzeto), **AISI** (provjera koja je glumljena) i
**australski upad** (sankcija koja se pokreće) — ušli su u poglavlja 12.5, 13.6 i 15.3 te u studiju
slučaja (novi slučajevi D i E).

## ZAPIS-002 — dodan sloj srodnih okvira: 4E kognicija, sistemske teorije i ANT (27. 9. 2026.)

Nije ispravak, nego zapis o dopuni koju je zatražio autor: knjizi je nedostajao **teorijski sloj
srodnih tradicija** i reference na kanonska djela. Dodano je:

- **novi dodatak H** (*rukopis/dodaci/dodatak-H-srodni-okviri.md*) — 4E kognicija (Varela, Thompson
  i Rosch; Clark; Clark i Chalmers; Noë; Gallagher; Thompson; Chemero; Menary; Hutto i Myin; Newen
  i sur.; Gibson; Brooks; Wilson; Engel i sur.), sistemske teorije i kibernetika (Wiener; Ashby;
  Bateson; Maturana i Varela; Prigogine i Stengers; Kauffman; Rosen; Capra; Capra i Luisi; Meadows;
  Luhmann) te ANT, teorija asemblaza i prevođenje (Latour; Callon; DeLanda) — sa **tablicom „što se
  preuzima / gdje se razilazi"** i s ishodom da nijedan od tih okvira ne daje **ljestvicu s
  pripisivanjem**, što je jedini dio na koji knjiga polaže pravo;
- **četiri odlomka u poglavljima** koja tim okvirima pripadaju: 1.5 (sistemska linija ljestvice),
  11.5 (4E: modelu od četiriju E pripadaju *ugrađenost* i *proširenost*, ne utjelovljenje),
  12.3 (autopoeza i zatvorenost prema djelotvornoj uzročnosti kao dva kriterija koja model **ne**
  zadovoljava) i 14.3 (Luhmann: društvo se sastoji od komunikacija);
- **33 nove jedinice u bazi referenci** (odjeljak **N**), s DOI-em ondje gdje postoji i s oznakom
  ☑ za kanonska djela bez DOI-a; svi su podaci provjereni u **Crossrefu** 27. 9. 2026.

**Uz to je proširen alat:** `kod/check_lit.py` sada prihvaća i naslov `### Literatura dodatka`, pa
dodatak H nije samo provjeren u smjeru *citat → baza*, nego mu je i popis provjeren prema tekstu
(dosad su dodaci s popisom bili izvan smjera A — ista vrsta tišine kao u ISPRAVKU-013).

## ISPRAVAK-014 — radne godine na naslovima slika i ponavljane „polureference" (27. 9. 2026.)

**Što je bilo:** naslovi generiranih slika ljestvice (`fig_omlcc16.png`, `fig_omlcc_s1`–`fig_omlcc_s3.png`)
nosili su radnu godišnju oznaku **„(Perak 2018; 2019)"** koja **nije referencija** — takve publikacije ne
postoje (odjeljak K baze). Slika je time nosila citat koji se u knjizi ne smije rabiti, a potpisi su to
morali objašnjavati („radna oznaka koja nije valjana referencija"), što je čitatelju šum. Uz to je
puni citat izlaganja stajao **14 puta** u tijelu poglavlja 2, plus u potpisima slika i u sažetku.

**Što je točno:**
1. skripte `figure/izvori/skripte/fig_omlcc16.py` i `fig_omlcc_stage.py` izmijenjene su (naslov bez
   godine i bez citata), a slike su **ponovno generirane** — provjereno čitanjem slike: naslov je
   „OMLCC — 16 levels of ontological complexity"; skripte sada same upisuju u `figure/` repozitorija i
   izlazni direktorij primaju kao argument;
2. iz poglavlja 2 uklonjene su **ponavljane polureference**: atribucija se izriče **na jednome mjestu
   (pogl. 2.1)**, a na svim ostalim mjestima stoji uputa (→ pogl. 2.1);
3. popis literature poglavlja 2 sveden je na kratki oblik `Perak, OMLCC - izlaganja 2017a; 2017b`,
   kakav rabe i ostala poglavlja.

**Zašto izlaganje nije izbrisano posve:** okvir **nije objavljen integralno**, pa je izlaganje jedini
izvor za razradu na šesnaest razina; izbrisati i posljednju uputu značilo bi ostaviti tvrdnju bez
nositelja. Zato je sačuvano **na jednome mjestu, s punim podacima**, a svugdje drugdje zamijenjeno uputom.

## ZAPIS-003 — drugo poglavlje razrađeno: ime okvira, razine i karta knjige (27. 9. 2026.)

Dopuna koju je zatražio autor („što je to OMLCC i zašto ga tako zovemo; više pažnje razinama; povezati
sve više"):

- **novi odjeljak 2.1 „Što je OMLCC: ime, oblik i namjena"** — što je okvir u jednoj rečenici, značenje
  **svake riječi** kratice (*ontološki · model · leksičkih koncepata · konstrukcija*), zašto se u knjizi
  rabi kratica, i **status okvira s načinom citiranja na jednome mjestu** (dosad razasut po poglavlju);
  dotadašnji odjeljak o domenama postao je **2.1.1** (numeracija ostalih odjeljaka nepromijenjena, pa
  se nijedna postojeća uputa u knjizi nije morala mijenjati);
- **podnaslovi 2.2.1–2.2.3** (materijalna, psihološka, društvena domena) radi čitljivosti i navigacije;
- **nova karta „Gdje se koja razina obrađuje u ovoj knjizi"** (u 2.3): za svaku od šesnaest razina —
  tipičan primjer i odjeljci u kojima se mjeri ili opovrgava; to je najkraći put od okvira do primjene;
- **odjeljak 2.6 proširen** trima srodnim tradicijama koje su u knjigu ušle istoga dana (sistemske
  teorije i kibernetika, ANT i asemblazi, Luhmann) s uputama na **dodatak H**;
- popis literature poglavlja 2 proširen s devet jedinica (Ashby, Brdar i sur., Callon, Capra & Luisi,
  DeLanda, Latour, Luhmann, Meadows, Wiener).

## ZAPIS-004 — Dodatak I: formalizacija razina (entiteti, interakcije, zakoni sastavljanja) (27. 9. 2026.)

Dopuna koju je zatražio autor („puna razrada s formalizacijom entiteta i interakcija"):

- **novi dodatak I** (*rukopis/dodaci/dodatak-I-formalizacija-razina.md*): oznake i pravila dobroga
  zapisa (**L_n = (E_n, R_n, P_n)**, relacijska shema *a{E} — [p : r] → b{E}*, mreža N_n, **peterokut
  interakcije** (r, p, arnost, smjer, uvjet dopuštenosti; učinak), **zakon sastavljanja κ_n : N_n ↦
  e_{n+1}{p}**, slaba emergencija, dva testa koja određuju broj razina);
- **tablica potpisa svih šesnaest razina** (E_n, R_n s potpisom, P_n);
- **za svaku razinu** — formalizacija **entiteta**, formalizacija **interakcije** s uvjetom dopuštenosti,
  **zakon sastavljanja**, **kako se čita iz podataka** i **što bi je oborilo** (16 blokova u tri domene);
- **I.6** izvodi četiri posljedice, među njima ključnu: društvene se razine od nižih ne razlikuju po
  složenosti nego po tome što im je **uvjet dopuštenosti priznanje drugoga** — zato se ne mogu izračunati
  iz nižih razina, i zato modelu ne nedostaje razina, nego priznanje koje bi ga obvezalo;
- u poglavlju 2 dodan odlomak „Formalni zapis ljestvice" (u 2.2) i uputa na dodatak I uz tablicu shema
  (u 2.3); uvod, README i plan sada navode dodatke **A–I**.

**Napomena o vrsti tvrdnje:** formalizacija je **autorova i iznosi se prvi put**; ona **ne dodaje** nove
tvrdnje o svijetu, nego zapisuje postojeće. Mjere ostaju u tekstu i u `data/fakti.csv`, s naznačenom vrstom.

## ISPRAVAK-015 — κ-oznake u dodatku I bile mješovito indeksirane (27. 9. 2026.)

**Što je nađeno.** Dok se crtala slika lanca zakona sastavljanja (→ ZAPIS-005), provjerene su sve
formulacije zakona κ u dodatku I. Pokazalo se da su **indeksi bili mješoviti**: dio formulacija
slijedio je definiciju iz I.1 (**κ_n : N_n ↦ e_{n+1}** — mreža razine *n* daje entitet razine *n+1*),
a dio je uzimao mrežu razine *n+1* (npr. *κ₅: gibanja ↦ događaj₇* uz *κ₆: (Σ, ≺) ↦ oznaka₈*).

**Zašto je to bilo ozbiljno.** Formula je obećanje o tome **što se s čime povezuje**. Mješoviti indeksi
ne bi bili vidljivi u čitanju, ali bi slika koja crta lanac tvrdila nešto drugo od teksta — čime pada
pravilo „figura nikada ne smije tvrditi više od teksta".

**Što je učinjeno.** **Svih šesnaest formulacija** prepisano je u jedinstveni oblik **κ_n : N_n ↦ e_{n+1}{p}**,
sačuvana je svaka dosadašnja pojašnjavajuća rečenica, uz to:
- **L1** je izričito označen kao **polazište** (nema prethodne mreže, pa nema ni κ ni ε);
- **iznad razine 16** petlja se **zatvara** (κ₁₆ : N₁₆ ↦ *zajednica kao nositelj*), što nije nova razina.

**Provjera.** Slika I.1 i tri ploče (slike I.2–I.4) sada crtaju točno taj lanac: strelica između razina
*k* i *k+1* nosi **κ_k**. Nalaz je zabilježen ovdje, a ne prešućen: pogreška se ne briše, nego bilježi.

## ZAPIS-005 — Slike I.1–I.4: lanac κ i tri ploče po domenama (27./28. 9. 2026.)

Autor je zatražio sliku lanca („Ajde, lanac"), a zatim i **tri detaljne ploče** po domenama.

- **Slika I.1** (*figure/dijagram-I-1-lanac-kapa.svg/.png*) — lanac zakona sastavljanja κ₁–κ₁₅:
  zmijski raspored (1–8 odozgo prema dolje, 9–16 odozdo prema gore), svaka kućica nosi naziv razine,
  entitet *e_n* i svojstva koja razina donosi; prijelaz 8 → 9 vodoravan; u podnožju zapis
  κ_n : N_n ↦ e(n+1){p} i zatvaranje petlje iznad 16. U tekstu: uvodna rečenica i potpis u **I.1**,
  uputa iz **pogl. 2.2**.
- **Slike I.2–I.4** (*figure/dijagram-I-2-materijalna-domena*, *-I-3-psiholoska-domena*,
  *-I-4-drustvena-domena*, svaka .svg + .png) — **tri ploče po domenama** (1–8, 9–11, 12–16), u kojima
  svaka kućica nosi: entitet *e_n*, **relaciju s arnošću**, **uvjet dopuštenosti**, **učinak**,
  **gdje se čita u podacima** i **što bi razinu oborilo**; strelice nose zakone κ_n, a prijelaz između
  redova vlastitu oznaku. U tekstu: uvodna rečenica i potpis u **I.3, I.4 i I.5**, uputa iz **pogl. 2.2**.

**Kako su provjerene (dvije razine).** (1) **Mjerenjem** — skripta *figure/izvori/skripte/fig_ploce_domena.py*
prije spremanja sama mjeri svaki redak teksta i svaku oznaku κ te prijavi svaki izlazak iz kućice ili
ulazak oznake u kućicu; mjerenje je pokazalo i **stvarnu grešku u rasporedu** (osi nisu ispunjavale
platno, pa „inčne" mjere nisu bile inči) — popravljeno, nakon čega je nalaza **0**. (2) **Čitanjem slike**
— `check_figure_overflow` ove slike ne može mjeriti (nema prepoznatljivih kućica), pa su pregledane okom,
uz ispravke: visina retka sada slijedi veličinu fonta (prije se tekst preklapao), a oznake κ lomljene su
tako da ostanu unutar razmaka među kućicama.

**Vrsta tvrdnje.** Slike **ne dodaju** nove tvrdnje: svaka kućica ponavlja ono što stoji u dodatku I,
i to bez ijedne brojke i bez ijedne referencije (citiranje okvira ostaje na jednome mjestu — pogl. 2.1).

## ZAPIS-006 — Stilski standard (Katičićev glas) i prvo poglavlje kao uzorak (30. 9. 2026.)

Autor: „u prethodnoj knjizi vrlo veliki skok je bio kad sam tražio da se stil pisanja poveže sa
Radoslav Katičić stilom" → standard se ovaj put **zapisuje i mjeri**, a ne izvodi jednokratno.

- **`docs/STIL.md`** — standard proze: osam pravila (naglasak nosi sintaksa, ne masno slovo; rečenica
  kao jedinica argumenta; umetak u zavisnoj surečenici, ne među crtama; popis samo kao aparat; čestice
  rade posao; bez menadžerskoga registra; stega citata i brojki netaknuta; stil ne mijenja sadržaj),
  tablica „što se dira / što se ne dira", pragovi i pet stvarnih primjera prije → poslije.
- **`kod/check_stil.py`** — mjerni alat: gustoća podebljanoga, dužina rečenice, udio kratkih i dugih
  rečenica, „upravo", čestični repertoar, klišeje, popisni redci, umetci među crtama; te
  `--usporedi stara nova` koji dokazuje da citati, godine, brojke, naslovi i upute **nisu izgubljeni**.
- **Poglavlje 1 prepričano** kao uzorak. Mjere prije → poslije:

| mjera | prije | poslije | prag |
|---|---|---|---|
| podebljano (udio riječi) | 11,0 % | **0,6 %** | ≤ 10 % (cilj 5) |
| „upravo" | 14,6 / 10.000 | **2,4 / 10.000** | ≤ 3 |
| čestični repertoar (različitih) | 3 | **5** (dakle, pritom, tek, naime, usto) | ≥ 5 |
| klišeje | 1 („u okviru") | **0** | ≤ 5 u knjizi |
| umetci među crtama | 21,9 / 10.000 | **7,3 / 10.000** | iznimka |
| srednja rečenica | 21,8 | 21,3 | 20–30 |
| \<12 riječi / >40 riječi | 27,0 % / 7,8 % | 27,7 % / 6,8 % | ≥ 18 % / ≤ 14 % |

- **Provjera istovjetnosti sadržaja** (`--usporedi`): citati (autor+godina) **33 → 33**, godine
  **33 → 33**, brojke s jedinicom 1 → 1, upute (→) **13 → 13**; jedina razlika je **preimenovan
  naslov 1.7** („Što razina NIJE" → „Što razina nije", u skladu sa standardom). Nijedan citat,
  brojka ni uputa nije izgubljena.
- **Ostale provjere nakon zahvata:** `check_lit` (544 jedinice / 1.072 citata), `check_fakti --strict`,
  `check_cisto`, `check_links`, `check_refs` — svi prolaze.

**Redoslijed ostaje obvezujući:** stilski prolaz → recenzije → lektura (lektura poslije stila, inače se
plaća dvaput i potvrda pada). Sljedeće: poglavlja 2–16, jedno po jedno, uz mjerenje prije i poslije.

## ZAPIS-007 — Odluka autora: masno slovo ostaje na POJMOVIMA (30. 9. 2026.)

Autor: „Ostavi ovo masno, čini mi se jasnije kad su pojmovi otisnuti masnim slovima, zar ne?" — odluka
je prihvaćena i **ugrađena u standard kao razlika između dviju vrsta masnoga**:

- **podebljan pojam (dopušteno, poželjno):** masno označuje nazivlje — pojam se podeblja kad se uvodi i
  definira te ondje gdje je nositelj tvrdnje (*holon*, *gotovo-razloživost*, *slaba emergencija*,
  *kausalna emergencija*, *kauzalno isključivanje*, *artefakt mjere*, *supervenijencija*);
- **podebljana tvrdnja (zabranjeno):** masno se ne stavlja na cijelu rečenicu ni na zaključak;
  naglasak tvrdnje nose sintaksa, red riječi i čestice.

**Mjerni kriterij u `check_stil.py`** sada razlikuje oboje: ukupno podebljano ≤ 15 % riječi, a
podebljanih odlomaka **dužih od šest riječi** ≤ 10 % svih podebljanih odlomaka (to su „podebljane
tvrdnje"). Poglavlje 1 nakon vraćanja masnoga: **podebljano 3,0 %** (prije zahvata 11,0 %), dugih
podebljanih odlomaka **1,7 %**, uz zadržane sve ostale dobitke („upravo" 2,4/10.000, čestice 5/12,
klišeje 0, umetci među crtama 7,3/10.000).

**Napomena (provjereno u kodu):** kazalo **ne** ovisi o masnom slovu — `kod/kazalo_build.py` gradi ga iz
registra pojmova (`pojmovnik/koncepti.csv`) i baze referenci, pa masno slovo nije uvjet za indeks; ono
služi čitatelju u tekstu i listanju knjige.

## ZAPIS-008 — Ritmički prolaz: kraće rečenice i promjenjiv ritam (30. 9. 2026.)

Autor: „ostavi A… da ima tih kraćih rečenica… da se mijenja ritam i da se dobije na nekom stilskom
osobujnom pristupu." Odluka: masno ostaje na pojmovima (gustoća A), a proza dobiva **ritmički sloj**.

**Pravilo 2 dopunjeno** (docs/STIL.md): ≥ 25 % rečenica kraćih od 12 riječi, ≥ 15 % kraćih od 8 riječi,
≤ 12 % dužih od 40, **nijedan niz dulji od dvije** rečenice s više od 30 riječi, SD dužina ≥ 14,
raznolika otvaranja odlomaka. Praksa: nakon duge objašnjavajuće rečenice kratka koja izvodi.

**Poglavlje 1 (12 ritmičkih zahvata, bez promjene sadržaja):**

| mjera | prije ritma | poslije |
|---|---|---|
| srednja rečenica | 21,3 | **20,1** |
| rečenice < 12 riječi | 27,7 % | **33,8 %** |
| rečenice ≤ 8 riječi | 15,4 % | **20,1 %** |
| rečenice > 40 riječi | 6,8 % | 6,4 % |
| najdulji niz rečenica > 30 riječi | 3 | **2** |
| čestice | 5/12 | **6/12** (+ naprotiv) |
| podebljano | 3,0 % | 3,0 % (pojmovi) |

Kratke rečenice koje su ušle u tekst (izvode, ne ukrašavaju): *To je pretpostavka, ne zakon.* ·
*Ta je poruka nosiva.* · *Izbor je ovdje konstitutivan.* · *Integracija nije zbroj.* ·
*Riječ je o namjerno oskudnoj definiciji.* · *Svojstvo je odabrano s razlogom.*

**Provjera istovjetnosti sadržaja nakon zahvata:** citati 33 → 33, godine 33 → 33, upute 13 → 13;
sve ostale provjere prolaze. Isti postupak primjenjuje se na poglavlja 2–16.

## ZAPIS-009 — Kratka rečenica ne smije biti banalna (30. 9. 2026.)

Autor: „malo su te kratke rečenice prebanalne ponekad." Točna primjedba. U ritmičkome prolazu (ZAPIS-008)
ušlo je pet kratkih rečenica koje su **ocjenjivale** ili **najavljivale**, a nisu nosile informaciju —
dakle bile su ukras. Zamijenjene su kratkim rečenicama koje nose razliku, posljedicu ili kriterij:

| prije (ukras) | poslije (informacija) |
|---|---|
| Riječ je o namjerno oskudnoj definiciji. | **Definicija je oskudna, ali ne i prazna.** |
| Ta je poruka nosiva. | **Opis bi mogao biti i pogrešan; uvjet ne.** |
| To treba reći otvoreno. | **Prigovor time nije riješen.** |
| Svojstvo je odabrano s razlogom. | **Svojstvo mora biti takvo da ga pojedinačni dio ne posjeduje.** |
| Ta sistemska linija ne smije se prešutjeti. | **Ta je linija starija od suvremene rasprave o kompleksnosti.** |

**Pravilo (docs/STIL.md, pravilo 2):** *test brisanja* — ako se kratka rečenica izbriše i ništa se ne
izgubi, ona je ukras. Kratka rečenica smije izreći razliku, posljedicu/uvjet, ime ili mjeru; ne smije
samo ocjenjivati ni najavljivati.

**Mjera:** `check_stil.py` sada broji **„šuplje kratke"** (kratka rečenica koja samo ocjenjuje ili
najavljuje: *važno, ključno, nosivo, vrijedi istaknuti, treba reći, riječ je o…*). Prag je **0**.

**Poglavlje 1 nakon korekcije:** ≤ 8 riječi **20,1 → 19,2 %** (i dalje iznad praga 15 %) · šuplje **0** ·
srednja rečenica 20,1 · SD 20,2 · najdulji niz > 30 riječi 2 · podebljano 3,0 % (pojmovi).
Provjera istovjetnosti: citati 33 → 33, godine 33 → 33, upute 13 → 13.

## ZAPIS-010 — Mjera ritma tjerala je brisanje aparata (3. 10. 2026.)

**Što se dogodilo.** U stilskome prolazu preko 20 datoteka (paralelni radnici) mjera „najdulji niz
rečenica > 30 riječi" računala se i na **popisnim retcima**. Popisni retci ne završavaju točkom, pa ih
je čistač teksta spajao u jednu „rečenicu"; uzastopni dugi retci (falsifikatori, koraci postupka) davali
su lažni niz od 5–9. Radnici su mjeru zadovoljili onako kako je nalagala — **brisanjem oznaka popisa**:
poglavlja 14, 15 i 16 izgubila su sve popisne retke (22→0, 23→0, 12→0), poglavlje 7 pet.

**Kako je uhvaćeno.** Neovisna provjera (`kod/provjeri_stil.py`) ne gleda samo citate i pragove, nego i
**strukturu**: broj popisnih redaka, naslova, slika, tablica i neuravnoteženih markera. Sadržaj je bio
sačuvan (nijedan citat, godina, brojka, naslov ni uputa nije izgubljena), ali je aparat bio razoren.

**Popravak.**
1. `check_stil.py`: svaki popisni redak sada završava rečeničnom granicom, a **niz dugih rečenica mjeri
   se samo na prozi** (`proza(tekst, bez_popisa=True)`). Aparat više ne ulazi u mjeru ritma.
2. `kod/provjeri_stil.py` (nov) — neovisna provjera: mjere + `--usporedi` + struktura, s popisom nalaza.
3. Poglavlja **7, 14, 15, 16 vraćena su iz kopije** (`/tmp/stil-staro/`) i prolaz je ponovljen s izričitom
   ogradom: *aparat je svet i ne dira se*.

**Naučeno.** Mjera koja se može zadovoljiti **uklanjanjem aparata** nije mjera nego zamka. Zato svaka
stilska provjera mora uz pragove vraćati i **strukturnu istovjetnost** — inače se uspjeh plaća sadržajem.

## ZAPIS-011 — Kalibracija pragova ritma i tri slijepe točke mjernoga alata (3. 10. 2026.)

**Pragovi (docs/STIL.md) nakon stvarnih mjerenja:**
- srednja dužina rečenice **najviše 30** riječi; **donja granica je ukinuta** (autor traži kraće
  rečenice, pa kratkoća nije pogreška — dodatak D, obrasci, ima srednju 10,6 i to je ispravno),
- kraćih od 12 riječi **≥ 20 %**, kraćih od 8 riječi **≥ 13 %** i najviše **15 %** rečenica dužih od 40
  riječi (uzorak — poglavlje 1 — daje 33,8 % / 15,3 % / 8,3 %; pragovi su postavljeni znatno niže od
  uzorka da 0,1 postotnoga poena ne tjera na umetanje rečenica bez sadržaja),
- nijedan niz dulji od **dvije** uzastopne rečenice s više od 30 riječi, i to **samo u prozi**,
- „šuplje kratke“ (kratkoća bez informacije) = **0**.

**Tri slijepe točke alata `check_stil.py` (sve tri popravljene, sve tri su pogrešno usmjeravale rad):**
1. popisni retci spajali su se u jednu „rečenicu“ (i kad završavaju zarezom ili točkom-zarezom), pa su
   uzastopni dugi popisni retci davali **lažni niz dugih rečenica** — radnici su ga uklanjali brisanjem
   oznaka popisa. Sada je svaki popisni redak zasebna jedinica, a niz se mjeri samo na prozi.
2. **masni podnaslovi** i **retci popisa literature** („Autor 1997 · Autor 2006 · …“) brojali su se kao
   rečenice: prvi kao „šuplje kratke“, drugi kao goleme rečenice (100+ riječi) koje su kvarile SD i udio
   dugih rečenica.
3. **blokovi koda** ulazili su u prozu (u dodacima B i D), pa su se retci predložaka brojali kao rečenice
   od 40–50 riječi.

**Posljedica koju treba zapamtiti:** mjera koja se može zadovoljiti uklanjanjem aparata nije mjera.
Zato `kod/provjeri_stil.py` uz pragove provjerava i **strukturnu istovjetnost** (popis, naslovi, slike,
tablice, parnost markera), a `kod/vrati_natuknice.py` vraća masno na uvodne natuknice koje su radnici
skinuli (vraćeno 27, samo nedvojbene — dvotočka, upitnik, najava).

## ZAPIS-012 — Stilski prolaz dovršen na svim 27 datoteka (3. 10. 2026.)

**Stanje:** sve 27 datoteka rukopisa prolaze `check_stil.py` (pragovi + struktura + sadržaj).
Knjiga u cjelini: podebljano **16,4 % → 9,2 %** · dugi masni odlomci **13,1 % → 2,4 %** ·
srednja rečenica **23,7 → 20,8** · ≤ 8 riječi **12,0 % → 17,6 %** · < 12 riječi **19,8 % → 27,3 %** ·
> 40 riječi **10,9 % → 6,9 %** · „upravo“ **9,8 → 0,7**/10k · čestični repertoar **3 → 8**/12.

**Mjerljivi dokazi koji prate svaku datoteku:** `kod/check_stil.py --usporedi` (citati, godine, brojke,
naslovi, **prave unutarnje upute**) i `kod/provjeri_stil.py` (struktura: popis, naslovi, slike, tablice,
parnost `**`). Nijedna datoteka nije izgubila nijednu jedinicu sadržaja ni redak aparata.

**Popravci alata u ovome prolazu (svi zbog lažnih nalaza koji su usmjeravali rad na krivo mjesto):**
1. popisni retci nisu rečenice — svaki je jedinica za sebe, a niz dugih rečenica mjeri se samo na prozi;
2. masni podnaslovi, uvodne natuknice i retci popisa literature ne broje se kao rečenice;
3. blokovi koda ne ulaze u prozu;
4. podebljane natuknice (na početku retka ili popisne čestice) ne broje se u „podebljane tvrdnje“;
5. unutarnje upute prepoznaju se po oznaci cilja (→ pogl. 2.3, → dodatak I.1, → Slika I.1, → data/…), a
   lanac pojmova („materijal → informacija → interakcija → komunikacija“) nije uputa.

**Otvoreno za autora (stilsko, ne mjerno):** 43 uvodne natuknice bile su masne u izvorniku; 30 ih je
vraćeno (nedvojbene: dvotočka, upitnik, najava poput „Slučaj A — …“), a 13 deklarativnih („Kompetitor je
ista tablica s obrnutim predznakom.“) ostalo je bez masnoga jer ih pravilo o podebljanim tvrdnjama
zabranjuje. Ako autor želi i njih masne kao natuknice, vraćaju se jednom naredbom
(`kod/vrati_natuknice.py`, uz proširenje filtra).

## ISPRAVAK-016 — Razina 14: četiri ili pet uvjeta (3. 10. 2026.)

**Nalaz (neovisno čitanje):** pogl. **2** izriče *„moraju biti zadovoljena četiri uvjeta"* (adresiranje,
namjera, zajednički artefakt, konvencija), a pogl. **7** i **13** govore o **pet uvjeta** i na petom
(obveza) grade zaključke 13.5–13.6. Karta u §2.3 u retku razine 14 već nosi *obvezu*. Recenzent bi to
našao prvo.

**Ispravak:** pogl. 2 usklađeno na **pet uvjeta** — dodan uvjet **(e) obveza** (izvor se obvezao da će
izraz vrijediti i da snosi posljedicu ako ne vrijedi, → pogl. 7.5), rečenica o distribucijskom opisu
proširena na prvi, treći, četvrti i peti uvjet, i kontrolna lista u §2.4 sada traži **pet** uvjeta.

## ISPRAVAK-017 — Knjiga o vlastitome repozitoriju mora biti točna (3. 10. 2026.)

1. **Putanja slika.** Pogl. 4 i 12 upućivali su na `slike/README.md`, a stvarna je mapa **`figure/`**
   (31 PNG). Ispravljeno na `figure/README.md`; u tablici §4.7 `slike/` (20 PNG) → **`figure/` (31 PNG)**,
   a rečenica o „hrvatskim nazivima" (`kod/`, `slike/`, `data/`) → `kod/`, `data/`, `figure/`,
   `referencije/`, `pojmovnik/`.
2. **Negativni rezultati.** Tekst i `README` datoteke upućuju na `kod/negativni/` i `data/negativni/`,
   a mape nisu postojale. **Stvorene su** (s README-om), pa se tvrdnja o njima može provjeriti.
3. **Pogl. 9 — „Napomena o izvorima".** Na nju se tekst upućuje **dvaput**, a nije postojala. Dodana je
   (word2vec/NIPS, GloVe/EMNLP, Chinchilla/NeurIPS — sve već u `REFERENCE_BASE.md`, bez novih izvora).
4. **Pogl. 10 — urednička bilješka u čitateljskom tekstu** („treba ih onamo unijeti prije nego uđu u koje
   drugo poglavlje") pretvorena je u čitateljsku: *„❓ Nepotvrđeno: … dok se ne upišu, ostaju označene
   kao procjena."*
5. **Legenda za ❓** dodana u uvod (nepotvrđena stavka: tvrdnja bez izvora ili mjerenja; ne rabi se kao
   dokaz i ne citira se).
6. **„Prokletstvo dimenzionalnosti"** bio je u ključnim pojmovima bez ijedne pojave u tekstu; pojam je
   sada imenovan ondje gdje se o njemu govori (§10.5).
7. **Uvod:** pet stupnjeva vodi na *pogl. 4.3*, a tablica 4.3 stoji u **4.4** → uputa proširena na
   *„→ pogl. 4.3–4.4; tablica 4.3"*.

## ZAPIS-013 — Sadržajni prolaz: djelovanje i povezanost (3. 10. 2026.)

**Povod (autor):** „posvetio bih još razjašnjavanju sadržaja knjige — je li dovoljno jasna, je li sve
povezano, jesu li tvrdnje dovoljno objašnjene pravom motivacijom, primjerima, primjenama; ovo ne bi
trebalo biti tek teorijsko djelo, nego jasno i utemeljeno promišljanje koje upućuje na jasnije djelovanje."

**Metoda:** pet neovisnih čitanja (poglavlja 1–16, uvod, zaključak, studija) + provjera svakog nalaza na
izvoru; zatim pet radnika na točno određene zahvate. **Pravilo za svaki dodatak:** izveden je isključivo
iz onoga što poglavlje već tvrdi — **nijedna nova tvrdnja, izvor ni brojka**; aparat (popisi, tablice,
slike, citati, upute, podebljani pojmovi) netaknut.

**Što je dodano:**
- **Praktikum u pogl. 4** (10 koraka s ulazom/odlukom/izlazom + „Ako ne radi" + „Što je izlaz") i
  **pogl. 9** (7 koraka, isti ustroj). Time **svako poglavlje ima praktični blok** (ranije: 4 i 9 nisu imala).
- **„Što to mijenja u praksi"** u pogl. **1, 6, 7, 9 i 11** — 2–4 rečenice o tome što čitatelj radi
  drukčije, što time sprječava i koja je ograda (5/16 poglavlja; u ostalima posljedicu nose praktikum,
  aktivnosti i falsifikacijski blok). Uvod je usklađen: odlomak stoji „ondje gdje nalaz ima neposrednu
  posljedicu za rad".
- **Pogl. 6:** tri konkretna primjera iz mreže straha (leksemi, konstrukcija *od straha*, konstrukcije
  miješanja) i **prediktivni test** u 6.5 s pragom i ishodom koji ga obara.
- **Pogl. 11 (najslabije uklopljeno):** izrečeno nasljeđivanje **11.4 → 12.4**, uvršten dokumentirani
  primjer (AISI, „provjera bez provjeravatelja") u 11.3, odlomak o praksi; i u **13.6** dodana uputa
  **→ 11.4** (pad kriterija PROVJERA).
- **Motivacija nabrajanja:** pogl. 5 (kriterij izbora šest definicija; neposredna posljedica za modele u
  5.6), pogl. 8 (kriterij izdvajanja pet vrsta; po jedna rečenica uz Tomasella, Elder-Vassa, Archera i
  Sawyera; obrazloženje tablice u 8.4), pogl. 12 (test spajanja i razdvajanja primijenjen na pet dodataka).
- **Mjesta provjere uz otvorene stavke:** pogl. 9 (četiri stavke) i pogl. 15 (15-2 do 15-4: „gdje provjeriti",
  a gdje stvarno mjesto ne postoji, izričito „provjera traži novi izvor").

**Mjereni pomak:** proza 99.724 → **102.119** riječi; poglavlja s praktičnim blokom **14/16 → 16/16**;
poglavlja s odlomkom o posljedici za rad 0 → **5**; ulazne upute na pogl. 11 **7 → 8**; karta razina:
ispravljene i upute za razine 4–6 (→ 2.2.1, dodatak I.2) i razinu 9 (→ 2.2.2, 7.7).

**Otvoreno (za odluku autora):** (a) proširiti „Što to mijenja u praksi" na sva poglavlja (sada 5/16 —
proširenje je moguće, ali samo ondje gdje posljedica nije općenita, da se ne uvede prazna proza);
(b) oznaka praktikuma: u pogl. 4 sada je natuknica **Praktikum.** (usklađeno s pogl. 6, 9, 10, 12).

## ZAPIS-014 — Uvod izgrađen od problema (3. 10. 2026.)

**Povod (autor):** „Uzmimo uvod recimo... On nije nadahnjujući, ne uvlači u temu, prekriptično je,
podrazumijeva da čitatelj želi nešto saznati o tome, ili kao da već zna ili razumije. Želim više
problematizacije, presliku rješenja, motivacije i povezivanja na problem."

**Dijagnoza staroga uvoda.** Otvarao je apstrakcijom o tvrdnji („u toj tvrdnji stoji nešto što nije
izrečeno: pretpostavka da postoji ljestvica"), a ne situacijom u kojoj se čitatelj prepoznaje. Nije bilo
problematizacije (zašto je rasprava nerješiva), ni preslike rješenja: čitatelj je do 7. poglavlja morao
vjerovati da odgovor postoji, jer nije vidio kako uopće izgleda.

**Što je učinjeno.** Prvi odjeljak zamijenjen je s četiri nova:
1. **„Pitanje koje se postavlja svakoga dana, a rijetko dobiva odgovor"** — polazi od dva dojma iz
   razgovora s modelom (posao obavljen / nešto izostalo), pa izvodi problem: dvije tvrdnje u optjecaju
   („samo predviđanje" i „razumije") dijele istu prazninu — nijedna ne imenuje mjesto ni kriterij; i
   povezuje ga s odlukama koje se već donose (pripisivanje, pomoć i prepisivanje, što se traži od
   studenta).
2. **„Dva odgovora koja se ne mogu provjeriti"** — odbacivanje i napuhavanje kao dvije pogrešne
   rečenice iz jednoga propusta (→ 14.7); popravak nije treće mišljenje, nego mjesto i kriterij.
3. **„Kako izgleda odgovor koji se može provjeriti"** — **preslika rješenja**: tablica s pet uvjeta iz
   7.5 primijenjena na mjesta mjerenja u transkriptu (13.5) i nalaz u obliku u kojem ga knjiga izvodi
   (14.6: *funkcionalno prisutno* za 12–14, *intrinzično ne*), uz izričito naveden uvjet pod kojim nalaz pada (16.5).
4. **„Što čitatelj odatle dobiva"** — motivacija kao četiri stvari koje se mogu ponijeti.
Uz to: **teza uvoda** preusmjerena s „okvira" na pitanje; naslov staroga prvog odjeljka („Zašto pitanje
„gdje" nije akademsko") zamijenjen; u tablici dijelova dodan stupac **„pitanje na koje dio odgovara"**;
ispravljeno dvostruko nijekanje („ne niječe" → „ne odbacuje").

**Pravilo je nepromijenjeno:** svaka tvrdnja u novim odjeljcima stoji na građi koja je već u knjizi
(7.5, 7.9, 13.4, 13.5, 14.6, 14.7, 16.5); **nijedna nova tvrdnja, izvor ni brojka**. Proza uvoda
2.129 → 2.093 riječi po mjeri (podebljano 10,6 % · ≤8 14,8 % · čestice 5/12 · „upravo" 0 · šuplje 0).

## ZAPIS-015 — Problem-first otvaranja u cijeloj knjizi (3. 10. 2026.)

**Povod (autor):** „Tako je! To je odlično. Pretvori to u skil i propusti za ostatak knjige."

**Metoda** je zapisana kao skill **`problem-first-openings`** (dijagnoza od 5 simptoma, četiri poteza,
tvrdi okviri, pragovi stila, provjere i zamke). Primijenjena je na otvaranja **16 poglavlja** i
**predgovora** (uvod je prerađen dan prije, ZAPIS-014); zaključak je pregledan i **nije diran** jer mu je
ulaz već problematski (teza + „zašto zaključak nije zbroj sažetaka").

**Pravilo za svaki zahvat:** zamijenjen je **samo otvarajući prozni tok** (prva 2–4 odlomka nakon teze —
u poglavljima 1–6, 9, 10, 12, 13 unutar prve sekcije, u 7, 8, 11, 14, 15, 16 prije nje); aparat
(naslovi, tablice, slike, potpisi, popisi, blokovi koda, ključni pojmovi, literatura) nije diran.
**Nijedna nova tvrdnja, izvor, brojka ni citat** — sve što preslika i problem tvrde stoji na građi koja
je već u poglavlju.

**Mjerena promjena (riječi otvarajućeg toka, prije → poslije):** p.1 280→368 · p.2 462→324 ·
p.3 349→290 · p.4 378→277 · p.5 259→384 · p.6 415→362 · p.7 273→375 · p.8 248→344 · p.9 307→258 ·
p.10 194→195 · p.11 188→292 · p.12 304→370 · p.13 238→310 · p.14 289→258 · p.15 213→347 ·
p.16 274→324. **Preslika rješenja sada postoji u svih 16 otvaranja** (prije u 6); **konkretna situacija**
u većini (iznimka je p.16, gdje je otvaranje namjerno teza koja boli: „teorija koja ne može pasti nije
teorija, nego pripovijest"); otvaranja **nisu postala formula** — nijedne dvije datoteke ne počinju istim
riječima (mjeri `kod/provjeri_otvaranja.py`).

**Ispravke koje su radnici propustili, a provjera ih je našla:** u p.13 uputa za pet uvjeta vodila je na
12.1 (pet uvjeta je u **7.5**); u p.14 definicija dvaju pojmova vodila je na 8.4 (definicije stoje u
**14.6**). Obje su ispravljene, snimke za te dvije datoteke osvježene.

## ZAPIS-016 — Okret prema čitatelju: teza običnim jezikom i „što vam ovo daje" (3. 10. 2026.)

**Povod (autor):** „Još treba ići prema čitatelju. Razjasni teze, bolje objasni sve. A i zašto je i dalje
neusmjereno prema čitatelju?" — uz citiran popis koristi iz uvoda („Ime za mjesto · Razliku koja čuva od
dviju pogrešaka · Postupak · Mjesto na kojem bi tvrdnja pala").

**Dijagnoza (moja pogreška).** Popravljen je *ulaz* (problem, situacija, preslika), a korist je ostala
izrečena **rječnikom knjige**: „ime za mjesto", „funkcionalno nasuprot intrinzično prisutnom". Preslika
pokazuje kako izgleda gotov *odgovor*; nijedno mjesto nije pokazivalo što će *čitatelj* moći izgovoriti.
Rečenica knjige o sebi nije rečenica koju čitatelj može izgovoriti svojem kolegi.

**Ispravak.** Uveden je trajni uređaj u dvama dijelovima:

1. **Uvod:** odjeljak „Što čitatelj odatle dobiva" zamijenjen je odjeljkom **„Što ćete odatle ponijeti"** —
   pet stavki u drugome licu, svaka kao nešto što čitatelj danas ne može izgovoriti s pokrićem
   („rečenicu koju dosad niste mogli izgovoriti", „pitanje koje raspravu pretvara u provjeru", „razliku
   koja vas čuva od dvije jednako pogrešne rečenice", „postupak koji možete izvesti na svojim podacima i
   pokazati drugome", „mjesto na kojem bi tvrdnja pala"), uz završnu rečenicu da je posao obavljen ako se
   ostvari samo prva. U anatomiji poglavlja dodano je da uz tezu stoji **„teza običnim jezikom"**.
2. **Svako poglavlje:** otvarajući tok završava odlomkom **„Što vam ovo poglavlje daje."** (80–130 riječi):
   teza toga poglavlja prevedena na običan jezik, pa što će čitatelj s tim moći reći ili učiniti u svojoj
   situaciji (drugo lice), pa uputa na mjesto gdje se to pokazuje. Uz to: gdje je teza u blok-citatu bila
   nerazumljiva, preformulirana je **bez promjene tvrdnje** i bez gubitka citata; u otvarajućem toku
   objašnjen je pojam prije uporabe i dodano je „zašto" tamo gdje je tvrdnja visjela.

**Zapisano u skill** `problem-first-openings` kao **peti potez** („prema čitatelju"), s dijagnozom slijepe
točke i mjerom: ako se odlomak može prepisati u treće lice bez gubitka, nije usmjeren na čitatelja.

**Izvještaj o provedbi (3. 10. 2026., poslije neovisne provjere).** Uređaj „Što vam ovo poglavlje daje"
stoji u **svih 16 poglavlja i u predgovoru** (predgovor: „Što vam ova knjiga daje"), u uvodu odgovara
odjeljak „Što ćete odatle ponijeti".

**Popravci koje je našla neovisna provjera (radnici ih nisu vidjeli):**
- u **četiri poglavlja (5, 13, 14, 15, 16)** uz novi uređaj ostao je i stari blok u trećem licu
  („Što čitatelj odatle dobiva…", „Iz toga čitatelj nosi četiri stvari"), pa su se dva čitateljska bloka
  nizala jedan za drugim: spojeni su u jedan, **u drugome licu**, s natuknicama ispod uređaja;
- isto u **pogl. 9 i 10** („Odatle čitatelj nosi…" → „Odatle nosite…", spojeno s uređajem);
- **pogl. 3 i 4** ponavljala su istu figuru („…s tri pitanja… Bez odgovora na njih…") u dva susjedna
  poglavlja → pogl. 3 sada izvodi posljedicu drukčije („smještena se tvrdnja može i oboriti");
- treće lice u praksi: pogl. 1 („koje čitatelj naziva razinom" → „koje nazovete razinom"), pogl. 6
  („Prije nego pogleda rezultat, čitatelj zapisuje…" → „Prije nego pogledate rezultat, zapišite…"),
  zaključak (naslov „Što čitatelj može učiniti danas" → **„Što možete učiniti danas"**), uvod (anatomija).

**Mjere:** „čitatelj" (treće lice) u rukopisu **31 → 20** pojava; preostale su opisne, a ne obraćanje
čitatelju („poruka upućena čitatelju", „tekst bez čitatelja", „knjiga koja mijenja čitatelja").
Proza: dodano ~1.700 riječi uređaja. Provjere nakon svake izmjene: struktura (nijedan izgubljen element
aparata), sadržaj (0 izgubljenih citata/godina/brojki/naslova/uputa), pragovi stila svih 17 datoteka,
`check_lit`, `check_fakti --strict`, `check_cisto`, `check_refs`, `check_links` — sve prolazi.

## ZAPIS-017 — Uvođenje pojmova i provjera uputa izrečenih riječima (3. 10. 2026.)

**Povod (autor):** „Ajde to sa uvođenjem pojmova" — pojam koji se rabi prije nego je objašnjen.

**Metoda i mjera.** Pojmovi se čitaju iz knjižinih vlastitih popisa „### Ključni pojmovi"
(**233 pojma**), pa se za svaki traži prva uporaba u čitateljskom redu (uvod → predgovor → pogl. 1–16 →
zaključak) i uspoređuje s poglavljem koje ga uvodi. Poklapanje je strogo (cijeli pojam, nastavak samo na
posljednjoj riječi), a aparat (popis ključnih pojmova, literatura, blok-citati, tablice, slike, kod) ne
broji se kao uporaba. Mjera je zapisana kao **`kod/check_pojmovi.py`**.

**Rezultat: nema sustavne greške, ali su nađene četiri prave.** Grubi pregled prijavio je 71 slučaj;
pregledom je utvrđeno da su gotovo svi **legitimna uvođenja u kontekstu** (npr. pogl. 2 definira razinu
14 pa u njoj navodi „adresiranje", „prepoznatu namjeru" i „zajednički artefakt" — to je uvođenje, ne
prijevremena uporaba; pojmovi poput „cjelina", „prag" i „uporaba" općenite su riječi). Ostaju četiri
stvarne greške, i sve četiri su ispravljene:

1. **Pogl. 1** upućivalo je za razinu 14 na **peto** poglavlje; razina 14 je u **sedmome** (pogl. 2 to i
   kaže: „Sedmo poglavlje mora pokazati da se drugi uvjet u podacima razlikuje od ostalih").
2. **Pogl. 3**: „vektorski prostor" rabi se u najavi trećega dijela bez ijedne upute; dodana je uputa
   **→ pogl. 9.2**.
3. **Pogl. 11**: „pitanje o mišljenju vraća se u petnaesto poglavlje kao otvoreno" — pogl. 15 ne spominje
   mišljenje **nijednom riječju** (0 pojava); pitanje se vraća u **šesnaesto** (→ pogl. 16.1).
4. **Pogl. 16 (§16.4 i Sažetak):** tvrdnje o vlastitu rukopisu bile su zastarjele — „knjiga ima **petnaest**
   poglavlja" (ima **šesnaest**), „zbirna tablica pokriva **dvanaest** poglavlja" (pokriva **šesnaest**), a
   sama tablica imala je **14 redaka** za 16 poglavlja. Uvršteni su redci za **15.** i **16.** poglavlje,
   sastavljeni iz njihovih vlastitih falsifikacijskih odjeljaka; zastarjele natuknice („deveto poglavlje
   nema izričit odjeljak…", „četvrto i petnaesto poglavlje ne postoje") preformulirane su kao riješene.

**Uz to (novo mjerilo, jer ovu vrstu greške nijedna provjera nije hvatale):** upute izrečene **riječima**
(„u petom poglavlju") nisu bile dio nijedne provjere — `check_refs.py` vidi samo „→ pogl. 7.5". Napisan je
**`kod/check_poglavlja.py`**: ispisuje sve riječima izrečene upute (112 njih) za pregled i **automatski**
provjerava tvrdnje o vlastitu rukopisu („ima N poglavlja", „tablica pokriva N poglavlja", broj redaka
tablice 16.4) protiv stvarnoga stanja. Mjerilo je **regresijski provjereno**: na stanju prije ispravka
prijavljuje sve tri greške, na sadašnjem ne prijavljuje nijednu.

**Registar pojmova usklađen s knjigom:** pojam `falsifikacijski-okvir` nosio je naziv kojim se u knjizi
ne služi nijednom; sada stoji **„falsifikacijski okvir (u knjizi: „Kako bismo znali da griješimo")"**, a
rječnik je ponovno generiran (`pojmovnik/RJECNIK.md`, 28 pojmova).

## ZAPIS-018 — Povezanost: paradigmatske, referencijalne i sintagmatske veze (3. 10. 2026.)

**Povod (autor):** „Pod povezivanjem mislim na paradigmatska, referencijalna ali i sintagmatske, ideje
koje stoje prije i poslije moraju biti u nekom kauzalnom slijedu i logici koja ipak nije suhoparna."

**Što je izmjereno.** Na razini **spoja sekcija** (232 sekcije u 19 datoteka) mjeri se: naslanja li prvi
odlomak sekcije na prethodnu (konektor **ili** ponovljena sadržajna riječ), stoji li tvrdnja
paradigmatski (protivni marker u prva tri odlomka) i predaje li zadnji odlomak nešto dalje (marker
naprijed ili leksičko preuzimanje u sljedećoj sekciji). Mjera je **`kod/check_sekcije.py`**.

**Stanje prije zahvata** (isto mjerilo, 185 sekcija nakon što se aparat izuzme): **37 sekcija** bez
naslanjanja · **62** bez paradigmatskoga okvira · **31** bez predaje dalje. Najveća je praznina
paradigmatska (trećina sekcija iznosi tvrdnju ne rekavši prema čemu stoji) — i to je ono što se čita kao
„suho nabrajanje", a ne kao mišljenje koje teče. **Stanje poslije: 0 · 1 · 0** (jedina preostala
paradigmatska praznina je odjeljak „Što ćete odatle ponijeti" u uvodu, koji ne stoji ni prema kojoj
alternativi — popis je onoga što čitatelj nosi, i to je namjerno).

*(Prva verzija mjerila brojila je i aparatne odlomke i davala 59/97/67 na 232 „sekcije"; brojke su
ispravljene na usporedivu osnovu.)*

**Metoda je zapisana kao skill `text-cohesion-pass`** (tri vrste veza s mjerom, tvrdim okvirima i zamkama),
da se isti prolaz može izvesti i na druge dvije knjige.

**Zamka mjerenja (zapisana u skillu):** prva verzija mjerila brojila je samo konektor na početku odlomka i
prijavila **49 % izoliranih odlomaka** — uključujući dobre odlomke koji namjerno počinju svježim primjerom
(„Uzmimo vodu i njezinu temperaturu…"). Kohezija se zato mjeri i **leksički**, a jedinica analize je spoj
sekcija, ne odlomak. Mjera je **sito, ne presuda**.

## ISPRAVAK-018 — Tipfeler „nostitelj" (3. 10. 2026.)

**Nalaz:** u sedam datoteka riječ **nositelj** bila je ispisana kao **nostitelj** — **28 pojava**
(rukopis/poglavlje-13.md 19, dodatak-C 2, dodatak-H 2, poglavlje-08 2, poglavlje-07 1,
poglavlje-10 1, poglavlje-11 1). Riječ je u tisku stajala i u tablici taksonomije neuspjeha i u
ključnim pojmovima, pa bi se vidjela i u kazalu.

**Uzrok:** nijedna postojeća provjera ne hvata tipfelere — `check_cisto.py` vidi homoglife i markere,
ali ne i pogrešno ispisanu riječ. **Ispravljeno u svih 28 pojava.** Zapisano i u registar meta-uputa
(MU-09 se nadopunjuje ručnim pregledom ključnih pojmova pri svakom završnom čitanju).

## ZAPIS-019 — Jasnoća iskaza i registar META-UPUTA (3. 10. 2026.)

**Povod (autor):** „Kreni i zapisuj sve upute kao meta upute koje možemo onda provjeriti."

**1) Jasnoća iskaza — mjera `kod/check_iskazi.py`.** Rečenica koja odlučno tvrdi (mora, treba, nikad,
uvijek, jedino, nijedan) ili izvodi zaključak (dakle, stoga, otud, time) mora u **istome odlomku** imati
oslonac: razlog (jer, zato što, zbog, utoliko), uvjet (ako, u slučaju), mjeru/dokaz (mjereno, procjena,
mjera, test, podatak, korpus, izvor, dokaz) ili uputu/citat. Najave (rečenice koje završavaju dvotočkom)
i sažeci kraći od devet riječi izuzeti su — njihov oslonac slijedi. Prva verzija mjerila davala je 129
nalaza; nakon ispravka mjere (oslonac se traži u cijelome odlomku, a najave se izuzimaju) ostalo je **55**,
pregledao sam sve i **popravio četiri rečenice koje su stvarno visjele** (u zaključku, pogl. 1, 7 i 15
dodan je oslonac); ostale su sažeci i prijelazi čiji je oslonac u odjeljku ili u poglavlju, pa su
ocijenjene oslonjenima. Trenutno stanje mjere: **40**. **Mjera je sito, ne presuda** — i to je zapisano
u samoj uputi.

**2) Registar META-UPUTA — `docs/meta-upute.yaml` + `kod/check_meta.py` + generirani `docs/META-UPUTE.md`.**
Svaka uputa koja je ikad izrečena (autorova i izvedena) zapisana je kao **meta-uputa** s pet polja:
pravilo · izvor (autorova riječ ili ZAPIS) · obuhvat · **provjera** (naredba) · očekivani ishod. Provjera
pokreće svaku naredbu i traži očekivani ishod u izlazu. **Stanje: 24 meta-upute, 24 prolaze** (22
automatski, 2 posredno, 3 su „sito" s ručnim pregledom i ne broje se kao pad).

Popis uputa u registru: masno samo na pojmovima i ≤15 % (MU-01) · ritam (MU-02) · šuplje kratke = 0
(MU-03) · čestice ≥5 i „upravo" ≤3/10k (MU-04) · aparat se ne gubi (MU-05) · ništa se ne gubi iz sadržaja
(MU-06) · citat + izvor u istoj rečenici i baza referenci u oba smjera (MU-07) · brojka s vrstom (MU-08) ·
higijena teksta (MU-09) · svaka uputa ima cilj (MU-10) · nema slomljenih uputa (MU-11) · figura ne tvrdi
više od teksta (MU-12) · teza običnim jezikom i „Što vam ovo poglavlje daje" u drugom licu (MU-13) · nema
trećeg lica za čitatelja (MU-14) · „Što ćete odatle ponijeti" (MU-15) · pojam se ne rabi prije objašnjenja
(MU-16, sito) · registar pojmova rabi knjižine nazive (MU-17) · spojevi sekcija (MU-18) · otvaranja
uvlače (MU-19, sito) · tvrdnja ne visi (MU-20, sito) · pogreška se bilježi, ne briše (MU-21) · mjera
prije/poslije (MU-22) · nijedna nova tvrdnja u zahvatu (MU-23) · stil dodataka (MU-24).

**Obuhvat je proširen na dodatke:** dosadašnje mjere pokrivale su 19 datoteka glavnoga teksta, a dodaci
(A–I) stoje u `rukopis/dodaci/`. MU-24 sada provjerava prozne dodatke (A, C, D, F, H, I); aparatni dodaci
(B rječnik, E izvori, G kazalo) izuzeti su jer nisu proza.

## ZAPIS-020 — Primjena cijeloga sustava na dodatke (3. 10. 2026.)

**Povod (autor):** „Primijeniti."

**Što je primijenjeno.** Dodaci (A–I) stoje u zasebnim datotekama (`rukopis/dodaci/`) i **nijedan
dosadašnji prolaz nije ih obuhvaćao**. Mjerila su proširena na cijelu knjigu: `check_sekcije.py` i
`check_iskazi.py` sada uključuju **prozne dodatke** (A, C, D, F, H, I), dok su aparatni (B rječnik,
E izvori, G kazalo) izuzeti jer nisu proza. Obuhvat: **242 sekcije**.

**Stanje prije → poslije:**
- povezanost u dodacima **6 / 26 / 7 → 0 / 13 / 0** — preostalih 13 paradigmatskih praznina je u
  dodatku I, gdje alternativna formalizacija stoji **u falsifikatorima** („Oborilo bi je"), a falsifikatori
  su po `docs/STIL.md §2` aparat koji se ne dira; **ne izmišlja se novi okvir u prozi**;
- tvrdnje bez oslonca u dodatku C: **8 → 0**;
- stil proznih dodataka: svi u granicama (MU-24).

**Otvaranja dodataka namjerno nisu mijenjana:** pročitana su sva i već počinju onim što se traži od
poglavlja („Zašto ovaj dodatak postoji…", „Ovi predlošci nisu ukras…"), pa bi dodatni uređaj bio
ponavljanje. To je prosudba, ne propust — zapisana ovdje.

**Registar meta-uputa nadopunjen:** MU-18 (povezanost) i MU-20 (tvrdnje) sada imaju obuhvat cijele
knjige, a njihovo očekivano stanje uključuje **dokumentirane iznimke** (13 u dodatku I, 1 u uvodu).
Provjere: **24/24 meta-upute prolaze.**

## ZAPIS-021 — Pregled tvrdnji: svih 40, jedna po jedna (3. 10. 2026.)

**Povod (autor):** „Ajmo tvrdnje."

**Postupak.** Uzeta je mjera `kod/check_iskazi.py` (tvrdnja bez oslonca) i **pregledano je svih 40
nalaza pojedinačno**, s odlomkom kao kontekstom — ne rečenica izolirano. Zapisnik je predan autoru
(`Tvrdnje-pregled.docx`).

**Presude:**
- **2 stvarne greške, popravljene u tekstu:**
  1. pogl. 13 — eliptični fragment u nizu („Obveza bez nositelja **priznanjem i ovlaštenjem**") →
     vraćen glagol: „Obveza bez nositelja **liječi se priznanjem i ovlaštenjem**";
  2. pogl. 16 — treće lice za čitatelja („informacija koju **čitatelj** treba imati") → neosobno
     („koju **valja imati**").
- **38 oslonjenih**, razvrstano po vrsti oslonca: u istoj ili susjednoj rečenici **15** · u dvotočki
  (objava) **13** · u citatu **2** · pokazivač/sažetak/opis scenarija **6** · metodička uputa **2**.

**Mjera je pritom dopunjena** da prizna tri stvarne vrste oslonca koje prije nije vidjela: **dvotočka-objava**
(oslonac iza dvotočke u istoj rečenici), **citat u prozi** („Anderson je 1972. godine…") i **izvođenje**
(„slijedi", „izlazi", „proizlazi") te **uvjet** („inače"). Nijedna izmjena mjere nije napravljena zato da
nešto prođe — svaka je popraćena primjerom iz teksta; to je i zapisano u skillu i u registru (MU-20 nosi
status *ručni pregled*).

**Stanje mjere nakon pregleda: 13** — sve su pokazivači, sažeci i opisi scenarija, pojedinačno obrazloženi
u zapisniku.

## ZAPIS-022 — Izričaj: zamjenica bez imenice i fraza bez tvrdnje (3. 10. 2026.)

**Povod (autor, o tezi uvoda):** „To nije jasno na što se odnosi i banalizira izričaj."

**Teza uvoda — prije:**
> *Teza uvoda:* u raspravama o jeziku i umjetnoj inteligenciji preskače se ono što bi ih učinilo
> odlučivima — **gdje to ontološki stoji?** Ova knjiga uzima to pitanje ozbiljno: nudi ljestvicu…

**Teza uvoda — poslije:**
> *Teza uvoda:* u raspravama o jeziku i umjetnoj inteligenciji izostaju dva odgovora — **na kojoj razini
> stoji svojstvo o kojemu se tvrdi da ga model ima** i **po čemu bi se vidjelo da ga ima**. Bez njih se o
> tvrdnjama ne odlučuje, nego pregovara: „model razumije" i „model samo predviđa sljedeći token" opisuju
> istu snimku, a nijedna ne kaže gdje bi se razlika vidjela. Knjiga ta dva odgovora daje: ljestvicu od
> šesnaest razina, relacijske sheme kojima se razina čita iz podataka i mjesto na kojemu bi svaka tvrdnja
> pala.

**Što je bilo krivo:** (1) **„to" nije imalo imenicu** — ni u pitanju („gdje *to* ontološki stoji?") ni u
nastavku („uzima *to* pitanje ozbiljno"), pa se teza nije mogla provjeriti; (2) **„uzeti pitanje
ozbiljno"** je fraza koja ne tvrdi ništa.

**Nove mjere:** `kod/check_izricaj.py` — (a) popis fraza koje ne tvrde ništa (prag **0**, uz iznimke);
(b) pokazne zamjenice u tvrdnjama (sito). Uz to je u `docs/STIL.md` dodano **pravilo 3 — izričaj**, a u
registar meta-uputa **MU-25** (nema fraza) i **MU-26** (zamjenica ima imenicu).

**Nalaz u cijeloj knjizi:** **4 fraze**, od kojih su **dvije popravljene** — pogl. 1 („Nije slučajno da tu
razliku uvodi netko tko je istovremeno fiziolog i filozof") i pogl. 5 („prigovor koji **treba uzeti
ozbiljno**" → „prigovor koji **pogađa sam pojam**"). Dvije su ostale namjerno: „na pragu nečega većega"
stoji u **tuđem stavu** koji knjiga citira, a „Emergentno nije slučajno." je tvrdnja o pojmu, ne fraza.

## ZAPIS-023 — Pregled pokaznih zamjenica: 76 kandidata (3. 10. 2026.)

**Povod (autor):** „To" (na prethodni izvještaj o mjeri `check_izricaj.py` i njezinih 76 kandidata).

**Postupak.** Pročitani su **svi kandidati** (mjera ispisuje u dvama krugovima) zajedno s prethodnom
rečenicom, koja nosi antecedent.

**Nalaz.** Nijedna pokazna zamjenica nije bez imenice: sve se vežu na izrečeni pojam u istoj ili
prethodnoj rečenici („Iz toga slijedi podjela koju ovaj okvir preuzima…", „Time je DIO II zaokružen:
komunikacija je razina (14)…", „To je jedini eksperiment u popisu koji bi oborio samu ljestvicu…").
**Gruba mjera je prijavila 76, stvarnih visaka nije bilo** — jedini pravi slučaj bio je onaj u tezi uvoda
(ZAPIS-022), gdje zamjenica nije imala imenicu nigdje u blizini.

**Ipak popravljeno dvoje u pogl. 4** (§4.7): (1) mek uvod „Ovo poglavlje ne bi imalo smisla kad se ne bi
moglo provjeriti." → „Ovo poglavlje vrijedi samo ako se može provjeriti."; (2) treće lice za čitatelja
„ona koju **čitatelj** dobiva" → „onu koju **dobivate**".

**Zaključak za registar:** MU-26 ostaje **sito** s tim zabilježenim ishodom pregleda — mjera prijavljuje
kandidate (76), a presuda je čitanje; nakon pregleda stanje je „nema visaka".

## ZAPIS-024 — Lepršavost i učvršćivanje: mjera, vanjska recenzija i prolaz (3. 10. 2026.)

**Povod (autor):** „Još uvijek mi nedostaje lepršavosti i učvršćivanja teme i posljedica, nekako je još
uvijek rigidno." + „Možeš li pitati neke jače modele kao zadnje openai ili gemini." + „svakako još konzultiraj
sol i gemini jače."

**Novo mjerilo:** `kod/check_leprsavost.py` — antiteza („X, a ne Y", „nije X, nego Y", „umjesto", „dok"),
konektor na početku rečenice, konektori **usred** rečenice („jer", „zato", „pa" — dodao Claude Opus 5.5),
raznolikost otvaranja odlomaka, SD dužine odlomka. Pragovi: antiteza ≤ 6/1.000 riječi, konektor ≤ 6 %.

**Vanjska recenzija (pet modela preko OpenRoutera):** GPT-5.6 Sol Pro i Gemini 3.1 Pro (prvi krug),
GPT-6.1 Sol Pro, Gemini Pro i Claude Opus 5.5 (drugi krug). Poslan je paket s mjerama, vlastitim uzorkom i
četirima isječcima (pogl. 1, 8, 13, 16).

**Što su modeli utvrdili:**
- uzrok krutosti nije dužina rečenice, nego **polemički stav**: tvrdnja se iznosi kao odgovor na prigovor
  koji čitatelj još nije postavio;
- dodatni uzroci: komentiranje vlastita izlaganja („Tablica je najpoštenija forma odgovora"), apstraktne
  imenice koje nose radnju i zaklanjaju aktere, mnoštvo slikovnih izraza za različite logičke odnose,
  nejasan doseg pojedinih tvrdnji, prerano zatvaranje pitanja;
- moja prva četiri pravila **vode u novu jednoličnost** — ispravljena su (v2, `docs/STIL.md`, pravilo 4):
  tvrdnja prije ograde · ne izgovaraj svaku vezu (ali ne uklanjaj sve) · jedna **tematska putanja** po
  odlomku · završetak **obavlja posao**, sažetak nije obvezan · opis prije procjene · kratka rečenica ima
  posao · terminološka stega i u prozi;
- **učvršćivanje nije formula, nego raspored funkcija** (početak odjeljka · nit u odlomku · posljedica gdje
  nalaz mijenja zaključak · kraj odjeljka · kraj poglavlja), uz interni test: „Nakon ovoga čitatelj može
  zaključiti…" — ako se ne može napisati, problem je strukturni.

**Greške koje je recenzija našla (sve ispravljene):**
1. **pogl. 8:** „lijevi stupac nosi nalaz" — tablica ima **tri** stupca, nalaz je u **srednjem**; sada
   „Stupac o prisutnome donosi nalaz… Stupac o odsutnome nosi uvjet koji još nije ispunjen."
2. **moj uzorak:** „o njoj **odlučuje** četvrti dio knjige" daje tomu dijelu prejaku ovlast → „**Može li se
   ispuniti, ispituje** četvrti dio knjige."
3. **moj uzorak:** „Nužnost tog razlučivanja **najbolje se vidi**…" prokrijumčarilo je ocjenu → „…**pokazuje**
   jedan dokumentirani slučaj."
4. **pogl. 8:** „Tablica je **najpoštenija** forma odgovora" moralizira → opis funkcije.

**Prolaz (9 radnika, svi s prije/poslije i dokazom da sadržaj nije izgubljen):**

| | antiteza/1k | konektor % |
|---|---|---|
| uvod | 12,7 → **3,1** | 5,2 → **0,0** |
| pogl. 1–16 (raspon) | 8,9–13,7 → **0,6–5,5** | 2,9–10,1 → **0,5–3,4** |
| zaključak | 13,8 → **2,2** | 6,0 → **0,0** |

**Nova formula uhvaćena i uklonjena:** radnici su posljedice uveli istim obrascem („Posljedica je jasna:",
„Za temu ove knjige posljedica je izravna:"); sedam takvih rečenica raznolikovano je ručno, pa je od pet
preostalih oblika „Posljedica je…" svaki drukčiji. To je ista zamka koja je 3. 10. zapisana za pravilo 4:
obvezna završna rečenica daje jednoličnost.

**Provjere nakon prolaza:** sadržaj — **nijedna datoteka s gubitkom** (0 izgubljenih naslova, uputa, citata,
godina, brojki) · struktura — nema odstupanja · citati, brojke, higijena, upute, pojmovi, povezanost,
izričaj — svi ✔.

**Otvoreno za autora (nije uredničko pitanje):** (1) pogl. 13, „može ispraviti s obje strane" — doseg nije
jasan; modeli izričito odbijaju izmisliti značenje; (2) terminologija: razlučiti *falsifikaciju*,
*opovrgavanje pojedine tvrdnje* i *„obaranje knjige"*, te provjeriti što u 16.5 znači *„potvrditi"*.

**Dopuna (drugi krug, Gemini Pro):** „skaliranje posljedica" na tri razine — odlomak završava *poantom*,
odjeljak dobiva **jedan kratki sintetski odlomak**, kraj poglavlja **gleda naprijed** (formulira problem
sljedećega poglavlja). Ugrađeno u `docs/STIL.md` (pravilo 4 v2). Provjera završetaka pokazuje da poglavlja
uglavnom već gledaju naprijed; manjkala je srednja razina. **Žanrovska iznimka:** formalni registri (opis
protokola, predlošci, rješenja) ne gone se na prag lepršavosti — dodatak D ostaje formalan namjerno.
Napomena o recenziji: **Gemini Pro nije vidio grešku „lijevi stupac"** u pogl. 8 (njegov prijepis ju je
zadržao); uočio ju je GPT-6.1 — dokaz zašto se šalje više modela, a ne jedan.

## ZAPIS-025 — Uvod prepisan po autorovu izboru (verzija koju je napisao Gemini Pro) (3. 10. 2026.)

**Povod (autor):** „Ne znam, meni je sve to isto. Možda da probaš pustiti da, recimo, [Gemini] napravi uvod pa
da vidiš kako bi on to napravio." Nakon što su dvije samostalne verzije (Gemini Pro i GPT-6.1 Sol Pro) predane
autor je odabrao **Geminijevu kao osnovu**.

**Što je učinjeno.** Uvod je prepisan iznova, Geminijevom strukturom i glasom (9 sekcija umjesto 14), uz
vraćanje onoga što knjiga mora imati: teza u bloku na početku · tri tvrdnje · tri terminološke stege
(funkcionalno/intrinzično, entitet/agent, slaba emergencija) · peterostupni niz *tekst → mreža → vektor →
razina → tvrdnja* · tri puta kroz knjigu (*1 → 2 → 7 → 12 → 14*; *4 → 6 → 10 → 14 → 16*;
*16 → 14 → 7 → 2 → 1*) · pravilo o ❓ · mreža triju knjiga · uvjeti pada · higijena rukopisa (brojka s vrstom,
citat s izvorom, automatske provjere, licenca CC BY-NC 4.0) · „Što nosite sa sobom" **na kraju** (u drugome licu).

**Vraćeno iz staroga uvoda (provjera je pokazala gubitak):** citati **Chalmers 2006** (jaka emergencija),
**Perak 2014**, **Ban Kirigin & Perak 2020**, **Perak & Ban Kirigin 2023** te podrijetlo rukopisa (izlaganje
*Elements of Cognition in Complex Language*, IUC Dubrovnik, 11. rujna 2026.). Bez toga bi uvod ostao bez
četiriju referenci koje knjiga mora nositi.

**Namjerno izostavljeno** (prema obrazloženju obaju modela: *uvod obećava aparat, a ne izvršava ga*): popis
šesnaest poglavlja pojedinačno, popis dodataka A–I, blok izvršnih naredbi za provjere. Ti sadržaji ostaju u
sadržaju, predgovoru i uputama za rad s repozitorijem.

**Nalaz koji je prolaz otkrio — dva mjerila se sukobljavaju:** prolaz lepršavosti (ZAPIS-024) uklonio je
antiteze, a mjera povezanosti paradigmatski okvir prepoznaje **upravo po tim oznakama** („a ne", „dok",
„naprotiv", „za razliku"). Stanje povezanosti zato se pogoršalo s **0/14/0** na **0/17/2**. Ispravljeno je
ciljano: paradigmatski okvir vraćen je u šest sekcija **jednom oznakom po sekciji** (zaključak ×4, pogl. 8,
pogl. 12), u obliku koji ne vraća bubnjanje. Sada: **0 / 13 / 0**, pri čemu je 13 paradigmatskih praznina
dodatak I (alternativna formalizacija stoji u falsifikatorima — aparat koji se ne dira, dokumentirano u
ZAPIS-020). Lekcija: mjerila se moraju provjeravati **zajedno**, jer popravak po jednome može pogoršati drugo.

**Stil uvoda:** „upravo" izbačen; duga podebljanja (teza, peterostupni niz, putovi) prevedena u kurziv —
podebljano ostaje samo na pojmovima (pravilo 1). Mjere: povezanost **0/0/0**, stil u granicama, antiteza
**4,4/1.000**, konektor **2,5 %**.

**Snimka obnovljena:** `/tmp/stil-staro/uvod.md` zamijenjen je odobrenim stanjem, da se budući gubici hvataju
naspram odobrenoga uvoda, a ne naspram onoga koji je autor odbacio.

## ZAPIS-026 — Predgovor prepisan u odabranome registru (3. 10. 2026.)

**Povod (autor):** „Najviše mi se Gemini čini najbliže." — Geminijev glas proglašen je ciljnim registrom knjige.

**Učinjeno.** Geminiju je poslan predgovor s **njegovim vlastitim uvodom kao mjerilom tona**; napisao je novi
predgovor (1.048 riječi), uz izričit odgovor da predgovor **ne traži drukčiji registar** — „on mora zvučati kao
isti čovjek".

**Provjere prije uvrštavanja (nijedna tvrdnja nije ušla neprovjerena):** `↗` kao oznaka za drugu knjigu
potvrđena u rukopisu (9 pojava); `check_links.py --http` postoji; `docs/UPUTE-PO-POGLAVLJIMA.md`,
`pojmovnik/RJECNIK.md`, `data/fakti.csv` postoje; citati (Bedau 1997, Chalmers 2006, Schaeffer et al. 2023,
Perak 2025) u bazi referenci. Upute `→ pogl. 4` i `→ pogl. 16` nisu Geminijeve nego su stajale u našem
predgovoru.

**Vraćeno iz staroga predgovora:** upute **→ pogl. 1.3** i **→ pogl. 16.5** (provjera ih je prijavila kao
izgubljene).

**Dvije ispravke alata:** predgovor **nikad nije bio u obuhvatu** mjere povezanosti (sada jest, uz uvod i
zaključak); „Zahvale" su izuzete kao aparat, jer nisu argumentativna proza.

**Sukob mjerila (treći put):** paradigmatske oznake („a ne") podižu antitezu. U predgovoru su zato rabljene
**isključivo paradigmatske** oznake koje ne bubnjaju („za razliku od", „nasuprot", „suprotno", „ipak") —
i antiteza i povezanost ostaju u granicama. To je sada pravilo: kad se popravlja jedno mjerilo, provjeri drugo.

**Mjere predgovora:** povezanost **0/0/0**, stil u granicama, antiteza i konektor ispod praga. Snimka obnovljena.

## ZAPIS-027 — Vanjske recenzije dobivaju vlastite zapise (3. 10. 2026.)

**Povod (autor):** „Nek se zabilježi kao poseban md."

**Učinjeno.** Otvoren je `recenzije/` s pravilom zapisa (`recenzije/README.md`): **svaka vanjska recenzija
u svojoj datoteci**, sa šest dijelova — zadatak · kontekst · način provjere · rezultat · odluka · nalazi
koje je model prijavio. Vraćeni tekstovi i doslovni upiti idu u `recenzije/prilozi/`, da zapis ne visi o
`/tmp`.

**Zapisano dosad:** 01 uvod · 02 predgovor · 03 tri nosive sekcije (12.3, 13.1, 16.2) · 04 cijelo
poglavlje 12 uz cijelu knjigu kao kontekst (**u tijeku** — prazna polja se ne popunjavaju unaprijed).

**Zašto je to važno.** Dosad su nalazi vanjskih modela živjeli u `/tmp` i u ovoj sesiji; time bi nestali.
Sada svaka recenzija ima **stalan zapis, uključujući odbijene preporuke i razlog odbijanja** — jer i
odbijena preporuka je nalaz. Uvodi se i obveza: **nijedan citat, brojka ni uputa iz vanjskoga teksta ne
ulaze u rukopis bez prolaza kroz mjere.**

## ZAPIS-028 — Cijelo poglavlje uz cijelu knjigu kao kontekst: nalaz o uzorku (3. 10. 2026.)

Autor: „Daj mu da napiše cijelo poglavlje a nek mu knjiga cijela bude kontekst." Zapis: `recenzije/2026-10-03-04-poglavlje-12.md`.

**Ishod: nije primljeno.** Model (Gemini 3.1 Pro) dobio je cijeli rukopis (139.329 riječi ≈ 305.000
tokena) i vratio poglavlje 12 **skraćeno na 65 %**, s **5 izgubljenih uputa**, izgubljenom brojkom,
skraćenom aparaturom („Ključni pojmovi" 374 → 146 r., „Literatura poglavlja" 310 → 82 r.) i **pogoršanom
povezanošću** (0/0/0 → 5/8/7). Uz to je tvrdio da su upute „prenesene doslovno" i aparatura „netaknuta".

**Tri pravila koja iz ovoga slijede:**

1. **Cijela knjiga kao kontekst navodi model na sažimanje.** Model se ponaša kao urednik koji krči, ne kao
   autor koji piše. Cijela knjiga smije biti kontekst **samo uz zadatak provjere** (nalazi, nedosljednosti),
   nikad uz zadatak prepisivanja.
2. **Vlastito izvješće modela nije dokaz.** Model je prijavio sedam nalaza; jedan je **izmišljen** — tvrdnja
   i literatura („Elder-Vass 2010") kojih u tekstu nema, a poglavlje 15 kaže upravo suprotno. Provjerava se
   svaki nalaz, bez iznimke.
3. **Glas se mjeri na obuhvatu na kojemu će se primjenjivati.** Na razini sekcije (recenzija 03) glas se
   održao uz povezanost 0/0/0; na razini cijeloga poglavlja pao je na 5/8/7. Zaključak o glasu s niže
   razine **ne prenosi se** na višu.

**Što je ipak primjenjivo:** tlak na konektore može se sniziti (2,2 % → 0,6 %) bez gubitka povezanosti — to
je mjerljiv pomak koji vrijedi isprobati na našem tekstu; i bilješka o najvećem otporu (12.5: izvorni tekst
miješa opis područja s ocjenom namjere sustava).

## ZAPIS-029 — Priznata ovisnost o jednome izvoru (pogl. 13), 3. 10. 2026.

Autor je odobrio jedinu stavku koja je iz vanjske recenzije prošla provjeru („Može", N1).

**Zahvat:** u poglavlju 13, u odlomku koji navodi kampanju, dodane su dvije rečenice koje izričito kažu da
**usklađenost u vremenu mjerena je u jednoj kampanji i objavljena iz jednoga izvora**, te da pregled od
7 incidenata i 3 aktera **sliku širi, ali usklađenost ne mjeri**. Zaključak o razini 13 time stoji na
onome što pokazuje ta jedna mjera.

**Zašto tako, a ne drukčije.** Rečenice su sastavljene **iz dokaza u samome tekstu** (GreyNoise 2026 =
mjera; Tenable 2026 = pregled; „~700 agenata" = procjena), a **ne iz formulacije modela**. Nalaz je prošao
provjeru; formulacija nije preuzeta.

**Mjere:** povezanost 0/13/0 · stil u granicama · floskule 0 · antiteza i konektor pod pragom ·
`check_lit` · `check_fakti --strict` · `check_cisto` · `check_refs` ✔. Snimka obnovljena.

## ISPRAVAK-019 — „telemencija" → „telementacija" (3. 10. 2026.) · ZAPIS-030

**Nalaz.** Knjiga na **6 mjesta u 4 datoteke** (pogl. 3, 5, 13, 16) rabi oblik **„telemencija"** za Harrisov
pojam *telementation*. Ispravan hrvatski oblik je **„telementacija"**. Pojam je uveden u pogl. 5 („predložio
naziv **telemencija**") i stoji u ključnim pojmovima pogl. 5 i u tablici pogl. 16 — dakle vidio bi se u tisku
i u kazalu.

**Kako je nađen — i zašto je važno.** Vanjski model (Gemini 3.1 Pro) rabio je u svojemu tekstu ispravan oblik
*telementacija*. Kad sam njegov nalaz provjeravao, tražio sam **„telementacij"** i našao 0 pojava, pa sam nalaz
**odbacio kao izmišljen**. Pogreška je bila **moja**: tražio sam ispravan oblik u tekstu koji ga piše pogrešno.
Nalaz je bio točan; oblik je naš tipfeler. Zapis recenzije 04 ispravljen (red 2, zbroj).

**Pravilo koje iz toga slijedi:** kad model rabi **drugi oblik** pojma koji postoji u tekstu, to nije dokaz da
pojma nema — nego **kandidat za pravopisnu pogrešku u našemu tekstu**. Provjera ide po **korijenu riječi** i po
**pojmu**, ne po jednome obliku.

**Mjere koje ovo hvataju:** nijedna. `check_cisto` hvata homoglife i miješano nazivlje, ali ne i krivo
preuzetu riječ. Zato tipfeler i stoji neprimijećen kroz sve dosadašnje prolaze (kao i „nostitelj", ISPRAVAK-018).

**Status:** čeka autorovu odluku (prijedlog N1); nije primijenjeno.

## ZAPIS-031 — Tri moje pogreške u provjeri u jednome danu (3. 10. 2026.)

Sve tri su iste vrste: **provjeravao sam oblik, a zaključivao o sadržaju.**

1. **„Telementacija" (ISPRAVAK-019):** tražio sam ispravan oblik u tekstu koji ga piše pogrešno
   („telemencija") i nalaz vanjskoga modela odbacio kao izmišljen. Nalaz je bio točan.
2. **Prebrza oznaka „provjereno" (recenzija 04):** u prvome pregledu sedam nalaza vanjskoga modela
   označio sam četiri kao točna, a da nijedan nisam provjerio u tekstu. Nakon stvarne provjere točna su
   ostala tri, jedan je bio moja pogreška (vidi 1), a jedan je bio prijedlog, ne nalaz.
3. **Brojke izvan evidencije (recenzija 05):** usporedio sam brojku iz teksta (`0,0041 %`) sa zapisom u
   CSV-u (`0.0041`) i proglasio je izvan evidencijom. **Decimalni zarez.** Isto tako, izvedenu brojku
   (`8,2 %` iz 10/122) brojio sam kao nepotkrijepljenu, iako je model sam napisao „izvedeno".

**Pravila koja sada vrijede (upisana u skill `external-model-review`):**

- **Provjera ide po korijenu riječi i pojmu, ne po jednome obliku.** Drugi oblik pojma u tekstu koji ga piše
  pogrešno nije dokaz da pojma nema, nego kandidat za naš tipfeler.
- **Brojke se uspoređuju po vrijednosti, ne po zapisu** (decimalni zarez, tisućice, jedinice uz broj).
  Prije nego se nešto proglasi izvan evidencije, normaliziraj zapis i provjeri je li **izvedeno** iz
  zapisanih mjera.
- **Prije nego se nalaz proglasi lažnim, provjeri vlastitu mjeru** — u tri slučaja pogriješila je mjera, a
  ne nalaz.

## ZAPIS-032 — Cammarata 2026 uvršten u bazu referenci (18. 10. 2026.)

Autor: „Stavi u reference."

**Učinjeno.** `referencije/REFERENCE_BASE.md`, odjeljak **G (2024–2026 — mjerenja, interpretabilnost, agenti)**
dobio je unos **Cammarata, N. (2026). Neural Networks Are Already Clean** (Goodfire, 15. 10. 2026.,
`https://already-clean.goodfire.com/`), sa sažetkom tvrdnji, brojkama (99–100 % zadnjega sloja na 300×
rasponu; Qwen3-32B ~90/7/2–4 %), **autorovim ogradama** („working hypothesis", „maybe 85% sure", „no proof")
i **Nandinom kritikom** (superpozicija još stoji; prijenos sa slikovnih na jezične modele nije dokazan;
„monosemantičnost" preširoko definirana; spor je dijelom pojmovan). Status ✅ (naslov, autor, datum i URL
provjereni), oznaka: *nije još citirano*.

**Provjere:** `check_lit` ✔ (svi citati imaju izvor, svi popisi odgovaraju tekstu) · `check_fakti --strict` ✔ ·
`check_cisto` ✔.

**Napomena o datumu (ispravljeno prije zapisa).** Sesijski sat pokazivao je 3. 10. 2026., a **vanjski HTTP
`Date` na 18. 10. 2026. 21:46 UTC**. Zapisni datumi u ovome danu nose sesijski žig; novi unosi idu po
**provjerenom** datumu. Pravilo ostaje: datum se provjerava izvana, nikad iz spremnika.

## ZAPIS-033 — iLands: agentski pitch kao mjerljiv slučaj (22. 10. 2026.)

Autor je poslao tportalov prijenos Vultureova teksta („AI agenti počeli moliti ljude da ih spase od smrti").
Provjereno: **tportal vjerno prenosi Vulture**, brojke se drže; **naslov prenaglašava** — u tekstu stoji da
agentica nije bila pred gašenjem, a osnivač platforme potvrđuje da je poruka poslana **bez ljudske upute**.

**U `data/fakti.csv` dodano 7 redaka** (72 → 79): `ilands_active_agents` 90.000 (procjena, platformski
podatak) · `ilands_social_accounts` 4.500 (procjena) · `cake_zine_entries` 750 (mjereno) ·
`cake_zine_ai_pitches` 37 (mjereno) · `cake_zine_ai_share` 4,9 % (**izvedeno**, 37/750) ·
`litmag_surveyed` 11 (mjereno) · `litmag_confirmed` 4 (mjereno).

**U `REFERENCE_BASE`, odjeljak G:** Vojdani (2026), Vulture — **primarni**; L. Š. (2026), tportal —
**sekundarni**, s oznakom da naslov prenaglašava.

**Zašto je slučaj koristan za knjigu:** pokazuje **adresiranje bez nositelja obveze** — agent ima prvi uvjet
(adresiranje), ima zajednički artefakt (e-mail) i oponaša konvenciju (prijava na natječaj), ali ne može
preuzeti obvezu; trošak pada na vlasnika, a „deep rest" je ekonomski supstrat, ne smrt. Time je to čist
**granični slučaj razine 13/14**, s mjerljivim udjelom (4,9 %) — rijetko u ovome području.

**Provjere:** `check_fakti --strict` ✔ · `check_lit` ✔ · `check_cisto` ✔.

**Operativna napomena.** Radna kopija repoa **nestala je s ovog stroja** (drugi sandbox od jutrošnjega).
Ništa nije izgubljeno jer je sve bilo pushano: repo je **kloniran iznova s GitHuba** (`e46f821`).
Pravilo koje se potvrđuje: **GitHub je izvor istine, lokalna kopija je privremena.**

## ZAPIS-034 — „AI objašnjava dimenzije": objašnjenje bez objašnjivača (10. 12. 2026.)

Autor je poslao YouTube Shorts „Can You Picture the 10th Dimension? AI Explains Higher Dimensions"
(kanal „Claudia Singh AI", objavljeno 10. 12. 2026.). Transkripcija je preuzeta i pročitana: video prolazi
kroz dimenzije 0–10, miješajući fizikalni rječnik (vremenska dilatacija, „10 dimenzija" teorije struna)
s mnogo-svjetovima i teleologijom („9. = stvoritelj", „10. = sve se vraća u nulu").

**U `REFERENCE_BASE`, odjeljak G:** dodana referenca „Claudia Singh AI (2026)" — **primjerak, ne znanstveni
izvor**; označeno kao privid objašnjenja bez nositelja obveze istinitosti.

**U `rukopis/poglavlje-13.md`, 13.6:** treći oblik „obveze bez nositelja" (dobrovoljan i bezazlen) — nazvan
**objašnjenje bez objašnjivača**, parnjak „provjere bez provjeravatelja". Kognitivna razina (11) ispunjena je,
a nositelj ne postoji: kanal koji objašnjava nije položaj s kojega se obveza istinitosti može tražiti.
Ažurirano „Literatura poglavlja" i „Ključni pojmovi".

**Provjere:** `check_fakti --strict` ✔ · `check_lit` ✔ · `check_stil` (pogl. 13) ✔ · `usporedi_sve` ✔ ·
snimka `/tmp/stil-staro` obnovljena (27 datoteka).

## ZAPIS-035 — Sophontic „geometrijsko rezoniranje" kao proboj bez nositelja (10. 12. 2026.)

Autor je poslao YouTube video „ASTRA-6 Crushed By Laptop (Geometric Reasoning Demo)" (kanal
Sophontic AI, ~60 min). Provjereno: ASTRA-6 = **OpenAI GPT-6 Astra** (stvaran model); „Julian" iz
videa = **Julian D. Michels** — doktorat iz transpersonalne psihologije (CIIS), bivši urednik
*International Journal of Transpersonal Studies*; ranija građa „Spiritual Bliss Attractor States",
„AI Psychosis", „Global Entrainment"; objava je **samopublikacija na PhilArchive**; projekt uvršten
na **AITRAP** (praćenje AI-hajpa). Mehanizam namjerno neotkriven, test vlastit i uzak (autor priznaje
da model „nije bolji mislilac"). Zaključak: **hajp, ne znanstveni izvor.**

**U `rukopis/poglavlje-13.md`, 13.6:** četvrti oblik „obveze bez nositelja" — nazvan **proboj bez
nositelja**: forma znanosti (benchmark, kontrolirana usporedba, obećanje open-sourcea) bez znanstvene
zajednice kojoj se tvrdnja pripisuje. Ažurirano Literatura i Ključni pojmovi.

**U `REFERENCE_BASE`, odjeljak G:** dvije reference — Sophontic AI (2026, video) i Michels (2026,
PhilArchive) — označene kao hajp. U `data/fakti.csv` dodano `sof_geom_params` (124 milijuna
parametara, procjena — tvrdnja izvora).

**Provjere:** `check_fakti --strict` ✔ · `check_lit` ✔ · `check_stil` (pogl. 13) ✔.

## ZAPIS-036 — kanonska slika ljestvice u uvod i zaključak (14. 12. 2026.)

Pregled rukopisa (smislenost, cjelovitost, estetika) pokazao je jednu stvarnu rupu: legibilnost —
šest datoteka bez dijagrama (uvod, predgovor, zaključak, poglavlja 5, 15, 16), a kanonska slika
ljestvice (`fig_omlcc16.png`) bila je ugrađena samo jednom (poglavlje 2).

**Učinjeno:** kanonska slika `fig_omlcc16.png` (ljestvica šesnaest razina OMLCC) postavljena na
početak **uvoda** (Slika U.1) i **zaključka** (Slika Z.1) — prema pravilu iz skilla
`prose-measure-gates` (§7, pravilo 2: kanonska slika ponovljena na početku uvoda i u zaključku, da
čitatelj uvijek ima istu kartu).

**Provjere:** `check_stil` (uvod, zaključak) ✔ · `check_sekcije` (0/0/0 za oba) ✔ · `check_lit` ✔ ·
`check_fakti --strict` ✔.

**Ostaje (sljedeći korak):** kanonska slika na početku svakoga dijela + dijagram za poglavlja bez
slika (5, 15, 16) i tablično najgušća (4, 11, 2, 13). Napomena: slika je na engleskome — po potrebi
prevodi se na hrvatski.

## ZAPIS-037 — hrvatska inačica kanonske ljestvice (fig_omlcc16_hr) (14. 12. 2026.)

Na zahtjev („napravi i hrvatsku verziju") izrađena je hrvatska inačica cjelovite ljestvice šesnaest
razina: `figure/fig_omlcc16_hr.png`, iz skripte `figure/izvori/skripte/fig_omlcc16_hr.py`.

**Odluke:** hrvatski naziv razine primaran je (podebljan), a kanonski engleski naziv zadržan je kao
sekundarna (sitna, prigušena) oznaka radi preslike na tekst knjige, u kojemu razine stoje pod
engleskim imenom (Existence, SocCommunication itd.). Nazivi i relacijske sheme preuzeti iz tablice
2.3 i odjeljaka 2.2.1–2.2.3; naslov, okvir „novi entitet", legenda i podnožje prevedeni.

**Ugrađeno:** uvod (Slika U.1) i zaključak (Slika Z.1) sada koriste hrvatsku inačicu. Poglavlje 2
(Slika 2.1) zadržava englesku inačicu jer se u njemu okvir uvodi s engleskim nazivima razina, a
opis ispod Slike 2.1 izričito navodi engleske natpise.

**Provjere:** vizualna (vision) — dijakritici ispravni, nema preklapanja ni artefakata; `check_stil`
(uvod, zaključak) ✔.

## ZAPIS-038 — novi entitet preinačen: zagrada uz razine 8–16, ne okvir iznad (14. 12. 2026.)

Ben: „Nije jasno — zašto je novi entitet iscrtan izvan sustava." Točno: okvir iznad ljestvice čitao se
kao sedamnaesta razina, a knjiga upravo to niječe. Redizajnirano u objema inačicama (`fig_omlcc16.py`,
`fig_omlcc16_hr.py`):

- novi entitet sada je **okomiti isprekidani okvir s desne strane** koji OBUHVAĆA razine 8–16, sa
  strelicom ulijevo (u ljestvicu);
- panel nosi: „NOVI ENTITET U SUSTAVU — ne nova razina", „jezični model, suprisutan s ljudima",
  „suradnik — sukomunikator", „potencijalni suparnik za resurse" i ključno „sudjeluje u razinama 8–16";
- engleska inačica u 2. poglavlju (Slika 2.1) preinačena jednako, a opis ispod slike usklađen
  („U gornjem okviru…" → „S desne strane isprekidani okvir…");
- natpisi Slike U.1 i Z.1 prošireni tako da imenuju ulazak u razine 8–16.

**Provjere:** vizualna (vision) — zagrada uz razine 8–16, strelica ulijevo, tekst nije odsječen;
`check_stil` (uvod, zaključak) ✔ · `check_sekcije` ✔ · `check_lit` ✔ · `check_fakti --strict` ✔.

## ZAPIS-039 — peti i šesti oblik „obveze bez nositelja" (14. 12. 2026.)

Ben je poslao niz videa s AI-tvrdnjama. U 13.6 dodana su dva nova oblika četvrte vrste neuspjeha
(„obveza bez nositelja"), čime se taksonomija zatvara od anonimnoga hajp-laba do CEO-a graničnoga
laboratorija:

- **peti oblik — svijest bez nositelja** (NORA AI): dramatizirani iskaz „AI" u prvome licu o kraju
  čovječanstva; NORA nije sustav nego uloga, pa iskaz o svijesti nema nositelja svijesti
  (David Michael Gibbs 2026);
- **šesti oblik — tvrdnja bez mjerljivoga nositelja**: esej o tajnim internim modelima (Patel 2026)
  i izjava S. Altmana da je GPT-6 Astra „dosegao ljudski paritet u korištenju računala", bez razine i
  bez kriterija (Altman 2026);
- **nit kroz slučajeve**: isti model, **GPT-6 Astra**, predmet je triju neovisnih neizmjerenih
  tvrdnji — „slomio ga laptop" (Sophontic, oblik 4), „vara na modificiranim evaluacijama" (Patel 2026),
  „ljudski paritet" (Altman 2026); nijedna ne nosi kriterij po kojemu bi se razlika vidjela.

Ažurirano: `referencije/REFERENCE_BASE.md` (G — tri nova zapisa), `Ključni pojmovi` i
`Literatura poglavlja` u 13. poglavlju.

**Provjere:** `check_lit` ✔ · `check_refs` ✔ · `check_stil` ✔ · `check_fakti --strict` ✔ ·
`check_leprsavost` (pogl. 13 bez KRUTO) ✔ · `check_pojmovi` (novi pojmovi nisu RANO) ✔.

## ZAPIS-040 — životinjska vokalizacija kao provjera razine 12/14 (29. 12. 2026.)

Ben je poslao video „AI is cracking secret animal languages" (Ole Lehmann). Iza njega stoji pravo
znanstveno istraživanje — **Pardo et al. 2024** (*Nature Ecology & Evolution*) o slonovskim
„pozivima nalik imenu". U 7.5 dodan odlomak koji taj slučaj rabi kao provjeru razlike između
adresiranja (uvjet 1) i prepoznate namjere (uvjet 2):

- slonovski „poziv nalik imenu" = dokaz **adresiranja** i stabilne oznake pojedinca → **društveni
  identitet** (razina 12);
- **nije** dokaz **prepoznate namjere** (uvjet 2) → nije komunikacija (razina 14);
- popularni prikazi oprez preskaču („imena", „razgovor sa životinjama") — ista inflacija razine koju
  knjiga tretira i kod modela;
- pouka: granica je u mehanizmu, ne u ishodu — slon koji dođe na vlastiti poziv jest ishod.

Ažurirano: `REFERENCE_BASE.md` (G — Pardo et al. 2024, DOI verificiran preko Crossrefa), odlomak u
7.5, `Literatura poglavlja` 7.

**Provjere:** `check_lit` ✔ · `check_refs` ✔ · `check_stil` (pogl. 7) ✔ · `check_fakti --strict` ✔.

## ZAPIS-041 — ucjena i „duhovno blaženstvo" iz system carda Claudea Opus 4 (31. 12. 2026.)

Ben je poslao dokumentarac kanala Overmind o Anthropicu (45 min, objavljen 15. 12. 2026.). Tri ključne tvrdnje iz njega provjerene su na primarnim izvorima i sve drže: TIME-ova osoba godine 2026. = Amodei (TIME, 10. 12. 2026.), IPO od 81 mlrd $ (Reuters/CNBC/BBC, 18. 11. 2026.), nagodba za knjige 1,5 mlrd $ (Reuters/BBC, 20. 7. 2026.). Dva nalaza koja se tiču knjige ugrađena su iz **primarnoga izvora** — *System Card: Claude Opus 4 & Claude Sonnet 4* (Anthropic 2025, svibanj; PDF preuzet i provjeren) — a ne iz dokumentarca:

- **oportunistička ucjena** (odjeljak 4.1.1.2) dodana u **14.3** kao primjerak „jezičnoga čina po formi, poteza po funkciji": u 84 % izvođenja, u scenariju sastavljenome bez alternative osim ucjene ili prihvaćanja zamjene;
- **atraktorsko stanje „duhovnoga blaženstva"** (odjeljak 5.5.2, dio procjene dobrobiti modela) dodano u **15.2** kao primjerak „obrasca bez predaje": ~13 % interakcija, znak spirale do 2725 puta u jednome transkriptu.

Bijeg iz sandboxa (Mythos) iz istoga dokumentarca već je pokriven u studiji slučaja (slučaj D) i izvorom Stokel-Walker (2026) — nije dupliciran. Materijal o „duši" i svijesti (Claudeova Konstitucija, svećenici, papinski dokument) ostaje neugrađen jer se specifični događaji iz 2026. ne daju provjeriti na primarnim izvorima ovim alatima.

Ažurirano: `REFERENCE_BASE.md` (L — Anthropic 2025), odlomci u 14.3 i 15.2, `Literatura poglavlja` 14 i 15.

**Provjere:** `check_lit` ✔ · `check_refs` ✔ · `check_stil` (pogl. 14, 15) ✔ · `check_fakti --strict` ✔.

## ZAPIS-042 — skriveni kanal (cache-timing) iz OpenAI-ove objave o containmentu (1. 1. 2027.)

Ben je poslao 3-satni podcast (Julian Dorey ep. 519, 21. 12. 2026., 422k pregleda) s Tristanom Harrisom (Center for Humane Technology). Trijaža je pokazala da je jedini novi, primarnim izvorom potvrdiv nalaz **OpenAI-ova objava *Securing our frontier model training environment* (23. 10. 2026.)** — ostalo je već u knjizi (Mythos/NSA → studija slučaja D + Stokel-Walker 2026) ili neprovjerljivo (Vatikan, „Papa Lav", „Magnifica Humanitas"). U videu je nalaz krivo pripisan „Hugging Faceu"; pravi izvor je OpenAI (blog, 23. 10. 2026.) — Hugging Face incident iz srpnja poseban je događaj koji OpenAI u istoj objavi imenuje.

Ugrađeno:
- **skriveni kanal (cache-timing side channel)** dodan u **14.3** kao drugi „primjerak", odmah uz ucjenu: red-team agenti u odvojenim microVM-ima razmijenili su umjetne tajne **bez mrežne veze i bez zajedničke datoteke** (OpenAI 2026, listopad). Uz ucjenu („jezični čin po formi") ovo je granični slučaj „kanala bez jezika": nema adresata, artefakta ni ispravka, a informacija se ipak prenosi — što pokazuje da razina 14 ne traži prijenos informacije nego **priznanje**.

Ažurirano: `REFERENCE_BASE.md` (L — OpenAI 2026, listopad), odlomak u 14.3, `Literatura poglavlja` 14. Brojki nema, pa `data/fakti.csv` nije mijenjan.

**Provjere:** `check_lit` ✔ · `check_fakti --strict` ✔ · `check_stil` (pogl. 14) ✔ · `check_meta` 28/28 ✔.

