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
| Online guide (website) | <https://faustinopalma.github.io/mindstorms-vicky/en/> |
| Printable A4 booklet (PDF) | [English](../docs/print/vicky-robot-kit-en.pdf) · [中文](../docs/print/vicky-robot-kit-zh.pdf) |
| User guide: how each device works, testing, programming, projects | [EV3-NXT-Guide.md](EV3-NXT-Guide.md) |
| Seventeen BrickCode example programs (comments in Chinese, English and Italian) | [../examples/](../examples/) |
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
3. **Gear icon → Extensions**, paste `https://github.com/faustinopalma/mindstorms-vicky`, press Enter and click the **nxt-ultrasonic** card. The NXT ultrasonic, touch, light and sound blocks appear in a new **NXT** category.
4. Build the program, click **Download**, connect the brick by USB and copy the `.uf2` file to the **EV3** drive. The program starts by itself when the copy is complete.

### Examples

To use an example: create a project, add the extension, switch to **JavaScript**, replace the code with the content of the file, then switch back to **Blocks**.

| File | What it does | Ports |
|---|---|---|
| [01-motor-check.ts](../examples/01-motor-check.ts) | Press the centre button: A, B, C, D turn one rotation each | A B C D |
| [02-sensor-dashboard.ts](../examples/02-sensor-dashboard.ts) | Brick explorer: shows every sensor value on the screen (also to find thresholds); the brick buttons turn each motor | 1 2 3 4 A B C D |
| [03-bumper.ts](../examples/03-bumper.ts) | Drives until it bumps into something, then beeps, backs up and turns | B C 3 |
| [04-obstacle-avoider.ts](../examples/04-obstacle-avoider.ts) | Stops, backs up and turns when an obstacle is closer than 20 cm | B C 2 |
| [05-clap-start.ts](../examples/05-clap-start.ts) | One clap starts the robot, the next one stops it | B C 4 |
| [06-line-follower.ts](../examples/06-line-follower.ts) | Follows the edge of a black line | B C 1 |
| [07-distance-alarm.ts](../examples/07-distance-alarm.ts) | Red light and beep when a hand comes closer than 15 cm, green when it moves away | 2 |

Run 01 and 02 first to check every motor and sensor.

#### More projects

★ = no building, ★★ = small build, ★★★ = build a robot. The comments at the top of each file explain how to build and play.

| File | Project | Level | Ports |
|---|---|---|---|
| [08-theremin.ts](../examples/08-theremin.ts) | Theremin: move a hand above the ultrasonic sensor to play notes, higher when further away; touch switches the sound on and off | ★ | 2 3 |
| [09-reaction-game.ts](../examples/09-reaction-game.ts) | Reaction game: press the touch sensor when the light turns green; shows your time and the best time | ★ | 3 |
| [10-clap-o-meter.ts](../examples/10-clap-o-meter.ts) | Clap-o-meter: a needle on motor A shows how loud the sound is, with a bar and a record on the screen | ★★ | A 4 |
| [11-remote-control-car.ts](../examples/11-remote-control-car.ts) | Remote control car: turn motor D (speed) and motor A (steering) by hand to drive; stops by itself in front of an obstacle | ★★★ | A B C D 2 3 |
| [12-secret-treasure-box.ts](../examples/12-secret-treasure-box.ts) | Secret treasure box: three claps within 3 seconds open the lid with motor A; touch closes it | ★★ | A 3 4 |
| [13-robot-pet.ts](../examples/13-robot-pet.ts) | Robot pet: follows your hand, shows its mood with eyes on the screen, purrs when touched, spins when you clap | ★★★ | B C 2 3 4 |
| [14-radar.ts](../examples/14-radar.ts) | Radar: motor A sweeps the ultrasonic sensor, draws a map of the room on the screen and points at the closest object | ★★ | A 2 |
| [15-sumo.ts](../examples/15-sumo.ts) | Sumo robot: finds the opponent in a ring and pushes it out, backs off at the black edge | ★★★ | B C 1 2 3 |
| [16-drawing-robot.ts](../examples/16-drawing-robot.ts) | Drawing robot: a pen on the back of the car; choose flower, spiral, waves or surprise with the arrow buttons | ★★★ | B C (A optional) |
| [17-sorting-machine.ts](../examples/17-sorting-machine.ts) | Sorting machine: the light sensor tells white bricks from black ones, motor A pushes them to two sides and counts them | ★★ | A 1 3 |

