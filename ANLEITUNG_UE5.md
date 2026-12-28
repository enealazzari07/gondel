# Talstation, Bergstation und Gondeln in Unreal Engine 5

## Import

1. Den ganzen Ordner behalten: `ue_import.py` braucht `export/` und `textures/` neben sich.
2. Im Editor die Plugins **Python Editor Script Plugin** und **Editor Scripting Utilities** aktivieren.
3. Offene Arbeit speichern. Das Skript wechselt das Level und speichert das vorher offene nicht.
4. **Tools > Execute Python Script** wählen und `ue_import.py` öffnen. Der Import dauert mehrere Minuten, die Ziegelmauer am längsten.

Alles landet unter `/Game/CrapSognGion`. Es entstehen drei Level: `L_Talstation`, `L_Bergstation` und `L_Stuetzen` (Baukasten für die Strecke). Dazu kommt je Station ein Unterlevel `L_<Station>_Innendetail`.

Die Schiebetüren, Warteschlangen, Auslöser und Innendetails sind neu und wurden noch nicht in Unreal importiert. Warnungen im Output Log beginnen mit `CSG`.

## Dateien

| Datei | Inhalt |
|---|---|
| `Gondel_Station.fbx` | Klemme, Kabine mit Gehänge, zehn Sitzen und zehn Skiköchern, zwei Schiebetüren, ein Paar Ski |
| `Stuetzen_Station.fbx` | Masten, Rollenbatterien, Rollenwippen, gebogene Stützen |
| `<Station>_Station.fbx` | Gebäude, Vorplatz, Einrichtung, Parkplatz (Tal) oder Garage (Berg) |
| `<Station>_Technik.fbx` | Umlenkrad, Reifenförderer, Schienen, Mast der Einfahrtsstütze, Seil |
| `<Station>_Innendetail.fbx` | Kleinteile innen, die nur aus der Nähe zu sehen sind |
| `Bergstation_Umgebung.fbx` | Muster für das Gras auf dem Garagendach |
| `<Station>_station.json` | Materialwerte, Positionen, Bewegungen, Lampen, Gondelkurs |
| `<Station>_parkplatz.json` | Parkplätze für das Spiel |
| `<Station>_npc_wege.json` | Wege, Warteschlangen, Türen und Ablauf für Figuren, nur als Daten |

Die Dateien `CrapSognGion_*`, `npc_wege.json`, `seilbahn_splines.json` und `station.json` gehören zum alten Modell mit Restaurant. Das Importskript benutzt sie nicht.

## Gelände anschliessen

Es wird kein Gelände mitgeliefert.

- **Talstation:** Der untere Platz liegt auf 0 m, Terrasse und Parkplatz auf 4 m. Die Zufahrt liegt am Rand des Parkplatzes.
- **Bergstation:** Der Hallenboden liegt 6 m unter dem Eingangshof. In der Landscape mit dem Werkzeug **Visibility** ein Loch für Halle, Hof und Garage malen, sonst läuft das Gelände durch das Gebäude. Der Garagierraum für die Gondeln liegt unter der Halle und reicht bis 12,5 m unter Null.

## Gondeln und Physik

- `LS_Gondelbahn` bewegt vier Klemmen auf einem geschlossenen Testkurs: Einfahrt, langsame Runde durch die Station, Ausfahrt durch die Stütze, Wendung 46 m vor der Station. Eine Runde dauert 151 Sekunden.
- Die Kabine ist ein Physikkörper mit 950 kg. Sie hängt an einem Gelenk (`Gondel_n_Gelenk`) und pendelt höchstens 35 Grad vor und zurück und kippt seitlich höchstens 12 Grad. Pendelt sie zu stark, am Kabinen-Mesh **Angular Damping** erhöhen.
- Die Türen öffnen und schliessen in der Station von selbst.
- Die Wendung auf freier Strecke ist nur für den Test da. Für die fertige Bahn die Punkte in `gondeln.bahn` (Zeit, X, Y, Z, Drehung) bis zur anderen Station verlängern.

