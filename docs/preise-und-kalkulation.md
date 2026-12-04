# Preise & Kalkulation (Kleingewerbe, FDM)

## Die Formel

```
Verkaufspreis = (Material + Maschinenzeit + Nacharbeit + Verpackung + Versand-Anteil)
                x Fehlerfaktor
                / (1 - Plattformgebuehr - Gewinnmarge)
```

| Posten | Rechenweg | Beispiel (mittelgrosses Teil) |
|---|---|---|
| Material | Gewicht (g) x Preis/g | 90 g PETG x 0,025 €/g = **2,25 €** |
| Maschinenzeit | Druckstunden x 0,40–0,80 €/h (Strom + Abschreibung + Verschleiss) | 5 h x 0,60 = **3,00 €** |
| Nacharbeit | 5–10 min Entgraten/Prüfen, 12 €/h | **1,50 €** |
| Verpackung | Karton + Füllmaterial + Klebeband + Beileger | **1,20 €** |
| Fehlerfaktor | 1,10–1,20 (Ausschuss, Fehldrucke, Retouren) | 1,15 |
| Plattformgebühr | eBay Kleinanzeigen 0 %, Etsy ca. 6,5 % + Zahlungsgebühr, Marktstand 10–20 % Standgebühr | 0,07 |

Rechenbeispiel: (2,25 + 3,00 + 1,50 + 1,20) x 1,15 = 9,14 € Selbstkosten
→ / (1 − 0,07 − 0,35) = **15,76 €** bei 35 % Marge.

## Faustregeln, die in der Praxis funktionieren

- **Nie unter 3x Materialkosten** verkaufen — das deckt keine Maschinenstunde.
- **Mindestpreis 8–12 €** pro Einzelteil im Versand. Darunter frisst Verpackung + Fahrt + Zeit die Marge.
- **Sets statt Einzelteile**: „6er-Set Untersetzer" für 24 € verkauft sich leichter als 6 x 5 €, weil der Käufer nur einmal Versand und einmal Entscheidung hat.
- **Staffelpreise nach Druckzeit, nicht nach Größe** — der Kunde versteht „grosses Teil = teurer".
- **Versandkosten ehrlich draufrechnen.** Bei Kleinanzeigen „nur Abholung" anschreiben, sonst kommt der DHL-Preis als Überraschung. Paket bis 2 kg: ca. 5–6 € (DHL), Warensendung nur bis 1 kg und nur für flache Teile.
- **Bündelung mit lokaler Übergabe** (Markt, Abholung, Übergabe am Bahnhof) spart Versand und Retouren — bei Kleinanzeigen der eigentliche Vorteil gegenüber Etsy.

## Was den Preis kaputt macht

| Falle | Wirkung |
|---|---|
| „Ich mach das als Hobby, 3 € reichen" | Unterbietet die eigenen Selbstkosten und ruiniert die Preiswahrnehmung der Kategorie |
| Filament-Restposten ohne Kalkulation | Materialkosten schwanken 15–35 €/kg — mit Durchschnitt rechnen, nicht mit dem Schnäppchen |
| Skalierungswünsche des Kunden | Nachträgliches Skalieren ist ein neuer Druck: als eigenes Angebot bepreisen |
| Rabattaktionen auf Kleinanzeigen | „Preis verhandelbar" ist dort Standard; 10 % Puffer einrechnen, dann ist der Nachlass schon bezahlt |

## Deckungsbeitrag prüfen (einmal pro Monat)

Stundenlohn ausrechnen: `(Umsatz − Material − Verpackung − Gebühren − Versand) / Arbeitsstunden`.
Unter 12 €/h lohnt sich keins der Produkte — dann Sortiment umstellen, nicht mehr Werbung machen.

## Zeit je Produkt (Erfahrungswerte FDM, 0,2 mm)

| Grössenklasse | Druckzeit | Nacharbeit | Versandfertig |
|---|---|---|---|
| Klein (< 20 g, z. B. Schlüsselanhänger, Clips) | 20–60 min | 2 min | als Brief/Warensendung |
| Mittel (20–100 g, Halter, Vasen klein) | 1–5 h | 5 min | DHL-Paket |
| Gross (100–300 g, Lampenschirm, Tablett) | 5–12 h | 10 min | DHL-Paket, sperrig |