**Large text on the screen.** The extension adds three blocks under **Brick → Screen**: `show large string`, `show large number` and `show large value`. They write in letters twice as big: 6 lines of 14 characters, readable from a distance. The examples use them. The normal `show string` block has 12 lines of 29 characters, for when more text is needed.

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

**Large text.** The extension also adds three blocks under **Brick → Screen** that write in letters twice as big (6 lines of 14 characters):

| Block | JavaScript |
|---|---|
| `show large string "Hello" at line 1` | `brick.showLargeString("Hello", 1)` |
| `show large number 0 at line 1` | `brick.showLargeNumber(0, 1)` |
| `show large value "light" = 0 at line 1` | `brick.showLargeValue("light", 0, 1)` |

**Releasing a new version.** BrickCode loads the latest Git tag of the extension. After a change, increase `version` in [pxt.json](../pxt.json) and push a matching tag (for example `v1.0.2`).

**Updating the website and PDFs.** [site/build.py](../site/build.py) generates the GitHub Pages site (`docs/`) and the booklets from the texts in [site/content.py](../site/content.py), the example programs and the README tables. Run `.venv\Scripts\python.exe site\build.py --pdf` (needs the Python packages `markdown` and `segno`; Microsoft Edge prints the PDFs).

### Licence

Code: [MIT](../LICENSE). Device images from the Pybricks documentation (<https://github.com/pybricks/pybricks-api>), MIT licence, © The Pybricks Authors. LEGO® and MINDSTORMS® are trademarks of the LEGO Group, which is not associated with this project.

---

## Italiano

Un set robotico LEGO MINDSTORMS per Vicky: un mattoncino EV3 con quattro motori e i sensori di contatto, luce, suono e ultrasuoni della generazione NXT precedente. Il repository contiene una guida, programmi di esempio e un'estensione che aggiunge a BrickCode il sensore a ultrasuoni NXT.

### Contenuto

| Cosa | Dove |
|---|---|
| Guida online (sito) | <https://faustinopalma.github.io/mindstorms-vicky/it/> |
| Libretto A4 da stampare (PDF) | [Italiano](../docs/print/vicky-robot-kit-it.pdf) · [中文](../docs/print/vicky-robot-kit-zh.pdf) |
| Guida: come funziona ogni dispositivo, prove, programmazione, progetti | [Guida-EV3-NXT.md](Guida-EV3-NXT.md) |
| Diciassette programmi di esempio per BrickCode (commenti in cinese, inglese e italiano) | [../examples/](../examples/) |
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
3. **Icona a ingranaggio → Extensions**, incolla `https://github.com/faustinopalma/mindstorms-vicky`, premi Invio e fai clic sulla scheda **nxt-ultrasonic**. I blocchi NXT per ultrasuoni, contatto, luce e suono compaiono nella nuova categoria **NXT**.
4. Costruisci il programma, fai clic su **Download**, collega il mattoncino via USB e copia il file `.uf2` sull'unità **EV3**. Finita la copia, il programma parte da solo.

### Esempi

Per usare un esempio: crea un progetto, aggiungi l'estensione, passa a **JavaScript**, sostituisci il codice con il contenuto del file e torna a **Blocchi**.

| File | Cosa fa | Porte |
|---|---|---|
| [01-motor-check.ts](../examples/01-motor-check.ts) | Premi il pulsante centrale: A, B, C, D fanno un giro ciascuno | A B C D |
| [02-sensor-dashboard.ts](../examples/02-sensor-dashboard.ts) | Esploratore del mattoncino: mostra sullo schermo i valori di tutti i sensori (serve anche a trovare le soglie); i pulsanti del mattoncino fanno girare ogni motore | 1 2 3 4 A B C D |
| [03-bumper.ts](../examples/03-bumper.ts) | Va avanti finché urta qualcosa, poi suona, torna indietro e gira | B C 3 |
| [04-obstacle-avoider.ts](../examples/04-obstacle-avoider.ts) | Si ferma, torna indietro e gira quando un ostacolo è a meno di 20 cm | B C 2 |
| [05-clap-start.ts](../examples/05-clap-start.ts) | Un battito di mani lo fa partire, il successivo lo ferma | B C 4 |
| [06-line-follower.ts](../examples/06-line-follower.ts) | Segue il bordo di una linea nera | B C 1 |
| [07-distance-alarm.ts](../examples/07-distance-alarm.ts) | Luce rossa e suono quando una mano si avvicina a meno di 15 cm, verde quando si allontana | 2 |

Conviene partire da 01 e 02 per controllare tutti i motori e i sensori.

#### Altri progetti

★ = senza costruzioni, ★★ = piccola costruzione, ★★★ = costruire un robot. I commenti all'inizio di ogni file spiegano come costruire e come giocare.

| File | Progetto | Livello | Porte |
|---|---|---|---|
| [08-theremin.ts](../examples/08-theremin.ts) | Theremin: muovendo la mano sopra il sensore a ultrasuoni si suonano note, più acute allontanandosi; il contatto accende e spegne il suono | ★ | 2 3 |
| [09-reaction-game.ts](../examples/09-reaction-game.ts) | Gioco dei riflessi: premi il sensore di contatto quando la luce diventa verde; mostra il tuo tempo e il record | ★ | 3 |
| [10-clap-o-meter.ts](../examples/10-clap-o-meter.ts) | Applausometro: una lancetta sul motore A indica quanto è forte il suono, con barra e record sullo schermo | ★★ | A 4 |
| [11-remote-control-car.ts](../examples/11-remote-control-car.ts) | Auto radiocomandata: si guida girando a mano il motore D (velocità) e il motore A (sterzo); davanti a un ostacolo si ferma da sola | ★★★ | A B C D 2 3 |
| [12-secret-treasure-box.ts](../examples/12-secret-treasure-box.ts) | Scrigno segreto: tre battiti di mani entro 3 secondi aprono il coperchio con il motore A; il contatto lo richiude | ★★ | A 3 4 |
| [13-robot-pet.ts](../examples/13-robot-pet.ts) | Robot cucciolo: segue la mano, mostra l'umore con gli occhi sullo schermo, fa le fusa se lo tocchi, gira su se stesso quando batti le mani | ★★★ | B C 2 3 4 |
| [14-radar.ts](../examples/14-radar.ts) | Radar: il motore A fa ruotare il sensore a ultrasuoni, disegna la mappa della stanza sullo schermo e punta l'oggetto più vicino | ★★ | A 2 |
| [15-sumo.ts](../examples/15-sumo.ts) | Robot sumo: cerca l'avversario nel ring e lo spinge fuori, arretra quando vede il bordo nero | ★★★ | B C 1 2 3 |
| [16-drawing-robot.ts](../examples/16-drawing-robot.ts) | Robot disegnatore: un pennarello sul retro dell'auto; con le frecce si sceglie fiore, spirale, onde o sorpresa | ★★★ | B C (A facoltativo) |
| [17-sorting-machine.ts](../examples/17-sorting-machine.ts) | Smistatore: il sensore di luce distingue i mattoncini bianchi dai neri, il motore A li spinge da due lati diversi e li conta | ★★ | A 1 3 |

**Testo grande sullo schermo.** L'estensione aggiunge tre blocchi in **Brick → Screen**: `show large string`, `show large number` e `show large value` (in italiano: *mostra testo grande*, *mostra numero grande*, *mostra valore grande*). Scrivono con lettere grandi il doppio: 6 righe da 14 caratteri, leggibili anche da lontano. Gli esempi li usano. Il blocco normale `show string` ha 12 righe da 29 caratteri, utile quando serve più testo.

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

**Testo grande.** L'estensione aggiunge anche tre blocchi in **Brick → Screen** che scrivono con lettere grandi il doppio (6 righe da 14 caratteri):

| Blocco | JavaScript |
|---|---|
| `mostra testo grande "Hello" alla riga 1` | `brick.showLargeString("Hello", 1)` |
| `mostra numero grande 0 alla riga 1` | `brick.showLargeNumber(0, 1)` |
| `mostra valore grande "light" = 0 alla riga 1` | `brick.showLargeValue("light", 0, 1)` |

**Pubblicare una nuova versione.** BrickCode carica l'ultimo tag Git dell'estensione. Dopo una modifica, aumenta `version` in [pxt.json](../pxt.json) e pubblica un tag corrispondente (per esempio `v1.0.2`).

**Aggiornare il sito e i PDF.** [site/build.py](../site/build.py) genera il sito GitHub Pages (`docs/`) e i libretti a partire dai testi in [site/content.py](../site/content.py), dai programmi di esempio e dalle tabelle dei README. Esegui `.venv\Scripts\python.exe site\build.py --pdf` (servono i pacchetti Python `markdown` e `segno`; i PDF li stampa Microsoft Edge).

### Licenza

Codice: [MIT](../LICENSE). Immagini dei dispositivi tratte dalla documentazione Pybricks (<https://github.com/pybricks/pybricks-api>), licenza MIT, © The Pybricks Authors. LEGO® e MINDSTORMS® sono marchi del Gruppo LEGO, che non è collegato a questo progetto.
