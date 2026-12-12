# Gdzie na kawę

Przewodnik po sprawdzonych kawiarniach w Warszawie: mapa, filtry, „ładna pogoda”, „otwarte teraz” i pomysły na weekend.

- Dane kawiarni: `cafes.json` (jedna kawiarnia w wierszu).
- Godziny otwarcia: pole `hoursOsm` odświeża co poniedziałek automat (`.github/workflows/hours.yml`) na podstawie OpenStreetMap. Pole `hoursManual` ma pierwszeństwo i służy do ręcznego uzupełnienia.
- Mapa: Leaflet (w `vendor/leaflet`, licencja BSD-2) i kafelki © współtwórcy OpenStreetMap.
