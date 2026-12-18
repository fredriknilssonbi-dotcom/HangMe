# HangMe – kravspecifikation v0.1
Datum: 2026-12-18. Status: utvecklingsunderlag.
## Syfte
Fotografera. Designa. Häng upp. Hjälp användaren att skapa och montera tavelväggar, särskilt många små tavlor. Enkel användning prioriteras framför avancerade funktioner.
## Arbetsflöde och obligatoriska krav
- PR-01: Skapa, namnge, spara automatiskt och återuppta lokala projekt med väggar och alternativa layouter.
- V-01: Fotografera eller importera väggbild.
- V-02: Kalibrera med referensobjekt med känd bredd och höjd. Rekommendera plant A4 (210 × 297 mm) på väggen. Mjölkpaket får användas om referensplanets avvikelse hanteras; annars varna.
- V-03: Markera fyra referenshörn, korrigera perspektiv och omvandla bildkoordinater till millimeter. Tillåt kontrollmått och varna vid otillräcklig kalibrering.
- T-01: Fotografera/importera och beskära tavlor. Registrera yttermått samt en eller flera hängpunkter från vänsterkant och överkant. Vajer mäts spänd i upphängt läge.
- D-01: Visa tavlor i verklig skala, dra, zooma, panorera, ångra/återställ och lås position.
- D-02: Valfri fiktiv rektangel, horisontella/vertikala stödlinjer, automatisk linjering och jämna mellanrum. Visa avstånd och varna vid överlappning.
- U-01: Beräkna hängpunkter från tavlans placering och registrerade offset. Visa måttsatt karta och mått från fysiskt identifierbar referenspunkt, exempelvis golv och väggkant. Skilj krokens bärpunkt från spikens position; användaren behöver ange eventuell offset.
- U-02: Numrera tavlor, guida en i taget och markera färdiga.
## Användbarhet
Ingen inloggning. Grundfunktioner offline. Bilder lagras lokalt. En huvuduppgift per skärm, stora knappar, visuella instruktioner, få manuella inmatningar, lämpliga standardvärden, avancerade inställningar dolda. Telefon och surfplatta, liggande designläge. Svenska initialt; engelska inför lansering. Radering och beständig lagring av projekt.
## Föreslagna verifieringsmål (ej validerade)
Numerisk upplösning 1 mm; hängpunktsfel högst ±3 mm vid verifierad kalibrering; högst ±5 mm över 2 m. Minst 50 tavlor per vägg. Registrering under 30 sekunder när måtten finns, design av tio registrerade tavlor under 15 minuter. Testa verklig upphängning, olika kameravinklar och referenser, asymmetriska/dubbla hängpunkter, offline, återöppning och uppgradering utan dataförlust. Redovisa mätosäkerhet; användaren ska kunna kontrollmäta före håltagning.
## Avgränsning
AI, AR, molnlagring, konton, delning, PDF-export och avancerad layoutoptimering skjuts upp. Första versionen ska omfatta hela grundflödet, inte bara design.
## Teknisk inriktning (förslag)
Android först; React/TypeScript, Capacitor, grafisk designyta, lokal lagring, GitHub Actions för APK. Val av bildanalysbibliotek efter prototyptest. Kommersiell distribution och eventuell engångsbetalning utreds senare.
