# SEILAPLAN Changelog

Languages: German | [English](CHANGELOG.md)

## Version 3.9.0 (Dezember 2026)
### Fehlerbehebung
- Infografiken werden neu in Englisch statt in Deutsch angezeigt, falls die Sprache nicht erkannt wird
- Korrektur Berechnungsfehler bei der Seilzugkraft: Das Tragseilgewicht wurde bisher doppelt gezählt
- Klarere Fehlermeldung, falls SEILAPLAN aufgrund der fehlenden Python SciPy Bibliothek nicht gestartet werden kann

### Neue Features
- Ergänzung für das Diagramm-Thema "Max. resultierende Sattelkraft": Stützen werden rot markiert, bei denen das Tragseil nicht auf den Sattel drückt
- Übersetzung auf Chinesisch, danke an 蕭宇哲 / Bucks Valley Forestry, Taiwan
- Changelog in Englisch und Deutsch

# Version 3.8.2 (August 2026)
### Fehlerbehebung
- Der PDF-Export des Diagramms wechselt wieder automatisch von Quer- auf Hochformat wenn die Seillinie sehr steil ist

## Version 3.8.1 (Juli 2026)
### Neue Features
- Neues Seilaplan Logo
- Entferne Plugin Status "experimentell"

### Fehlerbehebung
- Verberge Scrollbar im Tab "Kennwerte" und "Vogelperspektive" wenn Bearbeitungsfenster gross genug ist
- Verhindere den Wechsel auf das Zweiseil-System im Bearbeitungsfenster, wenn das Seilsystem aufwärts verläuft
- Bei der Seillinienberechnung ungültige Stützen-Felder von 0 Meter Länge erkennen und abfangen

## Version 3.8.0 (Juni 2026)
### Neue Features
- Export von Geodaten im GeoPackage-Format (*.gpkg)
- PDF-Export des Diagramms in den Papierformaten A4 und A3
- Relative Speicherung der Pfade zu Höhendaten in der SEILAPLAN-Projektdatei, sodass Projekte und Höhendaten gemeinsam verschoben und wieder geöffnet werden können
- Verbesserungen der Benutzeroberfläche
    - Verbesserte Scrollbarkeit im Bearbeitungsfenster bei vielen Stützen und wenig verfügbarem Platz
    - Anzeige eines Ladesymbols im Mauscursor bei langandauernden Prozessen (z.B. Speichern oder Laden)
    - Weniger prominente Darstellung der Fragezeichen-Schaltflächen
    - Verbesserte Darstellung der Benutzeroberfläche und des Diagramms im QGIS-Dark-Mode
    - Umbenennung der Reiter im Startfenster von „Optimierung #1“ und „Optimierung #2“ zu „Optimierung“ und „Diverses“
    - Deutlichere Hervorhebung der Warnung „...Tragseil hebt bei mindestens einer Stütze ab“ im Bearbeitungsfenster
- Warnung ausgeben, wenn der Parameter „Bodenabstand: einzuhalten ab / bis …“ auf 0 m gesetzt ist und gleichzeitig das Bauelement „Verankerung“ ausgewählt wurde
- Verbesserte und empfindlichere Erkennung günstiger Geländeformen für die Positionierung von Stützen während der Optimierung
- Diverse Unterhaltsarbeiten, Verbesserungen der Codequalität sowie Automatisierung des Release-Prozesses

### Fehlerbehebung
- Karte wird korrekt auf Rasterlayer zentriert, auch wenn mehrere Raster in der Auswahlliste ausgewählt werden
- Höhenlinien können nun auch aus Cloud-optimierten GeoTIFF-Rastern (COG) berechnet werden
- Neue Versionen des SEILAPLAN-Plugins werden vom Plugin-Manager wieder erkannt und können aktualisiert werden

## Version 3.7.1 (August 2025)
### Fehlerbehebung
- Unter Qt 6 kann nach Auswahl des Rasters keine Seillinie definiert werden

## Version 3.7.0 (Juli 2025)
### Neue Features
- Upgrade für die Verwendung unter QGIS 4.0 und Qt 6 (ab Oktober 2025)
- Umzug ins offizielle QGIS Plugin Verzeichnis (bestehende Benutzer/innen
  müssen nichts tun)

### Fehlerbehebung
- Behebe ein Problem, dass die Verwendung von XYZ Rastern verhindert
- Behebe Fehlermeldung beim Löschen von Stützensymbolen in der Karte
- Ermögliche das Laden von Seilaplan-Projektdateien, welche Cloud Optimized
  GeoTiffs (COG) enthalten
- Diverse Unterhaltsarbeiten

## Version 3.6.4 (März 2025)
### Fehlerbehebung
- Plugin stürzt ab, wenn Stützen im Bearbeitungsfenster editiert oder gelöscht werden

## Version 3.6.3 (November 2024)
### Fehlerbehebung
- Kurzbericht: Abschnitt "Anker- und Spannfelder" zeigt zweimal die gleiche Stützenbezeichnung (von -> bis)
- Vogelperspektive: Punktnummerierung aus Geländeprofil nicht sichtbar
- Bearbeitungsfenster: Bundstelle wird nur aktualisiert, wenn Änderungen der Stützeneigenschaften mit Eingabetaste abgeschlossen werden
- Bearbeitungsfenster: Plugin stürzt ab, wenn Stützenneigungen verändert werden

