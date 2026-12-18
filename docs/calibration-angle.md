# Kameravinkel
Beräknat med NumPy 2026-12-18. 25 punkter på [-1000,1000] x [-750,750] mm. A4 centrerat, kameraavstånd 2500 mm. Projektion vid yaw t: (2500*x*cos(t)/(2500+x*sin(t)),2500*y/(2500+x*sin(t))). Anpassa komplex likformighetstransformation med minstakvadrat till fyra exakta A4-hörn. Inget brus eller linsfel.
|Yaw grader|P95 mm|Max mm|
|---:|---:|---:|
|0|0|0|
|0.25|2.166|2.166|
|0.5|4.333|4.333|
|1|8.666|8.667|
|2|17.335|17.338|
|5|43.359|43.377|
|10|86.785|86.833|

Rekommendation: utvärdera fyra tejpmarkeringar i en stor uppmätt rektangel, med oberoende kontrollmått. Alternativt använd en stor plan referens. Testa radial distorsion, fel i markeringarnas verkliga placering, mätfel i bredd/höjd samt användbarhet. En ensam liten referens och likformighetsmodell bör inte vara standard utan verifierad begränsning av kameravinkel. Praktisk validering återstår. Tidigare dokumenterade Monte Carlo-resultat behöver reproduceras med körbar testkod innan de betraktas som verifierade.