### Schaukeln, Wippen und Abstürzen

Das Schaukeln rechnet die Physik von Unreal, es ist keine feste Animation. Ein Auslöser im Spiel fehlt noch, die Aufrufe dafür sind in Blueprint oder C++:

- **Wind oder Stoss:** Auf der Static Mesh Component von `Gondel_n_Kabine` den Knoten **Add Impulse** aufrufen, Richtung vor oder zurück, mit **Vel Change** an. 100 ergibt ein leichtes Schaukeln, 250 rund 15 Grad, 450 ein starkes Schaukeln. Die Bewegung klingt von selbst ab.
- **Schief hängen, weil Leute auf einer Seite stehen:** **Set Center Of Mass** mit einem Versatz in Y, zum Beispiel 70 cm. Soll sie mehr als 12 Grad kippen, am Gelenk **Set Angular Twist Limit** erhöhen.
- **Abstürzen:** Zuerst an der Kabine **Set Collision Response To Channel** für `WorldStatic` auf **Block** stellen, dann an `Gondel_n_Gelenk` den Knoten **Break Constraint** aufrufen. Nur die Kabine mit Glas, Türen und Licht fällt, die Klemme fährt am Seil weiter. Das Gelände braucht Kollision, sonst fällt die Kabine hindurch.
- Die Gondel verbeult nicht und zerbricht nicht.

## Ski in der Gondel

In der Bodenmitte sind zehn Skiköcher, 12,5 cm tief, einer für jeden Sitz. Paar Ski und Stöcke passen zusammen in einen Köcher.

- **Wo NPCs die Ski hinstellen:** Das Kabinen-Mesh `SM_Gondel_Kabine` hat die Sockets `SKI_01` (bei der Tür) bis `SKI_10` (hinten). Jeder Socket liegt unten im Köcher.
- **Einsteigen:** Den Ski-Actor vom NPC lösen und mit **Attach Actor To Component** an den freien Socket `SKI_nn` hängen (Snap to Target). Der Nullpunkt der Ski muss unten an den Skienden liegen, die Ski zeigen nach oben (+Z).
- **Sitzen:** Die Sockets `SITZ_01` bis `SITZ_10` liegen auf den Sitzkissen und schauen zur Kabinenmitte.
- **Reihenfolge:** Zuerst die hinteren Köcher füllen (`SKI_10` zuerst), damit der Weg von der Tür frei bleibt. Beim Aussteigen umgekehrt.
- **Aussteigen:** Ski vom Socket lösen und wieder an den NPC hängen.
- `SM_Gondel_Ski` ist ein Paar Ski mit Stöcken als Muster, 1,66 m lang. Bis etwa 1,80 m passen Ski unter das Dach.

Das Skript für die NPCs ist nicht enthalten.

## Stützen an das Gelände anpassen

Das Seil verlässt beide Stationen waagrecht, die erste Stütze ist deshalb so hoch wie die Einfahrt.

| Teil | Zweck |
|---|---|
| `SM_Stuetze_Mast_Trag` | Mast, das Seil liegt oben auf den Rollen (Gelände fällt oder ist flach) |
| `SM_Stuetze_Mast_Nieder` | Mast, die Rollen halten das Seil nach unten (Gelände steigt) |
| `SM_Stuetze_Batterie_Trag`, `_Nieder` | Träger mit Laufsteg, Drehpunkt am Bolzen des Mastes |
| `SM_Stuetze_Wippe_Trag`, `_Nieder` | Vier Rollen, Drehpunkt am eigenen Bolzen |
| `SM_Stuetze_Schaft_3m` | Verlängerung für höhere Masten |
| `SM_Stuetze_Bogen_Ab`, `_Auf` | Gebogene Stütze auf drei Beinen, das Seil dreht um 24 Grad nach unten oder nach oben |