## Version 3.6.2 (September 2024)
### Fehlerbehebung
- Fenstergrösse des Plugins lässt sich unter macOS nicht verändern

## Version 3.6.1 (August 2024)
### Fehlerbehebung
- Fehlende Zwischenstützen, wenn Projektdatei geladen wird
- Bearbeitungsfenster: Diagramm springt zurück zu Vollansicht, wenn Seillinie neu berechnet wird

## Version 3.6.0 (August 2024)
### Neue Features
- Seilaplan kann mehrfach gestartet werden, um Projekte (bzw. Varianten) parallel zu bearbeiten
- Neue Parameter um Grenzwerte für Leer- und Lastseilknickwinkel zu definieren (bisher fix 1/3° und 30/60°)
- Neuer Parameter um die Höhe der Bundstelle über dem Tragseilsattel zu definieren (bisher fix 1.5 m)
- Bearbeitungsfenster:
  - Über eine Auswahlliste können zusätzliche Kennwerte (BHD, Durchhang, Knickwinkel, etc.) im Diagramm angezeigt werden
  - Im neuen Tab "Parameter" kann das verwendete Parameterset ausgetauscht werden
  - Im Diagramm wird der Seildurchhang statt einmal für die gesamte Seillinie, neu für jedes Seilfeld einzeln ausgegeben
  - Pro Stütze wird der Bundstellendurchmesser angegeben
  - Stützenbezeichnungen können neu 42 statt 22 Zeichen lang sein. Im exportierten Diagramm wurde die Lesbarkeit der Bezeichnungen verbessert
- Vogelperspektive: Angepasstes Symbol für Mehrbaumanker; Abspannseile enden am Anfangs- / Endpunkt der Seillinie, nicht dahinter
- Exportierte PDFs (Diagramm, Berichte) enthalten den eindeutigen Namen des Projektordners
- Die automatisch erzeugte Projektbezeichnung enthält die Jahresangabe und ist ISO-ähnlich formatiert
- Diverse Verbesserung der Benutzerführung: Anpassung von Bezeichnungen und Ergänzen von Hinweisen

### Fehlerbehebung
- Kurzbericht: Korrektur der Angriffswinkel-Berechnung für befahrbare Endstützen
- Der Standardwert für Parameter 'Bundstelle über Tragseilsattel' ist neu 3.0 m statt bisher 1.5 m, der Wert ist anpassbar
- Behebe ein Problem beim Erzeugen des Diagramm-PDFs, das ältere QGIS-Versionen zum Absturz bringt
- Profillinien werden immer zuoberst im QGIS Layerbaum eingefügt, statt beim aktuell ausgewählten Layer
- Das Pluginfenster bleibt im Vordergrund, wenn in der Karte gezeichnet wird (MacOS)

## Version 3.5.3 (Mai 2024)
### Fehlerbehebung
- Fehler beim Start des Plugins auf Windows mit QGIS Version 3.36, weil eine scipy-Bibliothek fehlt

## Version 3.5.2 (März 2024)
### Fehlerbehebung
- Vogelperspektive
  - Korrigiere Stützensymbole, wenn sie rechts des Seils und in Richtung des Anfangspunkts orientiert sein sollten
  - Passe Reihenfolge von Stützentypen in Auswahlliste an; erst Stützen-, dann Ankertypen

## Version 3.5.1 (Januar 2024)
### Fehlerbehebung
- Vogelperspektive: Überarbeite Stützensymbole, passe Länge der Abspannseile an
- Ergänze Kennwerte im Bearbeitungsfenster: Zeige die max. Seilzugkraft am höchsten Punkt im Diagramm an
- Fehler: Verschieben der Stütze ans Ende oder Anfang des Profils verursacht Plugin-Absturz

## Version 3.5.0 (August 2023)
### Neue Features
- Vogelperspektive: Darstellung der Seillinie, Stützen und Abspannseile aus der Vogelperspektive
  - Konfiguriere Stützenkategorie und -position, sowie Ausrichtung der Abspannseile in einem neuen Tab
  - Exportiere Vogelperspektive als Diagramm unterhalb des Seitenprofils
  - Ergänzung der Stützeneigenschaften in Berichten und Geodaten-Export
- Hintergrundkarte darstellen: Bei QGIS-Projekten im CH-Koordinatensystem wird neu die Schweizer Landeskarte statt der OSM-Karte geladen

## Version 3.4.2 (Juni 2023)
### Fehlerbehebung
- Geländeprofil aus Haglöf Vertex: Ergänze Standort der ersten Messung (Punkt Nr. 0)
- Korrigiere die Darstellung des Durchmesser-Symbols in Berichten
- Problembehebung bei der Erstellung von Profillinien bei Seillinien in Richtung 0, 100, 200 oder 300 Gon
- Beim Laden von reportlab (Bibliothek für Berichterstellung) wird die im System installierte Version bevorzugt

