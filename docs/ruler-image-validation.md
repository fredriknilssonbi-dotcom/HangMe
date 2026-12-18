# Tumstock – bildanalys och praktisk verifiering
## Kravförslag
Hela väggen behöver inte synas. Vanlig metrisk tvåmeters tumstock i tre tydligt olika riktningar. Inga antagna räta ledvinklar. Referensens graderade yta måste ligga nära väggplanet. Manuell markering som reserv. Ingen godkänd upphängning utan verifierade kvalitetskriterier och oberoende kontrollmått.
## Bildanalys
1. Lokalisera tre raka segment; tillåt användaren att avgränsa dem.
2. Detektera skalstreck och deras centrum; använd flera streck per segment.
3. Identifiera skalans riktning och absoluta värden med OCR eller manuell bekräftelse. Hantera omvänd gradering, skymda leder och olika fabrikat.
4. Skatta metrisk homografi och ledvinklar; kontrollera konditionering, residualer och extrapolering. Små residualer är inte bevis på extern noggrannhet.
5. Kontrollera oberoende avstånd i minst två riktningar och på olika platser innan fysisk validering av godkännanderegler.
## Praktiskt test
Tre tumstocksfabrikat, tre telefoner, 1x kamera, olika ljus och kameravinklar, tre tydligt olika segmentriktningar. Inled med 12 fotografier för genomförbarhet; utöka därefter med balanserad testmatris. Kontrollpunkter på 2 x 1,5 m, verkliga koordinater med dokumenterad mätosäkerhet. Spara originalfoto, kameramodell, upplösning, referensens tjocklek, markeringar, kontrollpunkter, residualer, P95 och maxfel. Håll kontrollpunkter utanför modellpassningen. Preliminära mål P95 <=3 mm och max <=5 mm. Ingen praktisk verifiering ännu.
## Djupfel
Vid frontal kamera och referensyta d framför väggen på kameraavstånd D från väggen blir skattad vägglängd L*(D-d)/D. Exempel: D=2000 mm, d=10 mm, L=2000 mm ger -10 mm skalfel. Detta är analytiskt, inte uppmätt. Utvärdera faktisk tjocklek, överlappande leder och möjlighet till separat kontrollmått på väggplanet.
## Status
Plan, inte implementerad automatisk detektion. Tidigare simuleringar ska köras om reproducerbart och granskas innan de används som verifieringsbevis.
