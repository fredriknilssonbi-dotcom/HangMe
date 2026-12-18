# Kalibreringsjämförelse
6000 simuleringar, 150000 kontrollpunktsfel. NumPy seed 42. 500 repetitioner per metod och brusnivå. 25 punkter på 2000 x 1500 mm. Ideal frontoparallell kamera, 2 px/mm. Oberoende Gaussiskt hörnfel per koordinat. A4 centrerat; två A4 med centrum ±750 mm, exakt kända gemensamma koordinater och orientering; stor rektangel 1800 x 1300 mm. Fri homografi via linjär minstakvadrat; begränsad modell via likformighetstransformation (rotation, translation, enhetlig skala).
|Metod|SD px|P95 mm|Max mm|
|---|---:|---:|---:|
|A4 homografi|0.25|8.11|23.66|
|A4 homografi|0.5|16.36|42.54|
|A4 homografi|1|32.72|93.41|
|Två A4|0.25|0.68|1.71|
|Två A4|0.5|1.35|4.44|
|Två A4|1|2.69|6.87|
|Stor rektangel|0.25|0.29|0.63|
|Stor rektangel|0.5|0.56|1.40|
|Stor rektangel|1|1.12|2.45|
|A4 likformighet|0.25|0.81|1.55|
|A4 likformighet|0.5|1.65|3.46|
|A4 likformighet|1|3.48|7.22|

Resultaten är simuleringar, inte fysisk validering. Två A4 kräver mer än bara ett känt centrumavstånd för att reproducera modellen: relativ position och orientering måste vara kända eller skattas med separat verifierad metod. Nästa test: kameravinkel, linsförvrängning och fel i referensmått. Ingen metod är ännu godkänd för verklig upphängning.