## Version 3.4.1 (Dezember 2022)
### Neue Features
- Geländelinie als DXF, KML und Shapefile exportieren
- Profilansicht (Seitenansicht) als DXF exportieren
- Überarbeitung des Speichern-Dialogfensters
- Geodaten in separate Ordner abspeichern

### Fehlerbehebung
- Kurzbericht: Wert für maximalen Abstand Seil - Boden korrigiert
- Haglöf Vertex CSV Import: Nur Messungen vom Typ "TRAIL" berücksichtigen, "3P" Messungen als Zusatzinformation im Geländeprofil anzeigen
- Fehlermeldung beim Erstellen von QGIS Layern behoben

## Version 3.4.0 (Mai 2022)
### Neue Features
- Profil-Import aus Feldaufnahmeprotokoll, inkl. Protokoll-Vorlage im Excel-Format
- Auswahl und Import des Geländeprofils in einem separaten Dialogfenster
- Vorlage für Profile im CSV Format mit X-, Y-, Z-Koordinaten
- Erhöhung der max. zulässigen Werte für: Gewicht Last (neu 250 kN), Mindestbruchlast Tragseil (neu 5000 kN), Tragseilspannkraft am Anfangspunkt (neu 1000 kN)

### Fehlerbehebung
- Besseres Abfangen von Fehlern beim Import von Geländeprofilen
- Auswahlliste für Raster zeigt keine WMS-Layer mehr
- Besseres Abfangen von Fehlern beim Aufbereiten von Rasterdaten
- Verbesserung der Formatierung von Koordinaten-Werte für internationale Benutzer
- Karten-Markierungen für fixe Stützen verschwinden nach dem Löschen zuverlässig

## Version 3.3.0 (Januar 2022)
### Neue Features
- Erfassen und Speichern von Projekt-Metadaten wie Autor, Projektnummer, Waldort, etc. Projekt-Metadaten werden in den Berichten aufgelistet
- Projekteinstellungen werden neu im JSON-Format anstatt Textformat abgespeichert (alte Projekteinstellungen im Textformat werden weiterhin unterstützt)
- Überarbeitung und Vereinheitlichung diverser Fachbegriffe in der deutschen Version
- Anzeige von Kennwerten im Diagramm des Überarbeitungsfensters: Neu werden Kennwerte immer angezeigt, egal ob der Grenzwert überschritten wurde
- Die Standardeinstellung für Anfangs- und Endpunkt der Seillinie ist neu eine Verankerung anstatt eine Stütze

### Fehlerbehebung
- Der Berichtinhalt ist nur teilweise sichtbar, bzw. verschoben, wenn eine Seillinie ohne Zwischenstützen oder nur mit Verankerungen erstellt wird
- Der Berichtinhalt ist nur teilweise sichtbar, bzw. verschoben, wenn mehr als 7 Stützen aufgelistet werden
- Im Parameterset "MSK 3t 20/11/8mm" wurde der Seildurchmesser von 22 auf 20 mm korrigiert
- Der Stützentyp (Verankerung, Stütze, Seilkran) wird korrekt aus den Projekteinstellungen ausgelesen
- Bei der Erstellung von Geländeprofilen aus Vertex-Dateien werden neu die relativen Distanz- und Winkelmessungen anstatt die GPS-Messungen für die Berechnung verwendet. Die GPS-Messungen werden nur für die Georeferenzierung des Profils benutzt.
- Beim Öffnen des Geländelinien-Fensters wurde ein leeres Diagramm dargestellt
- Parametersets verschwinden nach Plugin-Update. Dieses Problem tritt einmalig bei der Aktualisierung auf die aktuelle Version 3.3.0 auf, zukünftig nicht mehr.
  - Hinweis: Verschwundene Prametersets können Sie wiederherstellen, indem Sie alte Projektdateien laden, die mit dem Parameterset berechnet wurden.

## Version 3.2.1 (Juni 2021)
### Neue Features
- Fehlermeldung bei Plugin-Installation in QGIS 3.20 / 3.16.8
- Rasterlayer werden in Auswahlliste nicht selektiert, wenn eine Projektdatei geladen wird

## Version 3.2 (Juni 2021)
### Neue Features
- Mehrfachauswahl von Raster-Kacheln: Neu können mehrere Rasterlayer ausgewählt werden, sodass die Seillinien über Kachelgrenzen hinweg konstruiert werden kann

### Fehlerbehebung
- Korrektur der Berechnung für Angriffswinkel bei 0 Meter hohen Stützen

## Version 3.1 (November 2020)
### Neue Features
- Einführung Maschinen-Parameter "Grundspannung"
- Angabe des Durchmessers der Bundstelle im Kurzbericht

### Fehlerbehebung
- diverse Fehlerkorrekturen

## Version 3.0 (September 2020)
### Neue Features
- Überarbeitung des Plugins und Ergänzung von zusätzlichen Eingabeparametern
- Erweiterung um manuelle Editiermöglichkeiten der Seillinie
- Übersetzung nach EN, IT, FR

## Version 2.0 (Februar 2018)
Portierung auf QGIS 3

## Version 1.0 (Mai 2015)
Initiale Version
