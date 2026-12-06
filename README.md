# 3D-Druckservice: Sortiment, Preise, Rechtslage

Planungsgrundlage für einen 3D-Druckservice als Kleingewerbe in Deutschland:
**28 Hauptprodukte + 6 Grenzfälle** mit Preisband, Aufwand, Rechtsstatus und
Quellmodell, dazu Preiskalkulation und eine Recht-Checkliste mit Gesetzesquellen.

Stand: **04.12.2026** · Alle Preise in EUR, Verkauf an Endkunden in DE.

![Übersicht](images/_uebersicht.png)

## Was hier drin ist

| Datei | Inhalt |
|---|---|
| [`PRODUKTE.md`](PRODUKTE.md) | 34 Ideen: 28 Hauptprodukte + 6 Grenzfälle + „was nicht läuft", je mit Bild, Preis, Aufwand, Rechtsstatus, Quellmodell |
| [`docs/recht-checkliste.md`](docs/recht-checkliste.md) | To-do-Liste vor dem ersten Verkauf: Gewerbe, GPSR, Spielzeug, Lizenzen, LUCID, Produkthaftung |
| [`docs/preise-und-kalkulation.md`](docs/preise-und-kalkulation.md) | Preisformel, Beispielrechnung, Faustregeln, was die Marge killt |
| [`docs/printables-commercial.md`](docs/printables-commercial.md) | Welche beliebten Printables-Modelle man verkaufen darf — Lizenzregeln + geprüfte Beispiele |
| [`docs/quellen.md`](docs/quellen.md) | Alle Links, getrennt in Gesetze/Behörden, Marktbeobachtung, Fremdmodelle |
| [`models/`](models/) | Python-Skripte + fertige STLs von 26 druckbaren Beispielmodellen (CadQuery / CC0) |
| [`images/`](images/) | Renderings aller Modelle (eigene Bilder, keine fremden Produktfotos) |

## Die drei wichtigsten Aussagen

1. **„Kein Spielzeug" draufschreiben schützt nicht.** Ob etwas Spielzeug ist,
   entscheidet die Gestaltung und die vorhersehbare Nutzung — nicht das Etikett.
   Wer kindlich gestaltete Figuren verkauft, braucht CE + EN-71-Prüfungen, sonst
   ist der Verkauf angreifbar. Details: `docs/recht-checkliste.md`, Abschnitt C.
2. **Schnelles Geld liegt in Funktionsartikeln, nicht in Figuren.** Untersetzer,
   Übertöpfe, Organizer, Seifenschalen: kein Elektro-/Lebensmittelrecht, geringe
   Retouren, kalkulierbarer Versand. Spielzeug und Fan-Art sind die Kategorien mit
   dem größten Abmahn- und Haftungsrisiko.
3. **Rechnen, nicht schätzen.** Unter 3x Materialkosten verkauft niemand
   wirtschaftlich; mit § 19 UStG (25.000 €/100.000 €) und Plattformgebühren bleibt
   bei 10-€-Artikeln fast nichts übrig. Formel: `docs/preise-und-kalkulation.md`.

## Die Modelle selbst nachbauen

Alle Modelle sind **CC0** — frei verwendbar, auch kommerziell, ohne Namensnennung.
Sie sind als Beispiel gedacht: eigene Formen verkaufen sich besser als die 1.000.
identische Vase von der Plattform.

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install cadquery trimesh matplotlib pillow

python models/generate.py     # erzeugt models/stl/*.stl
python models/render_all.py   # erzeugt images/*.png
python models/montage.py      # erzeugt images/_uebersicht.png
```

Modellparameter stehen jeweils oben in der Funktion (Radius, Höhe, Wandstärke).
Druckhinweise: 0,2 mm Layer, 3–4 Wände, 15–20 % Infill, PLA für Deko, **PETG/ASA
für Bad, Küche, Balkon und alles, was Sonne oder Nässe sieht**. Vasen und Schirme
in Vase-Mode drucken (einfache Wand, kein Infill), alles andere mit Stützen nur
dort, wo Überhänge > 55° auftreten.

## Rechtlicher Hinweis

Dieses Repository ist Recherche und Planung, **keine Rechtsberatung**. Die
Zusammenstellung ersetzt keine anwaltliche Prüfung des Einzelfalls. Wo es
teuer werden kann (Spielzeug-Einstufung, Fan-Art, Lebensmittelkontakt,
Personenschaden), vor dem Verkauf fachlich beraten lassen.

## Lizenz

- Modelle (`models/`, `models/stl/`) und Renderings (`images/`): **CC0 1.0**
- Texte (`README.md`, `PRODUKTE.md`, `docs/`): **CC BY 4.0**, Namensnennung:
  „3D-Druckservice-Sortiment, github.com/gkspart01-lgtm/3d-druck-sortiment"