- **Rollen neigen:** Den Actor `*_Rollenbatterie_1` oder `_2` um die Achse Y drehen (Pitch). Die beiden Wippen hängen daran und drehen mit. Vorgesehen sind 20 Grad nach oben und nach unten.
- **Knick im Seil:** Die Wippen einzeln nachdrehen, bis alle Rollen das Seil berühren. Bis etwa 10 Grad je Wippe passt es. Für stärkere Knicke die gebogene Stütze nehmen.
- Masten höher machen: `SM_Stuetze_Schaft_3m` unter den Mast setzen oder den Mast tiefer in den Boden schieben, wenn er kürzer sein soll.
- `LS_*_Rollenbatterie` zeigt den ganzen Neigebereich als Bewegung.
- Das Seil ist ein festes Mesh und folgt einer neuen Neigung nicht von selbst. Für die fertige Strecke das Seil als Spline Mesh verlegen.
- Die Klemme fährt optisch leicht durch die Rollen. In echt gibt dort der Gummi nach.

## Gondeln garagieren (Bergstation)

Vom Umlaufrad führt eine Rampe in den Raum unter der Halle. Dort hängen sechs Gleise mit je neun Plätzen an der Decke, zusammen Platz für 54 Gondeln. 24 Gondeln sind zum Zeigen schon parkiert.

- **Weichen:** `SM_Berg_Weiche_1` bis `_6`, je drei bewegliche Glieder und zwei Verriegelungsbolzen (`_4` und `_5`). Ablauf in der Sequenz: Bolzen entriegelt, Schiene schwenkt weich, dockt am Anschlag an, Bolzen der neuen Stellung verriegelt. Dauer 4,5 Sekunden. `LS_Berg_Weiche_n` stellt die Weiche um: Anfang ist die normale Stellung, Ende ist umgestellt. Nach dem Abspielen bleibt die Weiche in der Endstellung, zurück geht es mit **Play Reverse**. Das gilt auch für Türen und Tore. Weiche 1 schickt eine Gondel in die Garage, die Weichen 2 bis 6 wählen das Gleis.
- **Daten:** `garagierung` in `Bergstation_station.json` enthält je Gleis die nötigen Weichenstellungen und die Punkte der Fahrt, dazu alle Plätze.
- **Im Level:** `GLEIS_<n>_<i>` sind die Fahrpunkte der Klemme, `GONDELPLATZ_*` die Plätze mit den Tags `FREI` oder `BELEGT`. Die parkierten Gondeln hängen dort (`Parkiert_*`).
- Das Skript, das Gondeln hinein und hinaus fährt, ist nicht enthalten.

## Steuerkabine

- `SM_*_Leitstand_Tuer` dreht um das Scharnier, `LS_*_Leitstand_Tuer` öffnet sie um 88 Grad nach innen.
- `SM_*_Leitstand_Stuhl` ist ein eigenes Teil und lässt sich drehen.
- Taster, Schalter und Not-Halt sind modelliert, haben aber keine Funktion. Leuchtende Taster nutzen `MI_Taster<Farbe>An`, dunkle `MI_Taster<Farbe>`.

## Bildschirme

Alle Platzhalter heissen `SM_Tal_Bildschirm_*` und `SM_Berg_Bildschirm_*`. Sie hängen innen und aussen, stehen als Stele vor dem Eingang und liegen im Leitstand (`SM_*_Leitstand_1` bis `_3`). In jeder Gondel hängt ein weiterer im Kabinen-Mesh. Der Materialslot `M_BildschirmLeer` hat eine einzelne Bildfläche mit UV von 0 bis 1: dort ein eigenes Material mit Media Texture, Bild oder Render Target einsetzen.

## Bewegliche Teile

