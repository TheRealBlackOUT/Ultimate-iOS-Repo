# Ultimate iOS Repo

Eine zusammengeführte AltStore-kompatible App-Quelle für Ksign und Feather.

## Repo hinzufügen

Kopiere diese URL und füge sie in der App als **Source/Quelle** hinzu:

```text
https://raw.githubusercontent.com/TheRealBlackOUT/Ultimate-iOS-Repo/main/ultimate.json
```

### Ksign

1. Öffne Ksign und gehe zum Bereich **Sources** bzw. **Quellen**.
2. Tippe auf **+** oder **Add Source**.
3. Füge die URL oben ein und bestätige das Hinzufügen.
4. Öffne die Quelle, um die enthaltenen Apps anzusehen und eine App auszuwählen.

### Feather

1. Öffne Feather und gehe zu **Sources** bzw. **Quellen**.
2. Tippe auf **+** und wähle **Add Source**.
3. Füge die URL oben ein und bestätige.
4. Öffne die hinzugefügte Quelle, um Apps daraus zu installieren.

Die Beschriftungen können je nach App-Version leicht abweichen. Die Repo-URL ist dieselbe für beide Apps.

## Über die Quelle

Die Datei [`ultimate.json`](ultimate.json) kombiniert App-Einträge aus den in
[`sources.txt`](sources.txt) aufgelisteten HTTPS-Quellen. Apps werden anhand
 ihrer `bundleIdentifier` dedupliziert; bei mehreren Treffern bleibt der
Eintrag aus der zuerst aufgeführten Quelle erhalten. [`app-sources.json`](app-sources.json)
zeigt die Hauptquelle und weitere Fundstellen jeder App.

Die GitHub Action aktualisiert die Repo wöchentlich und kann auch manuell
 gestartet werden. Erfolgreich abgerufene Quellen werden auch dann eingebaut,
wenn andere Quellen nicht erreichbar oder fehlerhaft sind. Der Abrufstatus
steht in [`source-status.json`](source-status.json); `complete: false`
bedeutet, dass mindestens eine Quelle beim letzten Lauf fehlgeschlagen ist.
Quellen ohne ein AltStore-kompatibles `apps`-Array werden zwar erfasst,
liefern aber keine App-Einträge für die zusammengeführte Repo.
