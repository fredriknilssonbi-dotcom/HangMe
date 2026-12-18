# Kalibrering – känslighetsanalys
2026-12-18

Monte Carlo, NumPy RNG seed 42, 500 kalibreringar per kombination, 25 kontrollpunkter på x=-1000..1000 mm och y=-750..750 mm. Referensens övre vänstra hörn vid koordinat (0,0). Ideal frontoparallell kamera, 1 eller 2 px/mm, oberoende normalfördelade hörnfel per koordinat. Homografi löses med åtta linjära ekvationer. Totalt 6000 kalibreringar och 150000 positionsfel. Ingen linsförvrängning eller verklig kameradata.

| Referens | px/mm | Hörnfel SD px | P95 mm | Max mm |
|---|---:|---:|---:|---:|
| A4 |1|0.25|17.21|63.05|
| A4 |1|0.5|34.46|105.02|
| A4 |1|1|69.71|267.41|
| A4 |2|0.25|8.69|25.14|
| A4 |2|0.5|16.91|54.36|
| A4 |2|1|33.89|132.12|
| A3 |1|0.25|9.04|29.67|
| A3 |1|0.5|18.19|67.31|
| A3 |1|1|36.60|151.24|
| A3 |2|0.25|4.30|13.05|
| A3 |2|0.5|9.04|27.62|
| A3 |2|1|17.93|60.76|

Slutsats: ensamt litet referensobjekt med fri homografi är otillräckligt robust under simulerade förhållanden. Utvärdera frontoparallell begränsad modell och referenspunkter spridda över designytan, exempelvis två A4 med uppmätt inbördes avstånd eller stor uppmätt rektangel. Oberoende kontrollmått krävs för verifiering; ett enda kontrollmått bevisar inte hela geometrin. Behåll P95 <=3 mm och max <=5 mm som preliminära mål. Ingen praktisk validering ännu.
