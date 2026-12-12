# mindstorms-vicky – English · Italiano

[中文版 → ../README.md](../README.md)

- [English](#english)
- [Italiano](#italiano)

---

## English

A LEGO MINDSTORMS robot kit for Vicky: one EV3 brick plus four motors and the touch, light, sound and ultrasonic sensors from the previous NXT generation. The repository contains a user guide, example programs and an extension that adds the NXT ultrasonic sensor to BrickCode.

### Contents

| Item | Location |
|---|---|
| User guide: how each device works, testing, programming, projects | [EV3-NXT-Guide.md](EV3-NXT-Guide.md) |
| Seven BrickCode example programs (comments in Chinese, English and Italian) | [../examples/](../examples/) |
| BrickCode extension *nxt-ultrasonic* | repository root ([nxt-ultrasonic.ts](../nxt-ultrasonic.ts)) |
| Brick firmware updater (Windows) | [../tools/Update-EV3-Firmware.ps1](../tools/Update-EV3-Firmware.ps1) |

### Quick start

1. **Wiring** (used by the guide and the examples):

   | Port | Device | Port | Device |
   |---|---|---|---|
   | A | Extra motor | 1 | Light sensor |
   | B | Left drive motor | 2 | Ultrasonic sensor |
   | C | Right drive motor | 3 | Touch sensor |
   | D | Extra motor | 4 | Sound sensor |

2. Open [brickcode.org](https://brickcode.org) in Edge or Chrome and click **New Project**.
3. **Gear icon → Extensions**, paste `https://github.com/faustinopalma/mindstorms-vicky`, press Enter and click the **nxt-ultrasonic** card. The NXT ultrasonic, touch, light and sound blocks appear under **Sensors → NXT**.
4. Build the program, click **Download**, connect the brick by USB and copy the `.uf2` file to the **EV3** drive. The program starts by itself when the copy is complete.

### Examples

To use an example: create a project, add the extension, switch to **JavaScript**, replace the code with the content of the file, then switch back to **Blocks**.

| File | What it does | Ports |
|---|---|---|
| [01-motor-check.ts](../examples/01-motor-check.ts) | Press the centre button: A, B, C, D turn one rotation each | A B C D |
| [02-sensor-dashboard.ts](../examples/02-sensor-dashboard.ts) | Shows every sensor value on the screen; use it to find thresholds | 1 2 3 4 |
| [03-bumper.ts](../examples/03-bumper.ts) | Drives until it bumps into something, then beeps, backs up and turns | B C 3 |
| [04-obstacle-avoider.ts](../examples/04-obstacle-avoider.ts) | Stops, backs up and turns when an obstacle is closer than 20 cm | B C 2 |
| [05-clap-start.ts](../examples/05-clap-start.ts) | One clap starts the robot, the next one stops it | B C 4 |
| [06-line-follower.ts](../examples/06-line-follower.ts) | Follows the edge of a black line | B C 1 |
| [07-distance-alarm.ts](../examples/07-distance-alarm.ts) | Red light and beep when a hand comes closer than 15 cm, green when it moves away | 2 |

### NXT ultrasonic extension

BrickCode includes blocks for the NXT touch, light and sound sensors, but not for the NXT ultrasonic sensor. This extension adds them and loads the other three NXT sensor extensions, so one extension covers the whole kit.

| Block | JavaScript | Use |
|---|---|---|
| `nxt ultrasonic 2 distance` | `sensors.nxtUltrasonic2.distance()` | Distance in cm (0–255; 255 = nothing in range) |
| `on nxt ultrasonic 2 object near` | `sensors.nxtUltrasonic2.onEvent(NXTUltrasonicSensorEvent.ObjectNear, () => {})` | Runs when something comes closer than the threshold |
| `on nxt ultrasonic 2 object detected` | `sensors.nxtUltrasonic2.onEvent(NXTUltrasonicSensorEvent.ObjectDetected, () => {})` | Runs when the distance changes (something moves in front of the sensor) |
| `pause until nxt ultrasonic 2 object near` | `sensors.nxtUltrasonic2.pauseUntil(NXTUltrasonicSensorEvent.ObjectNear)` | Waits until something is near |
| `set nxt ultrasonic 2 object near to 20` | `sensors.nxtUltrasonic2.setThreshold(NXTUltrasonicSensorEvent.ObjectNear, 20)` | Sets the threshold in cm |

- The sensor works on any input port (`nxtUltrasonic1` … `nxtUltrasonic4`).
- Blocks are available in English, Simplified Chinese and Italian.
- Tested on a real EV3 brick (firmware V1.10E): readings match the EV3 built-in software and update about every 100 ms.
- In the simulator, the slider under the sensor changes the distance.

**Releasing a new version.** BrickCode loads the latest Git tag of the extension. After a change, increase `version` in [pxt.json](../pxt.json) and push a matching tag (for example `v1.0.2`).

### Licence

Code: [MIT](../LICENSE). Device images from the Pybricks documentation (<https://github.com/pybricks/pybricks-api>), MIT licence, © The Pybricks Authors. LEGO® and MINDSTORMS® are trademarks of the LEGO Group, which is not associated with this project.

---

## Italiano

Un set robotico LEGO MINDSTORMS per Vicky: un mattoncino EV3 con quattro motori e i sensori di contatto, luce, suono e ultrasuoni della generazione NXT precedente. Il repository contiene una guida, programmi di esempio e un'estensione che aggiunge a BrickCode il sensore a ultrasuoni NXT.

### Contenuto

| Cosa | Dove |
|---|---|
| Guida: come funziona ogni dispositivo, prove, programmazione, progetti | [Guida-EV3-NXT.md](Guida-EV3-NXT.md) |
| Sette programmi di esempio per BrickCode (commenti in cinese, inglese e italiano) | [../examples/](../examples/) |
| Estensione BrickCode *nxt-ultrasonic* | radice del repository ([nxt-ultrasonic.ts](../nxt-ultrasonic.ts)) |
| Aggiornamento firmware del mattoncino (Windows) | [../tools/Update-EV3-Firmware.ps1](../tools/Update-EV3-Firmware.ps1) |

### Per cominciare

1. **Collegamenti** (usati dalla guida e dagli esempi):

   | Porta | Dispositivo | Porta | Dispositivo |
   |---|---|---|---|
   | A | Motore aggiuntivo | 1 | Sensore di luce |
   | B | Motore ruota sinistra | 2 | Sensore a ultrasuoni |
   | C | Motore ruota destra | 3 | Sensore di contatto |
   | D | Motore aggiuntivo | 4 | Sensore di suono |

2. Apri [brickcode.org](https://brickcode.org) in Edge o Chrome e fai clic su **New Project**.
3. **Icona a ingranaggio → Extensions**, incolla `https://github.com/faustinopalma/mindstorms-vicky`, premi Invio e fai clic sulla scheda **nxt-ultrasonic**. I blocchi NXT per ultrasuoni, contatto, luce e suono compaiono in **Sensori → NXT**.
4. Costruisci il programma, fai clic su **Download**, collega il mattoncino via USB e copia il file `.uf2` sull'unità **EV3**. Finita la copia, il programma parte da solo.

### Esempi

Per usare un esempio: crea un progetto, aggiungi l'estensione, passa a **JavaScript**, sostituisci il codice con il contenuto del file e torna a **Blocchi**.

| File | Cosa fa | Porte |
|---|---|---|
| [01-motor-check.ts](../examples/01-motor-check.ts) | Premi il pulsante centrale: A, B, C, D fanno un giro ciascuno | A B C D |
| [02-sensor-dashboard.ts](../examples/02-sensor-dashboard.ts) | Mostra sullo schermo i valori di tutti i sensori; serve a trovare le soglie | 1 2 3 4 |
| [03-bumper.ts](../examples/03-bumper.ts) | Va avanti finché urta qualcosa, poi suona, torna indietro e gira | B C 3 |
| [04-obstacle-avoider.ts](../examples/04-obstacle-avoider.ts) | Si ferma, torna indietro e gira quando un ostacolo è a meno di 20 cm | B C 2 |
| [05-clap-start.ts](../examples/05-clap-start.ts) | Un battito di mani lo fa partire, il successivo lo ferma | B C 4 |
| [06-line-follower.ts](../examples/06-line-follower.ts) | Segue il bordo di una linea nera | B C 1 |
| [07-distance-alarm.ts](../examples/07-distance-alarm.ts) | Luce rossa e suono quando una mano si avvicina a meno di 15 cm, verde quando si allontana | 2 |

### Estensione per gli ultrasuoni NXT

BrickCode ha i blocchi per i sensori NXT di contatto, luce e suono, ma non per quello a ultrasuoni. Questa estensione li aggiunge e carica anche le estensioni degli altri tre sensori NXT, così una sola estensione copre tutto il set.

| Blocco | JavaScript | A cosa serve |
|---|---|---|
| `nxt ultrasonic 2 distance` | `sensors.nxtUltrasonic2.distance()` | Distanza in cm (0–255; 255 = niente a portata) |
| `on nxt ultrasonic 2 object near` | `sensors.nxtUltrasonic2.onEvent(NXTUltrasonicSensorEvent.ObjectNear, () => {})` | Si attiva quando qualcosa si avvicina oltre la soglia |
| `on nxt ultrasonic 2 object detected` | `sensors.nxtUltrasonic2.onEvent(NXTUltrasonicSensorEvent.ObjectDetected, () => {})` | Si attiva quando la distanza cambia (qualcosa si muove davanti al sensore) |
| `pause until nxt ultrasonic 2 object near` | `sensors.nxtUltrasonic2.pauseUntil(NXTUltrasonicSensorEvent.ObjectNear)` | Aspetta che qualcosa sia vicino |
| `set nxt ultrasonic 2 object near to 20` | `sensors.nxtUltrasonic2.setThreshold(NXTUltrasonicSensorEvent.ObjectNear, 20)` | Imposta la soglia in cm |

- Il sensore funziona su qualunque porta di ingresso (`nxtUltrasonic1` … `nxtUltrasonic4`).
- I blocchi sono disponibili in inglese, cinese semplificato e italiano.
- Provato su un mattoncino EV3 reale (firmware V1.10E): le letture coincidono con quelle del software EV3 integrato e si aggiornano circa ogni 100 ms.
- Nel simulatore il cursore sotto il sensore cambia la distanza.

**Pubblicare una nuova versione.** BrickCode carica l'ultimo tag Git dell'estensione. Dopo una modifica, aumenta `version` in [pxt.json](../pxt.json) e pubblica un tag corrispondente (per esempio `v1.0.2`).

### Licenza

Codice: [MIT](../LICENSE). Immagini dei dispositivi tratte dalla documentazione Pybricks (<https://github.com/pybricks/pybricks-api>), licenza MIT, © The Pybricks Authors. LEGO® e MINDSTORMS® sono marchi del Gruppo LEGO, che non è collegato a questo progetto.