Für jede Bewegung gibt es eine Level Sequence `LS_*`: Schiebetüren, Schwenktore, Drehkreuze, Schranken, Garagentore, Weichen, Rollenbatterien und die Türen der Steuerkabinen. Sie werden vom Spiel aus abgespielt, zum Beispiel über einen Trigger.

## Parkplätze und Wege

- `SLOT_*`: ein Zielpunkt je Parkplatz, mit Kennung, Typ und `FREI` als Actor-Tags.
- `WP_*` und `ZONE_*`: Wegpunkte und Bereiche für Figuren. Sie sind nicht im Spiel getestet.

## Schiebetüren

- Jede Station hat zwei Schiebetüren mit je zwei Glasflügeln: `SM_*_Schiebetuer_<n>_L` und `_R`. Im Tagesbetrieb stehen sie offen, so ist auch das Level gebaut.
- `LS_*_Schiebetuer_<n>` fährt von zu nach offen (1,6 Sekunden). **Play** öffnet, **Play Reverse** schliesst.
- `TRIGGER_SCHIEBETUER_<n>` ist eine Trigger Box vor und hinter der Tür. In ihren Tags stehen der Name der Sequenz und der Zustand am Anfang (`OFFEN` oder `ZU`). Soll die Tür auf Personen reagieren: bei Begin Overlap **Play**, bei End Overlap **Play Reverse**, sobald niemand mehr in der Box steht. Dieser Blueprint ist nicht enthalten.
- `LS_*_Schwenktor` öffnet das breite Glastor neben den Drehkreuzen für Rollstuhl, Kinderwagen und Personal. Es ist am Anfang zu.

## Wege und Warteschlangen für Figuren

Der Weg zur Gondel und der Weg hinaus laufen auf verschiedenen Seiten der Halle, getrennt durch Gurtpfosten. Zur Gondel zeigt in der Talstation `UPHILL`, in der Bergstation `DOWNHILL`. Hinaus zeigt überall `EXIT` in Grün.

- **Ablauf:** `ablauf` in `<Station>_npc_wege.json` nennt Schritt für Schritt, welche Wege und welche Warteschlange eine Figur nimmt, vom Ankommen bis zum Hinausgehen.
- **Warteplätze:** `QUEUE_<Schlange>_<nn>`, Platz 01 ist vorne. Der Actor schaut in Laufrichtung. Tags: `QUEUE`, Name der Schlange, Nummer, `FREI`.

| Schlange | Plätze Tal | Plätze Berg |
|---|---|---|
| `TICKETS` | 20 | 8 |
| `DREHKREUZE` | 34 | 33 |
| `GONDEL_SPUR_A`, `GONDEL_SPUR_B` | je 5 | je 7 |
| `GONDEL_EINSTIEG` | 10 | 10 |

- **So rückt die Schlange auf:** Eine Figur stellt sich auf den hintersten freien Platz, der direkt an die Schlange anschliesst, und setzt ihn auf `BELEGT`. Wird der Platz davor frei, geht sie einen Platz vor.
- Auf dem offenen Vorplatz der Talstation kreuzt der Ausgang einmal den Weg vom Parkplatz. Dort im NavMesh die Figuren einander ausweichen lassen (**RVO** oder **Detour Crowd**).
- `python3 pruefe_stationen.py Talstation.blend` prüft alle Wege: Boden vorhanden, keine zu hohe Stufe, 50 cm freie Breite, Abstand der Warteplätze, Kreuzungen mit dem Ausgang. Braucht Python mit dem Paket `bpy`.

**Die Figuren kennen die Route nicht von selbst.** Im Level liegen nur die Punkte. Ein Skript, das die Figuren bewegt, ist nicht enthalten. So wird es in Blueprint angeschlossen:

