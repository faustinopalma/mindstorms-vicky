# LEGO MINDSTORMS EV3 con motori e sensori NXT – Guida all'uso

![Il mattoncino EV3, un motore NXT e i quattro sensori NXT](../guide/images/kit-overview.png)

In questa guida trovi i componenti del kit: un **mattoncino EV3** (il computer del robot) e sei dispositivi **NXT**, la generazione MINDSTORMS precedente. Per ciascuno vediamo come funziona, come si collega, come provarlo senza programmare e come usarlo nei programmi.

## Indice

1. [Cosa c'è nel set](#1-cosa-cè-nel-set)
2. [Il mattoncino EV3](#2-il-mattoncino-ev3)
3. [Collegare motori e sensori](#3-collegare-motori-e-sensori)
4. [I servomotori NXT (×4)](#4-i-servomotori-nxt-4)
5. [Sensore di contatto](#5-sensore-di-contatto)
6. [Sensore di luce](#6-sensore-di-luce)
7. [Sensore di suono](#7-sensore-di-suono)
8. [Sensore a ultrasuoni (distanza)](#8-sensore-a-ultrasuoni-distanza)
9. [Provare tutto senza programmare](#9-provare-tutto-senza-programmare)
10. [Programmare il robot](#10-programmare-il-robot)
11. [Primi progetti](#11-primi-progetti)
12. [Problemi comuni e manutenzione](#12-problemi-comuni-e-manutenzione)

---

## 1. Cosa c'è nel set

| Immagine | Dispositivo | Codice LEGO | A cosa serve |
|---|---|---|---|
| ![](../guide/images/ev3-brick.png) | Mattoncino intelligente EV3 | 45500 | Il computer del robot: esegue i programmi, legge i sensori, comanda i motori |
| ![](../guide/images/nxt-motor.png) | Servomotore interattivo NXT (×4) | 9842 | Fa girare ruote, bracci e pinze e misura di quanto ha girato |
| ![](../guide/images/nxt-touch.png) | Sensore di contatto NXT | 9843 | Un pulsante: premuto o rilasciato |
| ![](../guide/images/nxt-light.png) | Sensore di luce NXT | 9844 | Misura la luminosità (superficie chiara o scura, luce della stanza) |
| ![](../guide/images/nxt-sound.png) | Sensore di suono NXT | 9845 | Misura quanto è forte il rumore intorno |
| ![](../guide/images/nxt-ultrasonic.png) | Sensore a ultrasuoni NXT | 9846 | Misura la distanza da un oggetto, come fanno i pipistrelli |

**NXT ed EV3 insieme.** Tutti i motori NXT e questi quattro sensori NXT funzionano sul mattoncino EV3 con gli stessi cavi, e il mattoncino li riconosce da solo.

---

## 2. Il mattoncino EV3

![Mattoncino EV3](../guide/images/ev3-brick.png)

### Cosa c'è dentro

- Un piccolo computer (processore ARM9 a 300 MHz con Linux), 64 MB di memoria e 16 MB di spazio per i file
- Uno schermo in bianco e nero (178 × 128 pixel) e un altoparlante
- Sei pulsanti e una luce di stato dietro i pulsanti
- **4 porte di ingresso (1, 2, 3, 4)** sul lato inferiore, per i sensori
- **4 porte di uscita (A, B, C, D)** sul lato superiore, per i motori
- Una **porta mini-USB** (lato superiore, scritta PC) per collegarlo al computer
- Una **porta USB** e uno **slot per scheda microSD** sul fianco
- Bluetooth integrato; Wi-Fi con una chiavetta USB opzionale

### Alimentazione

Il mattoncino funziona con **6 pile AA** oppure con la **batteria ricaricabile EV3** (45501). Vanno bene anche le stilo ricaricabili (NiMH), ma hanno una tensione più bassa e i motori girano un po' più lenti. Se il mattoncino resta fermo per settimane, togli le pile.

### Pulsanti

| Pulsante | Dove si trova | A cosa serve |
|---|---|---|
| Centrale (quadrato scuro) | Al centro | Accendere; confermare (OK); avviare un programma |
| Su / Giù / Sinistra / Destra | Intorno al centrale | Muoversi nei menu |
| Indietro | Piccolo tasto grigio in alto a sinistra, sotto lo schermo | Tornare indietro; fermare un programma; spegnere |

- **Accendere:** premi il pulsante centrale. L'avvio dura circa 30 secondi.
- **Spegnere:** dalla schermata principale premi **Indietro**, scegli **✓** e premi il pulsante centrale.
- **Fermare un programma:** premi **Indietro**.

### Luce di stato

| Colore | Significato |
|---|---|
| Verde fisso | Pronto |
| Verde pulsante | Un programma è in esecuzione |
| Arancione fisso | Pronto, ma c'è un avviso (per esempio pile scariche) |
| Arancione pulsante | Programma in esecuzione, con un avviso |
| Rosso fisso | In avvio, in aggiornamento o in spegnimento |
| Rosso pulsante | Occupato |

### Le schede del menu principale

In alto sullo schermo ci sono quattro schede:

1. **Esecuzioni recenti** – i programmi usati di recente
2. **Navigazione file** – tutti i programmi e i file nel mattoncino
3. **App del mattoncino** – strumenti già pronti: *Port View* (vista porte), *Motor Control* (controllo motori), *IR Control*, *Brick Program*, *Brick Datalog*
4. **Impostazioni** – volume, spegnimento automatico, Bluetooth, Wi-Fi e **Brick Info** (versione del firmware e memoria libera)

Sul mattoncino i nomi delle voci compaiono in inglese.

---

## 3. Collegare motori e sensori

- **I motori vanno nelle porte A, B, C, D.** **I sensori vanno nelle porte 1, 2, 3, 4.**
- Gli spinotti hanno la linguetta spostata da un lato ed entrano in un solo verso. Spingi fino al clic; per staccarli premi la linguetta.
- I vecchi cavi NXT e i nuovi cavi EV3 sono intercambiabili.

Uno schema di collegamento adatto alla maggior parte dei robot, usato anche in questa guida e negli [esempi](../examples/):

| Porta | Dispositivo |
|---|---|
| B | Motore ruota sinistra |
| C | Motore ruota destra |
| A | Motore aggiuntivo (braccio, pinza) |
| D | Motore aggiuntivo |
| 1 | Sensore di luce |
| 2 | Sensore a ultrasuoni |
| 3 | Sensore di contatto |
| 4 | Sensore di suono |

---

## 4. I servomotori NXT (×4)

![Motore NXT](../guide/images/nxt-motor.png)

### Come funziona

Dentro l'involucro bianco ci sono un piccolo motore elettrico e una serie di ingranaggi che fanno girare il mozzo arancione più lentamente ma con più forza. Il motore contiene anche un **sensore di rotazione**: un dischetto forato attraversato da un raggio di luce, che conta di quanto è girato il mozzo con la precisione di **1 grado**. Grazie a questo il mattoncino può dire "gira esattamente di 360 gradi" o "fai esattamente 2,5 giri", e può tenere due ruote alla stessa velocità perché il robot vada dritto.

- Velocità massima: circa 160–170 giri al minuto con pile cariche
- Il mozzo arancione ha un foro a croce al centro per gli assi e quattro fori per i perni intorno
- I fori sul corpo servono a fissare il motore al telaio del robot

### Come si usa

- Sull'EV3 il motore NXT si comporta come il **motore grande EV3** (*Large Motor*). In tutti i programmi scegli "large motor".
- Puoi comandarlo per **potenza o velocità** (per esempio 50 %), per **tempo** (2 secondi), per **gradi** (90°) o per **giri** (3 rotazioni).
- Alla fine del movimento puoi scegliere **freno** (*brake*: si ferma subito e tiene la posizione) oppure **folle** (*coast*: rallenta da solo).
- Per un veicolo usa due motori (B e C) e i blocchi "tank" o "steering", che li comandano insieme.

### Consigli

- Evita di tenere un motore bloccato a lungo, per esempio un robot che spinge contro il muro a tutta potenza: consuma le pile e scalda il motore.
- Se il robot gira in tondo invece di andare dritto, controlla che i due motori siano montati nello stesso verso. Se uno è montato a specchio, inverti il suo senso di rotazione nel programma.

---

## 5. Sensore di contatto

![Sensore di contatto](../guide/images/nxt-touch.png)

### Come funziona

La croce arancione è la punta di un pistoncino con una molla. Quando la spingi dentro chiude un interruttore elettrico. Il mattoncino legge due stati:

| Stato | Valore |
|---|---|
| Rilasciato | 0 |
| Premuto | 1 |

I programmi possono anche riconoscere un **colpetto** (*bumped*): premuto e subito rilasciato, come un clic.

### Come si usa

- Come **pulsante di partenza**: il programma aspetta che il sensore venga premuto.
- Come **paraurti**: montalo davanti al robot con una trave o un asse infilati nella croce, così urtando un muro il sensore si preme. A quel punto il robot fa retromarcia e gira.
- Come **finecorsa**: un braccio si ferma quando tocca il sensore.

Una trave o un asse nella croce arancione allarga la zona sensibile.

---

## 6. Sensore di luce

![Sensore di luce](../guide/images/nxt-light.png)

### Come funziona

Sul frontale ci sono due lenti:

- un **LED rosso** che illumina la superficie davanti al sensore;
- un **rilevatore di luce** (fototransistor) che misura quanta luce torna indietro.

Una superficie bianca riflette molta luce, una nera molto poca. Il mattoncino trasforma la misura in un numero da **0 (buio) a 100 (molto chiaro)**.

### Due modalità

| Modalità | LED | Cosa misura | Uso tipico |
|---|---|---|---|
| Luce riflessa (*reflected*) | Acceso | La luce rimandata da una superficie | Seguire una linea nera; fermarsi sul bordo del tavolo |
| Luce ambiente (*ambient*) | Spento | La luce della stanza | Robot che reagisce quando si spegne la luce, o che va verso una torcia |

### Come si usa

- Per seguire una linea, montalo **rivolto verso il basso, a circa 0,5–1 cm dalla superficie**.
- I numeri cambiano in base alla superficie e alla luce della stanza. Prima di usarlo **misura** (con Port View, sezione 9) il valore sul nero e sul bianco. La soglia da usare nei programmi è a metà strada. Esempio: nero = 30, bianco = 60 → soglia = 45.
- Il sensore vede soltanto quanto è chiara una cosa: un foglio rosso e uno verde possono dare numeri simili.

---

## 7. Sensore di suono

![Sensore di suono](../guide/images/nxt-sound.png)

### Come funziona

Dietro la spugnetta arancione c'è un **microfono**. Il sensore misura **quanto è forte** il suono, da **0 (silenzio) a 100 (molto forte, circa 90 decibel)**. Non registra i suoni e non riconosce le parole: misura solo il volume.

### Due modalità

| Modalità | Cosa misura |
|---|---|
| dB | Tutti i suoni, anche quelli che sentiamo appena |
| dBA | I suoni pesati come li sente l'orecchio umano (consigliata per voce e battiti di mani) |

Valori indicativi:

| Situazione | Valore |
|---|---|
| Stanza silenziosa | 4–5 |
| Qualcuno che parla lontano | 5–10 |
| Conversazione normale vicino al sensore | 10–30 |
| Urla, battiti di mani, musica alta | 30–100 |

### Come si usa

- **Battimani per partire:** il programma aspetta che il valore superi circa 40–50.
- **Misuratore di rumore:** mostra il valore sullo schermo o come una barra.
- Il sensore sente anche il rumore dei motori. Montalo lontano dai motori, oppure ignora le letture mentre il robot si muove.

---

## 8. Sensore a ultrasuoni (distanza)

![Sensore a ultrasuoni](../guide/images/nxt-ultrasonic.png)

### Come funziona

I due "occhi" sono un altoparlante e un microfono per gli **ultrasuoni** (40 kHz, troppo acuti per il nostro orecchio). Un occhio emette un breve impulso sonoro, l'altro ascolta l'eco. Più l'eco ci mette a tornare, più l'oggetto è lontano. È lo stesso principio dei pipistrelli e dei sensori di parcheggio delle auto.

- Portata: **0–255 cm**; affidabile da circa **5 cm a 150 cm**
- Precisione: circa **±3 cm**
- Se non c'è niente a portata, il sensore restituisce **255 cm**

### Come si usa

- Montalo rivolto in avanti, all'altezza degli ostacoli da rilevare.
- Funziona meglio con **superfici dure e piatte, rivolte verso il sensore** (pareti, scatole). Materiali morbidi (cuscini, vestiti), oggetti sottili (gambe delle sedie) e superfici inclinate possono dare letture sbagliate o nessuna lettura.
- Due sensori a ultrasuoni puntati sulla stessa zona si disturbano a vicenda.
- Usi tipici: fermarsi o girare quando un ostacolo è a meno di 20 cm; seguire una mano; misurare una stanza.

---

## 9. Provare tutto senza programmare

Il mattoncino ha degli strumenti già pronti per controllare che ogni pezzo funzioni.

### Port View (vista porte)

1. Collega sensori e motori.
2. Sul mattoncino vai in **Brick Apps → Port View**.
3. Lo schermo mostra otto riquadri: la fila in alto sono le porte A–D, quella in basso le porte 1–4. Ognuno indica il dispositivo riconosciuto e il valore attuale.
4. Con le frecce scegli una porta; con il pulsante centrale cambi modalità (per esempio luce riflessa o luce ambiente).

Prova così:

- Premi il sensore di contatto: 0 → 1.
- Sposta il sensore di luce da un foglio bianco a una linea nera: il numero cambia.
- Batti le mani vicino al sensore di suono: il numero sale di colpo.
- Muovi la mano davanti al sensore a ultrasuoni: la distanza cambia.
- Gira a mano il mozzo di un motore: i gradi cambiano.

È anche il modo per trovare i valori di nero e bianco del sensore di luce e la soglia del sensore di suono.

### Motor Control (controllo motori)

**Brick Apps → Motor Control** fa girare i motori con le frecce, senza programmi. Serve a verificare che ogni motore funzioni e giri nel verso giusto.

---

## 10. Programmare il robot

LEGO non aggiorna più le sue app di programmazione per EV3. Ci sono due strumenti gratuiti consigliati:

| | **BrickCode** (MakeCode) | **Pybricks EV3 MicroPython** |
|---|---|---|
| Stile | Blocchi colorati, oppure JavaScript | Codice Python scritto |
| Adatto a | Principianti, dagli 8 anni | Ragazzi più grandi e adulti che vogliono imparare Python |
| Dove si usa | Nel browser, su [brickcode.org](https://brickcode.org) | Visual Studio Code sul computer + scheda microSD nel mattoncino |
| Simulatore | Sì, sullo schermo | No |
| Motori NXT | ✅ | ✅ |
| Contatto NXT | ✅ | ✅ |
| Luce NXT | ✅ | ✅ |
| Suono NXT | ✅ | ✅ |
| Ultrasuoni NXT | ✅ con l'estensione *mindstorms-vicky* (vedi 10.1) | ✅ |
| Lingue | Interfaccia e blocchi in molte lingue, tra cui cinese e italiano | Comandi in inglese |

**Percorso consigliato:** comincia con BrickCode, che gestisce tutti i dispositivi di questo set. Più avanti passa a Pybricks per imparare Python.

### 10.1 BrickCode (blocchi nel browser)

BrickCode è la versione di Microsoft MakeCode per EV3 mantenuta dalla comunità.

**Requisito:** firmware del mattoncino **1.10E** o più recente. Lo trovi in **Impostazioni → Brick Info**. Se è più vecchio, aggiornalo con lo strumento di aggiornamento firmware di LEGO (EV3 Device Manager o l'app EV3 Lab, se disponibili).

1. Apri [brickcode.org](https://brickcode.org) in Edge o Chrome e fai clic su **New Project**. Per cambiare lingua usa **icona a ingranaggio → Language** (per esempio Italiano o 简体中文).
2. Aggiungi l'estensione di questo set, una volta per ogni progetto:
   - **icona a ingranaggio → Extensions**;
   - incolla `https://github.com/faustinopalma/mindstorms-vicky` nella casella di ricerca e premi Invio;
   - fai clic sulla scheda **nxt-ultrasonic**.

   L'estensione aggiunge i blocchi del sensore a ultrasuoni NXT e carica anche quelli dei sensori NXT di contatto, luce e suono. Li trovi tutti in **Sensori**, nel gruppo **NXT**.
3. Costruisci il programma trascinando i blocchi. Il simulatore a sinistra mostra cosa succederà; trascina il cursore sotto un sensore per cambiarne il valore.
4. Fai clic su **Download** e salva il file `.uf2`.
5. Collega il mattoncino con il cavo mini-USB. Sul computer compare un'unità chiamata **EV3**: copia lì il file `.uf2`. L'unità sparisce per un momento e, finita la copia, **il programma parte da solo**.
6. Per rilanciarlo in seguito: sul mattoncino apri **Navigazione file → BrkProg_SAVE**, scegli il programma e premi il pulsante centrale. Con **Indietro** lo fermi.

Blocchi utili (i nomi sono quelli dell'editor in inglese):

| Categoria | Blocco | A cosa serve |
|---|---|---|
| Brick | `pause until button enter pressed` | Aspettare il pulsante centrale |
| Brick | `show string` / `show value` | Scrivere sullo schermo (in inglese: lo schermo del mattoncino mostra solo lettere latine) |
| Brick | `show large string` / `show large value` | Scrivere a caratteri grandi: 6 righe da 14 caratteri, leggibili anche da lontano (dall'estensione di questo set) |
| Motors | `run large motor A at 50 %` | Avviare un motore |
| Motors | `tank motors large motors B+C 50 % 50 %` | Guidare con due motori |
| Motors | `stop all motors` | Fermare tutto |
| Sensors | `pause until nxt touch sensor 3 pressed` | Aspettare il sensore di contatto |
| Sensors | `nxt light sensor 1 reflected light` | Leggere la luce (0–100) |
| Sensors | `nxt sound sensor 4 sound level dBA` | Leggere il volume (0–100) |
| Sensors | `nxt ultrasonic 2 distance` | Leggere la distanza in cm (0–255) |
| Sensors | `on nxt ultrasonic 2 object near` | Eseguire blocchi quando qualcosa si avvicina oltre la soglia |
| Sensors | `set nxt ultrasonic 2 object near to 20` | Cambiare la soglia (cm) |
| Music | `play tone` / `play sound effect` | Fare suoni |

**Esempi pronti.** La cartella [examples](../examples/) contiene diciassette programmi completi, dalla prova dei motori e dall'inseguitore di linea fino al robot sumo e al radar, commentati in inglese, cinese e italiano. Per usarne uno: crea un progetto, aggiungi l'estensione (passo 2), passa a **JavaScript** in alto, sostituisci il codice con quello dell'esempio e torna a **Blocchi**.

### 10.2 Pybricks EV3 MicroPython (Python)

È il sistema Python per EV3 rilasciato ufficialmente da LEGO Education e sviluppato dal team Pybricks. Si avvia dalla scheda microSD, quindi il software originale del mattoncino resta com'è: togliendo la scheda il mattoncino riparte come prima.

**Cosa serve:** una scheda microSD da 4 a 32 GB (microSDHC), un lettore di schede, il cavo mini-USB, un computer Windows o Mac.

**Preparazione (una volta sola):**

1. Installa [Visual Studio Code](https://code.visualstudio.com/Download).
2. In VS Code apri **Estensioni** e installa **LEGO® MINDSTORMS® EV3 MicroPython**.
3. Scarica l'**immagine microSD EV3 MicroPython** dal sito [LEGO Education](https://education.lego.com/en-us/support/mindstorms-ev3/python-for-ev3).
4. Scrivi l'immagine sulla scheda microSD con [balenaEtcher](https://etcher.balena.io/) (la scheda viene cancellata).
5. Inserisci la scheda nel mattoncino spento e accendilo. Il primo avvio dura 1–2 minuti; sullo schermo compare un menu diverso (ev3dev).

**Scrivere ed eseguire un programma:**

1. In VS Code fai clic sull'icona EV3 nella barra a sinistra → **Create a new project**. Compare un file `main.py`.
2. Collega il mattoncino con il cavo USB. Nel pannello **EV3DEV DEVICE BROWSER** in basso a sinistra fai clic su **Click here to connect to a device** e scegli il mattoncino.
3. Scrivi il programma e premi **F5**: VS Code lo copia sul mattoncino e lo avvia.

Documentazione completa: [pybricks.com/ev3-micropython](https://pybricks.com/ev3-micropython/).

Modello di partenza con tutti i dispositivi del set:

```python
#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor
from pybricks.nxtdevices import TouchSensor, LightSensor, SoundSensor, UltrasonicSensor
from pybricks.parameters import Port, Stop, Color
from pybricks.robotics import DriveBase
from pybricks.tools import wait

ev3 = EV3Brick()

# I motori NXT si usano come motori grandi EV3
motore_sinistro = Motor(Port.B)
motore_destro = Motor(Port.C)
motore_braccio = Motor(Port.A)

contatto = TouchSensor(Port.S3)
suono = SoundSensor(Port.S4)
luce = LightSensor(Port.S1)
distanza = UltrasonicSensor(Port.S2)

# Misura le ruote e la distanza tra le ruote (in mm) e correggi questi numeri
robot = DriveBase(motore_sinistro, motore_destro, wheel_diameter=56, axle_track=115)

ev3.screen.print("Pronto")
ev3.speaker.beep()
```

Comandi principali:

| Comando | Cosa fa |
|---|---|
| `robot.straight(300)` | Avanza di 300 mm (negativo = indietro) |
| `robot.turn(90)` | Gira sul posto di 90 gradi |
| `robot.drive(150, 0)` | Continua ad andare a 150 mm/s (il secondo numero è la velocità di sterzata) |
| `robot.stop()` | Si ferma |
| `motore_braccio.run_angle(200, 90)` | Gira il braccio di 90° a 200 gradi al secondo |
| `contatto.pressed()` | `True` se il pulsante è premuto |
| `luce.reflection()` | Luce riflessa 0–100 |
| `luce.ambient()` | Luce della stanza 0–100 |
| `suono.intensity()` | Volume 0–100 |
| `distanza.distance()` | Distanza in **millimetri** |
| `ev3.screen.print(...)` | Scrive sullo schermo |
| `ev3.speaker.say("hello")` | Pronuncia una parola (con voce inglese) |
| `wait(1000)` | Aspetta 1 secondo |

---

## 11. Primi progetti

Tutti i progetti usano lo schema di collegamento della [sezione 3](#3-collegare-motori-e-sensori) e un semplice veicolo a due ruote motrici (motori su B e C). Vanno bene le istruzioni LEGO del "Robot Educator" o qualunque veicolo con due ruote motrici e un ruotino o un pattino dietro.

La cartella [examples](../examples/) contiene i programmi BrickCode per le stesse idee (partenza col battito, inseguitore di linea, evita-ostacoli, paraurti), pronti da incollare. Gli esempi 08–17 sono altri progetti: theremin, gioco dei riflessi, applausometro, auto radiocomandata, scrigno segreto, robot cucciolo, radar, sumo, robot disegnatore e smistatore; l'elenco è nel [README](README.md#esempi).

### Progetto 1 – Partenza con il pulsante (contatto, BrickCode)

Il robot aspetta il sensore di contatto, avanza per 2 secondi e suona.

Blocchi:

```
on start
    show string "Press the button" at line 1
    pause until nxt touch sensor 3 pressed
    tank motors large motors B+C 50 % 50 %
    pause 2000 ms
    stop all motors
    play sound effect expressions fanfare until done
```

### Progetto 2 – Un battito per partire, uno per fermarsi (suono, BrickCode)

```
forever
    if (nxt sound sensor 4 sound level dB) > 60 then
        set running to (not running)
        if running then
            tank motors large motors B+C 50 % 50 %
        else
            stop large motors B+C
        pause 500 ms
    pause 10 ms
```

La pausa da 500 ms evita che lo stesso battito venga contato due volte. Programma completo: [05-clap-start.ts](../examples/05-clap-start.ts).

### Progetto 3 – Seguire una linea nera (luce, Python)

Usa del nastro isolante nero su un pavimento chiaro o su un foglio bianco. Prima misura nero e bianco con Port View.

```python
NERO = 30      # valore misurato sulla linea
BIANCO = 60    # valore misurato sul pavimento
soglia = (NERO + BIANCO) / 2
GUADAGNO = 1.5 # quanto sterza il robot

while True:
    errore = luce.reflection() - soglia
    robot.drive(100, GUADAGNO * errore)
    wait(10)
```

Il robot segue il bordo della linea, sterzando da una parte sul nero e dall'altra sul bianco. Se perde la linea, abbassa la velocità (100) o cambia `GUADAGNO`. Se sterza dalla parte sbagliata, rendi `GUADAGNO` negativo.

### Progetto 4 – Evitare gli ostacoli (ultrasuoni, Python)

```python
while True:
    if distanza.distance() < 200:      # più vicino di 20 cm
        robot.stop()
        ev3.speaker.beep()
        robot.straight(-100)            # indietro di 10 cm
        robot.turn(90)                  # gira a destra
    else:
        robot.drive(150, 0)
    wait(20)
```

### Progetto 5 – Autoscontro (contatto + ultrasuoni, Python)

Monta il sensore di contatto davanti come paraurti. Il robot avanza finché vede un ostacolo o ci sbatte contro.

```python
while True:
    if contatto.pressed() or distanza.distance() < 150:
        robot.straight(-150)
        robot.turn(120)
    else:
        robot.drive(150, 0)
    wait(10)
```

### Altre idee

- **Luce notturna:** il motore del braccio alza una bandierina quando la stanza diventa buia (`luce.ambient()`).
- **Metro elettronico:** mostra sullo schermo la distanza misurata dagli ultrasuoni, in centimetri.
- **Guardiano del tavolo:** sensore di luce rivolto in basso; il robot si ferma sul bordo del tavolo (il valore crolla). Provalo prima sul pavimento.
- **Braccio robotico:** i motori A e D muovono un braccio e una pinza; il sensore di contatto ferma il braccio nella posizione di partenza.

---

## 12. Problemi comuni e manutenzione

| Problema | Cosa controllare |
|---|---|
| Il mattoncino non si accende | Pile scariche o messe al contrario; prova con pile nuove |
| Un sensore non compare in Port View | Spinotto inserito fino in fondo? Sensore nelle porte 1–4? Prova un altro cavo |
| Un motore non gira | Motore nelle porte A–D? Provalo con Motor Control; controlla che gli ingranaggi non siano bloccati |
| Il robot gira invece di andare dritto | Un motore montato al contrario; ruote di misure diverse; gomme che slittano |
| Gli ultrasuoni segnano sempre 255 cm | Niente a portata, oppure l'oggetto è morbido o inclinato |
| I valori del sensore di luce cambiano da un giorno all'altro | È cambiata la luce della stanza: rimisura nero e bianco |
| BrickCode non riesce a scaricare il programma | Firmware più vecchio di 1.10E (aggiornalo con [Update-EV3-Firmware.ps1](../tools/Update-EV3-Firmware.ps1) o con EV3 Lab); usa il cavo USB |
| BrickCode: in Sensori mancano i blocchi NXT | Aggiungi di nuovo l'estensione (sezione 10.1, passo 2); serve in ogni progetto |
| BrickCode: il programma non parte | Parte da solo dopo la copia; per rilanciarlo usa **Navigazione file → BrkProg_SAVE** |
| Pybricks: VS Code non trova il mattoncino | Il mattoncino si è avviato dalla microSD? Cavo USB collegato? Aspetta la fine dell'avvio |
| Il mattoncino è bloccato | Tieni premuto **Indietro**, poi tieni premuti anche **Centrale + Sinistra**; quando lo schermo si spegne rilascia **Indietro**; rilascia **Centrale + Sinistra** quando compare "Starting" |

**Manutenzione:**

- Stacca gli spinotti premendo la linguetta, mai tirando il cavo.
- Tieni pulite e senza graffi le lenti del sensore di luce e gli "occhi" degli ultrasuoni.
- Tieni asciutta la spugnetta del sensore di suono.
- Togli le pile AA se il set resta inutilizzato a lungo: possono perdere liquido e rovinare i contatti.

---

### Fonti

- Documentazione Pybricks EV3 MicroPython, dispositivi NXT: <https://pybricks.com/ev3-micropython/nxtdevices.html>
- Installazione Pybricks EV3 MicroPython: <https://pybricks.com/ev3-micropython/startinstall.html>
- Note di rilascio BrickCode (pxt-ev3) v1.6.0, supporto sensori NXT: <https://forum.makecode.com/t/brickcode-pxt-ev3-v1-6-0-released/46912>
- Codice sorgente BrickCode: <https://github.com/THEb0nny/pxt-ev3>
- Progetto del set, con l'estensione per gli ultrasuoni NXT e gli esempi: <https://github.com/faustinopalma/mindstorms-vicky>

Immagini: rendering dei dispositivi tratti dalla documentazione Pybricks (<https://github.com/pybricks/pybricks-api>), licenza MIT, © The Pybricks Authors. LEGO® e MINDSTORMS® sono marchi registrati del Gruppo LEGO.