1. Ein **Nav Mesh Bounds Volume** über die ganze Station ziehen, Höhe bis über den Bahnsteig. Mit Taste P prüfen, ob Böden, Treppen und Rampen grün sind. Das Importskript legt kein Volume an.
2. Ein Character-Blueprint mit **AI Controller** anlegen, **Auto Possess AI** auf `Placed in World or Spawned`.
3. Wege über Tags suchen, nicht über den Actor-Namen, denn den Namen gibt es im fertigen Spiel nicht. **Get All Actors of Class with Tag** (Klasse `TargetPoint`, Tag zum Beispiel `EINGANG_1_Rampe`) liefert alle Punkte eines Weges. Nach dem dritten Tag sortieren, das ist die Nummer (von 0 an).
4. Die Punkte nacheinander mit **AI MoveTo** anlaufen, **Acceptance Radius** etwa 30.
5. Die Reihenfolge der Wege steht in `ablauf`. Für einen ersten Test in der Talstation: `EINGANG_1_Rampe`, `MIT_TICKET_zur_Treppe`, `TREPPE_1_links`, `SCHLANGE_Drehkreuze`, `DREHKREUZ_1`, `EINSTIEG_Spur_A`. In der Bergstation: `EINGANG_Plateau`, `MIT_TICKET_zur_Schlange`, `SCHLANGE_Drehkreuze`, `DREHKREUZ_1`, `EINSTIEG_Spur_A`.
6. Beim Durchgehen am Drehkreuz dessen Sequenz `LS_*_Drehkreuz_<n>` abspielen. Zwischen den Wegen die Warteplätze einbauen, wie oben beschrieben.

## Innendetails nur aus der Nähe

Tassen, Bücher, Rucksäcke, Steckdosen, Bürostühle und ähnliche Teile sind in Zonen zusammengefasst (`SM_*_Nah_<Zone>`).

- **Sichtweite:** Ab 22 m Entfernung werden sie nicht gezeichnet. Den Wert `NAH_CM` oben in `ue_import.py` ändern oder am Actor **Desired Max Draw Distance**.
- **Speicher:** Damit sie auch erst bei Annäherung geladen werden, im Fenster **Levels** beim Unterlevel `L_<Station>_Innendetail` **Initially Loaded** und **Initially Visible** ausschalten. Dann eine Trigger Box um die Station legen und **Load Stream Level** und **Unload Stream Level** aufrufen. Nach dem Import ist das Unterlevel immer geladen, damit ohne Blueprint nichts fehlt.
- Lüftungsrohre, Kabelbahnen, Uhr und Schliessfächer sieht man von weitem, sie gehören deshalb zur Station.

## Leistung

- Feste Teile nutzen Nanite. Glas und Teile ohne Nanite haben eine einfache zweite Stufe, sofern das etwas spart.
- Kleine Teile werden ab einer Entfernung ausgeblendet (Drehkreuze ab 60 m, Fassadendetails ab 120 m).
- Zu dunkel oder zu hell: Belichtung im PostProcessVolume ändern. Zu langsam: zuerst die Lampen reduzieren.

## Materialien

Alle Materialien sind Instanzen (`MI_*`) weniger Grundmaterialien. Farbe, Glanz und Rauheit lassen sich in der Instanz ändern. Eigene Änderungen an einer Instanz bleiben bei einem erneuten Import erhalten.

Das Glas spiegelt nur schwach. In `MI_Glas*` ändern: `Spiegelung` (Stärke), `Deckung` (Sicht von vorne) und `DeckungRand` (Sicht von der Seite).

Die Sitzkissen nutzen `MI_Leder`, die Rückenpolster `MI_StoffSeite`, die rote Naht `MI_Naht`. Das Gewebe wird aus Fäden berechnet, ohne Textur. In `MI_StoffSeite` ändern: `Faden` (Fadenbreite in mm), `Relief` (Tiefe in mm), `Falten`, `Flaum` und die Farben `A` und `B2`.

## Neu bauen

`bash run_modern.sh` baut alles neu und exportiert es, `bash run_modern.sh gondel`, `stuetzen`, `tal` oder `berg` nur ein Paket. Bilder entstehen mit `render.py`.
