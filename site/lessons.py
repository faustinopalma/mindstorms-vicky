"""Learning path: lessons, block definitions, flowcharts and UI strings (中文 / English / Italiano).

Used by build.py (pages, flowcharts, booklet) and render_blocks.py (block images).
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def L(zh, en, it):
    return {"zh": zh, "en": en, "it": it}


# ---------------------------------------------------------------- toolbox categories
# Colour and name as shown in the BrickCode toolbox. The Italian editor uses the English names.

CATS = {
    "basic": ("#009FE3", L("基本", "Basic", "Basic"), L("开始、无限循环、暂停", "start, forever, pause", "avvio, forever, pausa")),
    "brick": ("#68C3E2", L("程序块", "Brick", "Brick"), L("屏幕、按钮、状态灯", "screen, buttons, status light", "schermo, pulsanti, luce di stato")),
    "nxt": ("#C8509B", L("NXT", "NXT", "NXT"), L("这套机器人的四个 NXT 传感器", "the four NXT sensors of this kit", "i quattro sensori NXT del kit")),
    "motors": ("#00852B", L("Motors", "Motors", "Motors"), L("电机", "motors", "motori")),
    "music": ("#D67923", L("音乐", "Music", "Music"), L("音调和声音效果", "notes and sound effects", "note ed effetti sonori")),
    "loops": ("#58AB41", L("循环", "Loops", "Loops"), L("重复", "repeat", "ripetizioni")),
    "logic": ("#1E5AA8", L("逻辑", "Logic", "Logic"), L("如果、比较、和、或", "if, compare, and, or", "se, confronti, e, o")),
    "variables": ("#B40000", L("变量", "Variables", "Variables"), L("记住数字的变量", "variables that remember numbers", "variabili che ricordano numeri")),
    "math": ("#7396C8", L("数学", "Math", "Math"), L("计算、随机数", "calculations, random numbers", "calcoli, numeri casuali")),
    "control": ("#5F3109", L("控制", "Control", "Control"), L("计时器等高级积木", "timers and other advanced blocks", "timer e altri blocchi avanzati")),
}
CAT_ORDER = ["basic", "brick", "nxt", "motors", "music", "loops", "logic", "variables", "math"]


# ---------------------------------------------------------------- single blocks
# code: JavaScript that BrickCode turns into blocks; mode/find: which block to cut out (see render_blocks.py)

BLOCKS = {
    "onstart": {"cat": "basic", "mode": "onstart", "code": "pause(100)\n",
                "desc": L("程序开始时运行一次。", "Runs once when the program starts.", "Viene eseguito una volta, quando parte il programma.")},
    "forever": {"cat": "basic", "mode": "hat", "code": "forever(function () {\n})\n",
                "desc": L("一遍又一遍地运行里面的积木，直到程序结束。", "Runs the blocks inside again and again until the program ends.", "Esegue i blocchi che contiene ancora e ancora, finché il programma termina.")},
    "pause": {"cat": "basic", "mode": "stmt", "code": "pause(1000)\n",
              "desc": L("让程序等一会儿。1000 毫秒 = 1 秒。", "Makes the program wait. 1000 ms = 1 second.", "Fa aspettare il programma. 1000 ms = 1 secondo.")},
    "showLargeString": {"cat": "brick", "mode": "stmt", "code": "brick.showLargeString(\"Hello\", 1)\n",
                        "desc": L("在屏幕的某一行写大字。屏幕有 6 行，每行大约 14 个字母。", "Writes large text on one line of the screen. The screen has 6 lines of about 14 letters.", "Scrive in grande su una riga dello schermo. Lo schermo ha 6 righe di circa 14 lettere.")},
    "showLargeNumber": {"cat": "brick", "mode": "stmt", "code": "brick.showLargeNumber(3, 3)\n",
                        "desc": L("在屏幕的某一行写一个大数字。", "Writes a large number on one line of the screen.", "Scrive un numero grande su una riga dello schermo.")},
    "showLargeValue": {"cat": "brick", "mode": "stmt", "code": "brick.showLargeValue(\"cm\", 0, 1)\n",
                       "desc": L("写一个名字和一个数值，比如“cm 23”。圆形空位里可以放传感器积木。", "Writes a name and a number, for example \"cm 23\". A sensor block fits into the round hole.", "Scrive un nome e un numero, per esempio \"cm 23\". Nel foro tondo ci va un blocco sensore.")},
    "clearScreen": {"cat": "brick", "mode": "stmt", "code": "brick.clearScreen()\n",
                    "desc": L("把屏幕擦干净。", "Clears the screen.", "Cancella lo schermo.")},
    "statusLight": {"cat": "brick", "mode": "stmt", "code": "brick.setStatusLight(StatusLight.Green)\n",
                    "desc": L("让按钮周围的灯亮绿色、橙色或红色，也可以闪烁或关掉。", "Lights the ring around the buttons green, orange or red, steady or flashing, or turns it off.", "Accende la luce intorno ai pulsanti: verde, arancione o rossa, fissa o lampeggiante, oppure la spegne.")},
    "buttonEvent": {"cat": "brick", "mode": "hat", "code": "brick.buttonUp.onEvent(ButtonEvent.Pressed, function () {\n})\n",
                    "desc": L("按下程序块上的某个按钮时，运行里面的积木。", "Runs the blocks inside when a button on the brick is pressed.", "Esegue i blocchi che contiene quando premi un pulsante del mattoncino.")},
    "pauseUntilButton": {"cat": "brick", "mode": "stmt", "code": "brick.buttonEnter.pauseUntil(ButtonEvent.Pressed)\n",
                         "desc": L("程序停在这里，直到按下按钮。", "The program stops here until the button is pressed.", "Il programma si ferma qui finché premi il pulsante.")},
    "playTone": {"cat": "music", "mode": "stmt", "code": "music.playTone(Note.C, music.beat(BeatFraction.Whole))\n",
                 "desc": L("演奏一个音。可以选音高和长短（拍）。", "Plays one note. Choose the pitch and the length in beats.", "Suona una nota. Scegli l'altezza e la durata in battiti.")},
    "soundEffect": {"cat": "music", "mode": "stmt", "code": "music.playSoundEffectUntilDone(sounds.communicationHello)\n",
                    "desc": L("播放程序块里存好的声音（说话、动物、机器……），播完才继续。", "Plays a sound stored in the brick (voices, animals, machines…) and waits until it ends.", "Riproduce un suono salvato nel mattoncino (voci, animali, macchine…) e aspetta che finisca.")},
    "motorBrake": {"cat": "motors", "mode": "stmt", "code": "motors.largeA.setBrake(true)\n",
                   "desc": L("刹车开：电机停下时马上停住，不会继续滑行。", "Brake on: the motor stops sharply instead of rolling on.", "Freno attivo: il motore si ferma di colpo, senza continuare per inerzia.")},
    "motorRun": {"cat": "motors", "mode": "stmt", "code": "motors.largeA.run(50, 1, MoveUnit.Rotations)\n",
                 "desc": L("电机以某个速度转一段距离：几圈、几度或几秒。转完才继续下一块。", "Turns the motor at a speed for an amount: rotations, degrees or seconds. The next block waits until it finishes.", "Fa girare il motore a una velocità per una quantità: giri, gradi o secondi. Il blocco successivo aspetta la fine.")},
    "motorRunForever": {"cat": "motors", "mode": "stmt", "code": "motors.largeA.run(30)\n",
                        "desc": L("电机开始转动，程序马上继续。电机一直转，直到 **停止**。", "Starts the motor and the program goes straight on. The motor keeps turning until **stop**.", "Avvia il motore e il programma prosegue subito. Il motore gira finché arriva **stop**.")},
    "motorStop": {"cat": "motors", "mode": "stmt", "code": "motors.largeA.stop()\n",
                  "desc": L("让电机停下。", "Stops the motor.", "Ferma il motore.")},
    "tank": {"cat": "motors", "mode": "stmt", "code": "motors.largeBC.tank(50, 50, 2, MoveUnit.Rotations)\n",
             "desc": L("同时控制两个轮子：第一个数是左轮（B），第二个数是右轮（C）。", "Drives two wheels together: the first number is the left wheel (B), the second the right wheel (C).", "Comanda due ruote insieme: il primo numero è la ruota sinistra (B), il secondo la destra (C).")},
    "tankStop": {"cat": "motors", "mode": "stmt", "code": "motors.largeBC.stop()\n",
                 "desc": L("让两个轮子都停下。", "Stops both wheels.", "Ferma entrambe le ruote.")},
    "touchPauseUntil": {"cat": "nxt", "mode": "stmt", "code": "sensors.nxtTouch3.pauseUntil(ButtonEvent.Pressed)\n",
                        "desc": L("程序停在这里，直到触碰传感器被按下。", "The program stops here until the touch sensor is pressed.", "Il programma si ferma qui finché il sensore di contatto viene premuto.")},
    "touchEvent": {"cat": "nxt", "mode": "hat", "code": "sensors.nxtTouch3.onEvent(ButtonEvent.Pressed, function () {\n})\n",
                   "desc": L("每次按下触碰传感器，就运行里面的积木。", "Runs the blocks inside every time the touch sensor is pressed.", "Esegue i blocchi che contiene ogni volta che premi il sensore di contatto.")},
    "touchPressed": {"cat": "nxt", "mode": "value", "code": "if (sensors.nxtTouch3.isPressed()) {\n}\n",
                     "desc": L("回答“触碰传感器现在被按着吗？”：是或否。", "Answers \"is the touch sensor pressed right now?\": yes or no.", "Risponde a \"il sensore di contatto è premuto adesso?\": sì o no.")},
    "distance": {"cat": "nxt", "mode": "value", "code": "pause(sensors.nxtUltrasonic2.distance())\n",
                 "desc": L("超声波传感器测到的距离，单位是厘米（0–255，255 表示前面什么也没有）。", "Distance measured by the ultrasonic sensor in cm (0–255; 255 means nothing in front).", "Distanza misurata dal sensore a ultrasuoni in cm (0–255; 255 vuol dire niente davanti).")},
    "light": {"cat": "nxt", "mode": "value", "code": "pause(sensors.nxtLight1.light(NXTLightIntensityMode.Reflected))\n",
              "desc": L("光线传感器看到的亮度：0 很暗，100 很亮。白纸数值高，黑纸数值低。", "Brightness seen by the light sensor: 0 dark, 100 bright. White paper gives a high number, black paper a low one.", "Luminosità vista dal sensore di luce: 0 buio, 100 molto chiaro. La carta bianca dà un numero alto, quella nera basso.")},
    "sound": {"cat": "nxt", "mode": "value", "code": "pause(sensors.nxtSound4.soundLevel(NXTSoundSensorMode.DbA))\n",
              "desc": L("声音传感器听到的音量：0 很安静，100 很响。", "Loudness heard by the sound sensor: 0 quiet, 100 very loud.", "Volume sentito dal sensore di suono: 0 silenzio, 100 molto forte.")},
    "repeat": {"cat": "loops", "mode": "stmt", "code": "for (let index = 0; index < 4; index++) {\n}\n",
               "desc": L("把里面的积木执行好几次，然后继续下面的积木。", "Runs the blocks inside a number of times, then carries on below.", "Esegue i blocchi che contiene per un certo numero di volte, poi prosegue sotto.")},
    "ifelse": {"cat": "logic", "mode": "stmt", "code": "if (true) {\n} else {\n}\n",
               "desc": L("如果六边形里的回答是“是”，运行 **则** 里的积木；否则运行 **否则** 里的积木。", "If the answer in the hexagon is yes, runs the blocks in **then**; otherwise runs the blocks in **else**.", "Se la risposta nell'esagono è sì, esegue i blocchi in **then**; altrimenti quelli in **else**.")},
    "compare": {"cat": "logic", "mode": "value", "code": "if (0 < 20) {\n}\n",
                "desc": L("比较两个数字：小于 <、大于 >、等于 =……结果是“是”或“否”。", "Compares two numbers: less than <, greater than >, equal =… The result is yes or no.", "Confronta due numeri: minore <, maggiore >, uguale =… Il risultato è sì o no.")},
    "setVar": {"cat": "variables", "find": "variables_set",
               "code": "let count = 0\nbrick.buttonEnter.onEvent(ButtonEvent.Pressed, function () {\n    count = 0\n})\n",
               "desc": L("把一个数字放进变量。", "Puts a number into the variable.", "Mette un numero nella variabile.")},
    "changeVar": {"cat": "variables", "find": "variables_change", "code": "let count = 0\ncount += 1\n",
                  "desc": L("给变量加上一个数（减的时候用负数）。", "Adds a number to the variable (use a negative number to subtract).", "Aggiunge un numero alla variabile (con un numero negativo sottrae).")},
    "getVar": {"cat": "variables", "find": "variables_get", "code": "let count = 0\nbrick.showLargeNumber(count, 3)\n",
               "desc": L("读出变量里现在的数字。", "Reads the number that the variable holds now.", "Legge il numero contenuto ora nella variabile.")},
}


# ---------------------------------------------------------------- flowchart language
# A flowchart is a list of scripts drawn side by side. build.py turns them into SVG.

def start(*nodes):
    return ("start", "basic", L("当开机时", "on start", "on start"), list(nodes))


def forever(*nodes):
    return ("forever", "basic", L("无限循环", "forever", "forever"), list(nodes))


def event(cat, zh, en, it, *nodes):
    return ("event", cat, L(zh, en, it), list(nodes))


def do(cat, zh, en, it):
    return ("do", cat, L(zh, en, it))


def ask(cat, zh, en, it, yes=(), no=()):
    return ("if", cat, L(zh, en, it), list(yes), list(no))


def loop(zh, en, it, *body):
    return ("loop", "loops", L(zh, en, it), list(body))


def wait(zh, en, it):
    return do("basic", zh, en, it)


WAIT_ENTER = do("brick", "等中间键", "Wait for ENTER", "Aspetta ENTER")
BEEP = do("music", "嘀", "Beep", "Beep")


# ---------------------------------------------------------------- lessons

LESSONS = [
    {
        "num": 1, "slug": "01-hello",
        "title": L("你好，Vicky！", "Hello, Vicky!", "Ciao, Vicky!"),
        "goal": L("让程序块在屏幕上写字，并演奏三个音。",
                  "Make the brick write on its screen and play three notes.",
                  "Far scrivere il mattoncino sullo schermo e fargli suonare tre note."),
        "new": ["onstart", "showLargeString", "playTone"],
        "sim": True,
        "programs": [{
            "id": "l01",
            "code": 'brick.showLargeString("Hello", 1)\nbrick.showLargeString("Vicky!", 2)\n'
                    'music.playTone(Note.C, music.beat(BeatFraction.Half))\n'
                    'music.playTone(Note.E, music.beat(BeatFraction.Half))\n'
                    'music.playTone(Note.G, music.beat(BeatFraction.Whole))\n',
            "flow": [start(do("brick", "屏幕第 1 行：Hello", "Line 1: Hello", "Riga 1: Hello"),
                           do("brick", "屏幕第 2 行：Vicky!", "Line 2: Vicky!", "Riga 2: Vicky!"),
                           do("music", "演奏 C、E、G 三个音", "Play C, E, G", "Suona Do, Mi, Sol"))],
        }],
        "explain": [
            L("**当开机时** 是程序的起点。程序一开始，挂在它下面的积木就从上到下一块一块地执行，一块执行完才轮到下一块。",
              "**on start** is where the program begins. When it starts, the blocks hanging under it run from top to bottom, one at a time: each block finishes before the next one starts.",
              "**on start** è il punto di partenza del programma. Quando parte, i blocchi agganciati sotto vengono eseguiti dall'alto in basso, uno alla volta: ogni blocco finisce prima che cominci il successivo."),
            L("**显示大号字符串** 在屏幕上写一行大字。白色椭圆里是要写的文字，后面的数字是行号：屏幕从上到下有 6 行。",
              "**show large string** writes one line in large letters. The white oval holds the text and the number after it is the line: the screen has 6 lines from top to bottom.",
              "**show large string** scrive una riga a caratteri grandi. Nell'ovale bianco c'è il testo, il numero dopo è la riga: lo schermo ha 6 righe dall'alto in basso."),
            L("**播放音调** 演奏一个音。点音名可以换一个音，点拍子可以让它更长或更短。几个音连在一起，就是一段小旋律。",
              "**play tone** plays one note. Click the note name to pick another note, and the beat to make it longer or shorter. A few notes in a row make a tune.",
              "**play tone** suona una nota. Fai clic sul nome della nota per sceglierne un'altra e sul battito per allungarla o accorciarla. Qualche nota di fila diventa una melodia."),
        ],
        "try": [
            L("打开 BrickCode，新建一个项目。", "Open BrickCode and create a new project.", "Apri BrickCode e crea un nuovo progetto."),
            L("从 **程序块** 类别把 **显示大号字符串** 拖到 **当开机时** 里面，把文字改成 Hello。",
              "From the **Brick** category, drag **show large string** into **on start** and change the text to Hello.",
              "Dalla categoria **Brick** trascina **show large string** dentro **on start** e cambia il testo in Hello."),
            L("再放一块，写你的名字，行号改成 2。", "Add another one with your name and set the line to 2.", "Aggiungine un altro con il tuo nome e metti la riga 2."),
            L("从 **音乐** 类别拖三块 **播放音调** 放在下面，选三个不同的音。", "From **Music**, add three **play tone** blocks below and choose three different notes.", "Da **Music** aggiungi sotto tre blocchi **play tone** e scegli tre note diverse."),
            L("看左边的模拟器：屏幕显示文字，还能听到旋律。", "Watch the simulator on the left: the screen shows the text and you hear the tune.", "Guarda il simulatore a sinistra: lo schermo mostra il testo e senti la melodia."),
        ],
        "challenge": L("用三行写你的名字和你最喜欢的动物，再编一段五个音的旋律。",
                       "Use three lines for your name and your favourite animal, and compose a five-note tune.",
                       "Usa tre righe per il tuo nome e il tuo animale preferito, e componi una melodia di cinque note."),
    },
    {
        "num": 2, "slug": "02-countdown",
        "title": L("倒计时", "Countdown", "Conto alla rovescia"),
        "goal": L("让程序等待，做一个 3、2、1、出发！的倒计时。",
                  "Make the program wait, and build a 3, 2, 1, GO! countdown.",
                  "Far aspettare il programma e costruire un conto alla rovescia 3, 2, 1, VIA!"),
        "new": ["pause", "showLargeNumber", "statusLight", "soundEffect"],
        "sim": True,
        "programs": [{
            "id": "l02",
            "code": 'brick.setStatusLight(StatusLight.Red)\nbrick.showLargeString("Ready?", 1)\npause(1000)\n'
                    'brick.showLargeNumber(3, 3)\npause(1000)\nbrick.showLargeNumber(2, 3)\npause(1000)\n'
                    'brick.showLargeNumber(1, 3)\npause(1000)\nbrick.setStatusLight(StatusLight.Green)\n'
                    'brick.showLargeString("GO!", 3)\nmusic.playSoundEffectUntilDone(sounds.communicationGo)\n',
            "flow": [start(do("brick", "红灯，屏幕：Ready?", "Red light, screen: Ready?", "Luce rossa, schermo: Ready?"),
                           wait("等 1 秒", "Wait 1 s", "Aspetta 1 s"),
                           do("brick", "显示 3", "Show 3", "Mostra 3"), wait("等 1 秒", "Wait 1 s", "Aspetta 1 s"),
                           do("brick", "显示 2", "Show 2", "Mostra 2"), wait("等 1 秒", "Wait 1 s", "Aspetta 1 s"),
                           do("brick", "显示 1", "Show 1", "Mostra 1"), wait("等 1 秒", "Wait 1 s", "Aspetta 1 s"),
                           do("brick", "绿灯，屏幕：GO!", "Green light, screen: GO!", "Luce verde, schermo: GO!"),
                           do("music", "声音：Go", "Sound: Go", "Suono: Go"))],
        }],
        "explain": [
            L("程序块运行得非常快。没有 **暂停**，3、2、1 会在一瞬间闪过，你只能看到最后一个。**暂停** 让程序等一会儿：1000 毫秒就是 1 秒。",
              "The brick is very fast. Without **pause**, 3, 2, 1 would flash by in an instant and you would only see the last one. **pause** makes the program wait: 1000 ms is one second.",
              "Il mattoncino è velocissimo. Senza **pause**, 3, 2, 1 passerebbero in un lampo e vedresti solo l'ultimo. **pause** fa aspettare il programma: 1000 ms sono un secondo."),
            L("**显示大号数字** 和 **显示大号字符串** 一样，只是写数字。三个数字都写在第 3 行，新的数字会盖住旧的。",
              "**show large number** works like **show large string** but writes a number. All three numbers go on line 3, so each new one replaces the old one.",
              "**show large number** funziona come **show large string** ma scrive un numero. I tre numeri vanno tutti sulla riga 3, così ognuno sostituisce il precedente."),
            L("**设置状态灯** 控制按钮周围的灯。**播放声音效果** 播放程序块里存好的声音，播完才继续下一块。",
              "**set status light** controls the light around the buttons. **play sound effect until done** plays one of the sounds stored in the brick and waits for it to end.",
              "**set status light** comanda la luce intorno ai pulsanti. **play sound effect until done** riproduce uno dei suoni salvati nel mattoncino e aspetta che finisca."),
        ],
        "try": [
            L("按图拼出程序。**暂停** 在 **基本** 类别，**设置状态灯** 在 **程序块** 类别。",
              "Build the program from the picture. **pause** is in **Basic**, **set status light** in **Brick**.",
              "Costruisci il programma come nell'immagine. **pause** è in **Basic**, **set status light** in **Brick**."),
            L("在模拟器里运行，再把所有 **暂停** 拿掉试一次，看看有什么不同。",
              "Run it in the simulator. Then remove all the **pause** blocks and run it again: what changes?",
              "Eseguilo nel simulatore. Poi togli tutti i blocchi **pause** e riprova: cosa cambia?"),
        ],
        "challenge": L("从 5 开始倒数，每个数字换一种状态灯颜色，最后放一个你喜欢的声音。",
                       "Count down from 5, give each number a different status light colour and end with a sound you like.",
                       "Conta alla rovescia da 5, dai a ogni numero un colore diverso della luce di stato e finisci con un suono che ti piace."),
    },
    {
        "num": 3, "slug": "03-motor",
        "title": L("让电机转起来", "Make a motor turn", "Fai girare un motore"),
        "goal": L("控制一个电机：方向、速度、转多远，以及什么时候停。",
                  "Control one motor: direction, speed, how far it turns and when it stops.",
                  "Comandare un motore: verso, velocità, quanto gira e quando si ferma."),
        "new": ["motorBrake", "motorRun", "motorRunForever", "motorStop"],
        "sim": True,
        "setup": L("把一个电机接到 **A** 口，在它的转轴上装一根长梁，这样容易看清它转了多少。",
                   "Connect a motor to port **A** and fit a long beam on its hub, so you can see how far it turns.",
                   "Collega un motore alla porta **A** e fissa una trave lunga sul mozzo, così vedi bene quanto gira."),
        "programs": [{
            "id": "l03",
            "code": "motors.largeA.setBrake(true)\nmotors.largeA.run(50, 1, MoveUnit.Rotations)\npause(500)\n"
                    "motors.largeA.run(-50, 1, MoveUnit.Rotations)\npause(500)\nmotors.largeA.run(30)\npause(2000)\n"
                    "motors.largeA.stop()\n",
            "flow": [start(do("motors", "A 刹车开", "Brake on for A", "Freno attivo su A"),
                           do("motors", "A 向前转 1 圈", "A forward 1 turn", "A avanti 1 giro"),
                           wait("等 0.5 秒", "Wait 0.5 s", "Aspetta 0,5 s"),
                           do("motors", "A 向后转 1 圈", "A backward 1 turn", "A indietro 1 giro"),
                           wait("等 0.5 秒", "Wait 0.5 s", "Aspetta 0,5 s"),
                           do("motors", "A 开始慢慢转", "A starts turning slowly", "A comincia a girare piano"),
                           wait("等 2 秒", "Wait 2 s", "Aspetta 2 s"),
                           do("motors", "A 停", "A stops", "A si ferma"))],
        }],
        "explain": [
            L("**速度** 从 -100 到 100。正数向一个方向转，负数向反方向转，数字越大转得越快。",
              "**Speed** goes from -100 to 100. Positive numbers turn one way, negative numbers the other way; bigger numbers are faster.",
              "La **velocità** va da -100 a 100. I numeri positivi girano in un verso, quelli negativi nell'altro; più il numero è grande, più è veloce."),
            L("积木末尾的 ⊕ 可以加上 **转多远**：圈数、度数（360 度 = 1 圈）或秒数。这样电机转够了，程序才继续下一块。",
              "The ⊕ at the end of the block adds **how far**: rotations, degrees (360 degrees = 1 rotation) or seconds. The program then waits until the motor has turned that far.",
              "Il ⊕ alla fine del blocco aggiunge **quanto**: giri, gradi (360 gradi = 1 giro) o secondi. Il programma aspetta che il motore abbia girato tanto così."),
            L("没有 **转多远** 的时候，电机开始转动，程序马上继续：电机会一直转，直到遇到 **停止**。这就是为什么程序里先 **暂停** 2 秒再停。",
              "Without **how far**, the motor starts and the program carries straight on: the motor keeps turning until a **stop** block. That is why the program waits 2 seconds before stopping it.",
              "Senza **quanto**, il motore parte e il programma prosegue subito: il motore continua a girare fino a un blocco **stop**. Per questo il programma aspetta 2 secondi prima di fermarlo."),
            L("**刹车开** 让电机停得干脆。刹车关的时候，电机停下后还会滑一点。",
              "**Brake on** makes the motor stop sharply. With the brake off, it rolls on a little after stopping.",
              "Con il **freno attivo** il motore si ferma di colpo. Senza freno continua a girare un po' per inerzia."),
        ],
        "try": [
            L("按图拼出程序，先在模拟器里看电机 A 转动。", "Build the program and watch motor A turn in the simulator.", "Costruisci il programma e guarda il motore A girare nel simulatore."),
            L("下载到程序块上，看真的电机。把 50 改成 100，再改成 10。", "Download it to the brick and watch the real motor. Change 50 to 100, then to 10.", "Scaricalo sul mattoncino e guarda il motore vero. Cambia 50 in 100, poi in 10."),
            L("把 **圈** 改成 **度**，数字改成 90：电机转四分之一圈。", "Change **rotations** to **degrees** and the number to 90: the motor turns a quarter of a turn.", "Cambia **rotations** in **degrees** e il numero in 90: il motore fa un quarto di giro."),
        ],
        "challenge": L("让长梁像手臂一样挥手三次：向前 90 度，再向后 90 度。（第 5 课会教你更短的写法。）",
                       "Make the beam wave like an arm three times: 90 degrees forward, 90 degrees back. (Lesson 5 shows a shorter way.)",
                       "Fai salutare la trave come un braccio tre volte: 90 gradi avanti, 90 gradi indietro. (La lezione 5 mostra un modo più corto.)"),
    },
    {
        "num": 4, "slug": "04-drive",
        "title": L("让机器人走起来", "Make the robot drive", "Fai muovere il robot"),
        "goal": L("用两个轮子让机器人前进、后退和转弯。",
                  "Use two wheels to drive forward, backward and turn.",
                  "Usare due ruote per andare avanti, indietro e girare."),
        "new": ["tank"],
        "sim": True,
        "setup": L("做一辆小车：左轮电机接 **B**，右轮电机接 **C**。",
                   "Build a small car: left wheel motor on **B**, right wheel motor on **C**.",
                   "Costruisci una macchinina: motore della ruota sinistra su **B**, della ruota destra su **C**."),
        "programs": [{
            "id": "l04",
            "code": "motors.largeBC.setBrake(true)\nmotors.largeBC.tank(50, 50, 2, MoveUnit.Rotations)\n"
                    "motors.largeBC.tank(50, -50, 1, MoveUnit.Rotations)\nmotors.largeBC.tank(-50, -50, 2, MoveUnit.Rotations)\n",
            "flow": [start(do("motors", "B+C 刹车开", "Brake on for B+C", "Freno attivo su B+C"),
                           do("motors", "前进 2 圈", "Forward 2 turns", "Avanti 2 giri"),
                           do("motors", "原地转弯 1 圈", "Spin on the spot 1 turn", "Gira sul posto 1 giro"),
                           do("motors", "后退 2 圈", "Backward 2 turns", "Indietro 2 giri"))],
        }],
        "explain": [
            L("**坦克电机** 同时控制两个轮子，就像坦克的两条履带：第一个数是左轮（B）的速度，第二个数是右轮（C）的速度。",
              "**tank motors** drives two wheels at once, like the two tracks of a tank: the first number is the speed of the left wheel (B), the second of the right wheel (C).",
              "**tank motors** comanda due ruote insieme, come i due cingoli di un carro armato: il primo numero è la velocità della ruota sinistra (B), il secondo della destra (C)."),
            L("两个数一样 → 走直线。一正一负 → 原地转圈。一快一慢 → 走弧线。两个都是负数 → 后退。",
              "Same numbers → straight line. One positive, one negative → spin on the spot. One faster than the other → curve. Both negative → backward.",
              "Numeri uguali → linea dritta. Uno positivo e uno negativo → giro sul posto. Uno più veloce dell'altro → curva. Tutti e due negativi → indietro."),
            L("转多少度要靠试：它取决于轮子的大小和两个轮子的距离。",
              "How far the robot turns depends on the size of the wheels and the distance between them, so you find it by trying.",
              "Quanto gira il robot dipende dalla misura delle ruote e dalla distanza tra loro: lo scopri provando."),
        ],
        "try": [
            L("在地上放一张纸当起点，运行程序，看机器人回到哪里。", "Put a sheet of paper on the floor as the start, run the program and see where the robot ends up.", "Metti un foglio per terra come partenza, esegui il programma e guarda dove arriva il robot."),
            L("把转弯的 1 圈改成 0.5 圈，再试。", "Change the spin from 1 turn to 0.5 and try again.", "Cambia il giro sul posto da 1 a 0,5 e riprova."),
            L("试试 tank 50 20：机器人会走弧线。", "Try tank 50 20: the robot drives in a curve.", "Prova tank 50 20: il robot fa una curva."),
        ],
        "challenge": L("让机器人走出去，掉头，再回到起点。", "Drive away, turn round and come back to the start.", "Allontanati, fai inversione e torna al punto di partenza."),
    },
    {
        "num": 5, "slug": "05-repeat",
        "title": L("重复和无限循环", "Repeat and forever", "Ripeti e forever"),
        "goal": L("用 **重复** 少写积木，用 **无限循环** 让程序一直运行。",
                  "Use **repeat** to write fewer blocks and **forever** to keep a program running.",
                  "Usare **repeat** per scrivere meno blocchi e **forever** per far girare un programma senza fine."),
        "new": ["repeat", "forever"],
        "sim": True,
        "programs": [{
            "id": "l05a",
            "code": "for (let index = 0; index < 4; index++) {\n    motors.largeBC.tank(50, 50, 2, MoveUnit.Rotations)\n"
                    "    motors.largeBC.tank(50, -50, 0.6, MoveUnit.Rotations)\n}\nbrick.showLargeString(\"Square!\", 3)\n",
            "flow": [start(loop("重复 4 次", "Repeat 4 times", "Ripeti 4 volte",
                                do("motors", "前进 2 圈", "Forward 2 turns", "Avanti 2 giri"),
                                do("motors", "转弯 0.6 圈", "Turn 0.6 turns", "Gira 0,6 giri")),
                           do("brick", "屏幕：Square!", "Screen: Square!", "Schermo: Square!"))],
        }, {
            "id": "l05b",
            "code": "forever(function () {\n    brick.setStatusLight(StatusLight.Green)\n    pause(500)\n"
                    "    brick.setStatusLight(StatusLight.Off)\n    pause(500)\n})\n",
            "flow": [forever(do("brick", "绿灯", "Green light", "Luce verde"), wait("等 0.5 秒", "Wait 0.5 s", "Aspetta 0,5 s"),
                             do("brick", "关灯", "Light off", "Luce spenta"), wait("等 0.5 秒", "Wait 0.5 s", "Aspetta 0,5 s"))],
        }],
        "explain": [
            L("正方形有四条边，每条边都是“前进，转弯”。与其把这两块积木拼四次，不如把它们放进 **重复 4 次**。做完四次，程序继续下面的积木。",
              "A square has four sides, and each side is \"forward, turn\". Instead of stacking those two blocks four times, put them inside **repeat 4 times**. After the fourth time, the program carries on with the blocks below.",
              "Un quadrato ha quattro lati e ogni lato è \"avanti, gira\". Invece di mettere quei due blocchi quattro volte, mettili dentro **repeat 4 times**. Dopo la quarta volta il programma prosegue con i blocchi sotto."),
            L("**无限循环** 是一个独立的开始积木。里面的积木执行完，又从头开始，一直到你停止程序。第二个程序让灯一闪一闪：亮、等、灭、等，然后再来。",
              "**forever** is a hat block of its own. When the blocks inside finish, they start again from the top, until you stop the program. The second program blinks the light: on, wait, off, wait, and again.",
              "**forever** è un blocco di partenza a sé. Quando i blocchi che contiene finiscono, ricominciano da capo, finché fermi il programma. Il secondo programma fa lampeggiare la luce: accesa, aspetta, spenta, aspetta, e da capo."),
            L("一个程序里可以同时有 **当开机时** 和 **无限循环**：它们同时运行。",
              "A program can have **on start** and **forever** together: they run at the same time.",
              "Un programma può avere sia **on start** sia **forever**: funzionano contemporaneamente."),
        ],
        "try": [
            L("拼出正方形程序。如果机器人转得太多或太少，就改 0.6 这个数，直到正好转 90 度。",
              "Build the square program. If the robot turns too much or too little, change 0.6 until it turns exactly 90 degrees.",
              "Costruisci il programma del quadrato. Se il robot gira troppo o troppo poco, cambia 0,6 finché gira esattamente di 90 gradi."),
            L("新建一个项目，拼出闪灯程序。把 500 改成 100，看看会怎样。",
              "In a new project, build the blinking program. Change 500 to 100 and see what happens.",
              "In un nuovo progetto costruisci il programma della luce. Cambia 500 in 100 e guarda cosa succede."),
        ],
        "challenge": L("画一个三角形：重复 3 次，每次转得更多一些。再做一个“彩灯”：在无限循环里让灯轮流变成绿、橙、红。",
                       "Draw a triangle: repeat 3 times, with a bigger turn. Then make a light show: in forever, cycle the light through green, orange and red.",
                       "Disegna un triangolo: ripeti 3 volte, con una svolta più ampia. Poi fai uno spettacolo di luci: in forever passa dal verde all'arancione al rosso."),
    },
    {
        "num": 6, "slug": "06-buttons",
        "title": L("按钮和事件", "Buttons and events", "Pulsanti ed eventi"),
        "goal": L("用程序块上的按钮控制机器人：按一下，做一件事。",
                  "Control the robot with the buttons on the brick: press a button, something happens.",
                  "Comandare il robot con i pulsanti del mattoncino: premi un pulsante, succede qualcosa."),
        "new": ["buttonEvent"],
        "sim": True,
        "setup": L("电机接 **A** 口，转轴上装一根长梁。", "Motor on port **A** with a long beam on its hub.", "Motore sulla porta **A** con una trave lunga sul mozzo."),
        "programs": [{
            "id": "l06",
            "code": "motors.largeA.setBrake(true)\nbrick.showLargeString(\"UP / DOWN\", 1)\nbrick.showLargeString(\"moves arm A\", 2)\n"
                    "brick.buttonUp.onEvent(ButtonEvent.Pressed, function () {\n    motors.largeA.run(30, 90, MoveUnit.Degrees)\n})\n"
                    "brick.buttonDown.onEvent(ButtonEvent.Pressed, function () {\n    motors.largeA.run(-30, 90, MoveUnit.Degrees)\n})\n"
                    "brick.buttonEnter.onEvent(ButtonEvent.Pressed, function () {\n    music.playTone(Note.C5, music.beat(BeatFraction.Quarter))\n})\n",
            "flow": [start(do("motors", "A 刹车开", "Brake on for A", "Freno attivo su A"),
                           do("brick", "屏幕：说明", "Screen: instructions", "Schermo: istruzioni")),
                     event("brick", "按 ▲ 时", "When ▲ is pressed", "Quando premi ▲", do("motors", "A 向前 90 度", "A forward 90°", "A avanti di 90°")),
                     event("brick", "按 ▼ 时", "When ▼ is pressed", "Quando premi ▼", do("motors", "A 向后 90 度", "A back 90°", "A indietro di 90°")),
                     event("brick", "按中间键时", "When ENTER is pressed", "Quando premi ENTER", BEEP)],
        }],
        "explain": [
            L("**当按钮……按下时** 是一种事件积木。它平时什么也不做，一直在等；按钮一被按下，就运行里面的积木。按几次，就运行几次。",
              "**on button … pressed** is an event block. Most of the time it does nothing and waits; as soon as the button is pressed, it runs the blocks inside. Press it five times and they run five times.",
              "**on button … pressed** è un blocco evento. Quasi sempre non fa niente e aspetta; appena il pulsante viene premuto, esegue i blocchi che contiene. Premi cinque volte e vengono eseguiti cinque volte."),
            L("用小三角选择按钮（上、下、左、右、中间）和动作：按下（pressed）、松开（released）或按一下再松开（bumped）。",
              "Use the small triangles to choose the button (up, down, left, right, enter) and the action: pressed, released, or bumped (pressed and let go).",
              "Con i triangolini scegli il pulsante (su, giù, sinistra, destra, enter) e l'azione: pressed (premuto), released (rilasciato) o bumped (premuto e lasciato)."),
            L("一个程序可以有很多事件积木，每个按钮一个。它们随时都能响应，**当开机时** 和 **无限循环** 照常运行。",
              "A program can have many event blocks, one for each button. They react at any moment, while **on start** and **forever** carry on as usual.",
              "Un programma può avere tanti blocchi evento, uno per pulsante. Reagiscono in qualsiasi momento, mentre **on start** e **forever** continuano normalmente."),
        ],
        "try": [
            L("拼出程序，在模拟器里点 ▲ 和 ▼ 按钮。", "Build the program and click ▲ and ▼ on the simulator.", "Costruisci il programma e fai clic su ▲ e ▼ nel simulatore."),
            L("下载到程序块上，用真的按钮控制手臂。", "Download it and move the arm with the real buttons.", "Scaricalo e muovi il braccio con i pulsanti veri."),
        ],
        "challenge": L("加上左键和右键：各演奏一个不同的音。中间键在屏幕上写你的名字。",
                       "Add the left and right buttons, each playing a different note. Make ENTER write your name on the screen.",
                       "Aggiungi i pulsanti sinistra e destra, ognuno con una nota diversa. Fai scrivere a ENTER il tuo nome sullo schermo."),
    },
    {
        "num": 7, "slug": "07-touch",
        "title": L("等待触碰", "Wait for a touch", "Aspetta un tocco"),
        "goal": L("第一次使用传感器：机器人向前走，撞到东西就停下。",
                  "First sensor: the robot drives forward and stops when it bumps into something.",
                  "Primo sensore: il robot va avanti e si ferma quando urta qualcosa."),
        "new": ["pauseUntilButton", "touchPauseUntil", "tankStop"],
        "sim": False,
        "setup": L("小车：B 左轮，C 右轮。触碰传感器接 **3** 口，装在车头当保险杠。",
                   "Car: B left wheel, C right wheel. Touch sensor on port **3**, mounted at the front as a bumper.",
                   "Macchinina: B ruota sinistra, C ruota destra. Sensore di contatto sulla porta **3**, montato davanti come paraurti."),
        "programs": [{
            "id": "l07",
            "code": "brick.showLargeString(\"ENTER = go\", 1)\nbrick.buttonEnter.pauseUntil(ButtonEvent.Pressed)\n"
                    "motors.largeBC.tank(40, 40)\nsensors.nxtTouch3.pauseUntil(ButtonEvent.Pressed)\nmotors.largeBC.stop()\n"
                    "music.playTone(Note.C5, music.beat(BeatFraction.Half))\nmotors.largeBC.tank(-40, -40, 1, MoveUnit.Rotations)\n"
                    "brick.showLargeString(\"Bump!\", 3)\n",
            "flow": [start(do("brick", "屏幕：ENTER = go", "Screen: ENTER = go", "Schermo: ENTER = go"),
                           WAIT_ENTER,
                           do("motors", "开始前进", "Start driving forward", "Comincia ad andare avanti"),
                           do("nxt", "等触碰传感器被按下", "Wait until the touch sensor is pressed", "Aspetta che il sensore di contatto sia premuto"),
                           do("motors", "停", "Stop", "Fermati"), BEEP,
                           do("motors", "后退 1 圈", "Back 1 turn", "Indietro 1 giro"),
                           do("brick", "屏幕：Bump!", "Screen: Bump!", "Schermo: Bump!"))],
        }],
        "explain": [
            L("**暂停直到** 让程序停在这一块，等某件事发生：先等中间键，再等触碰传感器。",
              "**pause until** keeps the program on that block until something happens: first the ENTER button, then the touch sensor.",
              "**pause until** tiene il programma fermo su quel blocco finché succede qualcosa: prima il pulsante ENTER, poi il sensore di contatto."),
            L("**坦克电机 40 40** 没有 **转多远**，所以轮子开始转，程序马上走到下一块：一边走，一边等触碰。碰到东西后，**停止** 让两个轮子停下。",
              "**tank 40 40** has no **how far**, so the wheels start and the program moves straight on to the next block: the robot drives while it waits for the touch. After the bump, **stop** halts both wheels.",
              "**tank 40 40** non ha **quanto**, quindi le ruote partono e il programma passa subito al blocco successivo: il robot avanza mentre aspetta il tocco. Dopo l'urto, **stop** ferma tutte e due le ruote."),
            L("传感器积木上的端口图片要和连接线一致：触碰传感器在 3 口。",
              "The port picture on the sensor block must match the cable: the touch sensor is on port 3.",
              "L'immagine della porta sul blocco del sensore deve corrispondere al cavo: il sensore di contatto è sulla porta 3."),
        ],
        "try": [
            L("把机器人放在离墙一米的地方，按中间键。", "Put the robot one metre from a wall and press ENTER.", "Metti il robot a un metro da un muro e premi ENTER."),
            L("用手按一下触碰传感器，也能让它停下。", "Pressing the touch sensor by hand stops it too.", "Anche premendo il sensore di contatto con la mano si ferma."),
        ],
        "challenge": L("撞到以后转个弯，再继续向前走，一直重复。这就是项目 03“碰撞机器人”。",
                       "After the bump, turn and drive on again, over and over. That is project 03, the bumper robot.",
                       "Dopo l'urto gira e riparti, all'infinito. È il progetto 03, il robot paraurti."),
    },
    {
        "num": 8, "slug": "08-sensors",
        "title": L("读传感器的数值", "Read the sensors", "Leggi i sensori"),
        "goal": L("在屏幕上看到超声波、光线和声音传感器测到的数字。",
                  "See the numbers measured by the ultrasonic, light and sound sensors on the screen.",
                  "Vedere sullo schermo i numeri misurati dai sensori a ultrasuoni, di luce e di suono."),
        "new": ["showLargeValue", "distance", "light", "sound"],
        "sim": False,
        "setup": L("光线传感器接 **1** 口，超声波传感器接 **2** 口，声音传感器接 **4** 口。",
                   "Light sensor on port **1**, ultrasonic sensor on port **2**, sound sensor on port **4**.",
                   "Sensore di luce sulla porta **1**, a ultrasuoni sulla **2**, di suono sulla **4**."),
        "programs": [{
            "id": "l08",
            "code": "forever(function () {\n    brick.showLargeValue(\"cm\", sensors.nxtUltrasonic2.distance(), 1)\n"
                    "    brick.showLargeValue(\"light\", sensors.nxtLight1.light(NXTLightIntensityMode.Reflected), 2)\n"
                    "    brick.showLargeValue(\"sound\", sensors.nxtSound4.soundLevel(NXTSoundSensorMode.DbA), 3)\n"
                    "    pause(100)\n})\n",
            "flow": [forever(do("brick", "第 1 行：距离", "Line 1: distance", "Riga 1: distanza"),
                             do("brick", "第 2 行：光线", "Line 2: light", "Riga 2: luce"),
                             do("brick", "第 3 行：声音", "Line 3: sound", "Riga 3: suono"),
                             wait("等 0.1 秒", "Wait 0.1 s", "Aspetta 0,1 s"))],
        }],
        "explain": [
            L("圆形的传感器积木会给出一个数字。把它放进 **显示大号数值** 的圆形空位里，屏幕就会显示这个数字。",
              "A round sensor block gives a number. Drop it into the round hole of **show large value** and the screen shows that number.",
              "Un blocco sensore tondo dà un numero. Mettilo nel foro tondo di **show large value** e lo schermo mostra quel numero."),
            L("程序放在 **无限循环** 里，每 0.1 秒更新一次，所以数字会跟着变化。",
              "The program is inside **forever** and refreshes every 0.1 seconds, so the numbers follow what the sensors feel.",
              "Il programma è dentro **forever** e si aggiorna ogni 0,1 secondi, quindi i numeri seguono quello che sentono i sensori."),
            L("记下几个数字：白纸和黑纸的光线值、手在 10 厘米处的距离、拍手时的声音。以后的程序要用这些数字来做决定。",
              "Write down a few numbers: the light value on white and on black paper, the distance of your hand at 10 cm, the sound of a clap. Later programs use numbers like these to make decisions.",
              "Annota qualche numero: il valore della luce su carta bianca e nera, la distanza della mano a 10 cm, il suono di un battito di mani. I programmi successivi usano numeri come questi per decidere."),
        ],
        "try": [
            L("把手放在超声波传感器前面，慢慢拿远。", "Hold your hand in front of the ultrasonic sensor and slowly move it away.", "Metti la mano davanti al sensore a ultrasuoni e allontanala piano."),
            L("把光线传感器对着白纸，再对着黑纸，离纸大约 1 厘米。", "Hold the light sensor about 1 cm over white paper, then black paper.", "Tieni il sensore di luce a circa 1 cm da un foglio bianco, poi da uno nero."),
            L("拍手、说话、安静下来，看声音的数字。", "Clap, talk, then stay quiet and watch the sound number.", "Batti le mani, parla, poi stai in silenzio e guarda il numero del suono."),
        ],
        "challenge": L("找出白纸和黑纸中间的数字：(白 + 黑) ÷ 2。巡线机器人（06）和分拣机（17）就用这个数字。",
                       "Find the number halfway between white and black: (white + black) ÷ 2. The line follower (06) and the sorting machine (17) use this number.",
                       "Trova il numero a metà tra bianco e nero: (bianco + nero) ÷ 2. L'inseguitore di linea (06) e la macchina smistatrice (17) usano questo numero."),
    },
    {
        "num": 9, "slug": "09-if",
        "title": L("如果……就……否则……", "If… then… else", "Se… allora… altrimenti"),
        "goal": L("让程序自己做决定：东西太近就亮红灯，否则亮绿灯。",
                  "Let the program decide: red light if something is too close, otherwise green.",
                  "Far decidere il programma: luce rossa se qualcosa è troppo vicino, altrimenti verde."),
        "new": ["ifelse", "compare", "touchPressed"],
        "sim": False,
        "setup": L("超声波传感器接 **2** 口。", "Ultrasonic sensor on port **2**.", "Sensore a ultrasuoni sulla porta **2**."),
        "programs": [{
            "id": "l09",
            "code": "forever(function () {\n    if (sensors.nxtUltrasonic2.distance() < 20) {\n        brick.setStatusLight(StatusLight.Red)\n"
                    "        music.playTone(Note.C5, music.beat(BeatFraction.Eighth))\n    } else {\n"
                    "        brick.setStatusLight(StatusLight.Green)\n    }\n    pause(100)\n})\n",
            "flow": [forever(ask("nxt", "距离 < 20 厘米？", "Distance < 20 cm?", "Distanza < 20 cm?",
                                 [do("brick", "红灯", "Red light", "Luce rossa"), BEEP],
                                 [do("brick", "绿灯", "Green light", "Luce verde")]),
                             wait("等 0.1 秒", "Wait 0.1 s", "Aspetta 0,1 s"))],
        }],
        "explain": [
            L("**如果** 积木先问六边形里的问题。回答是“是”，就运行 **则** 里面的积木；回答是“否”，就运行 **否则** 里面的积木。两条路只走一条，然后继续下面的积木。",
              "The **if** block first asks the question in the hexagon. If the answer is yes, it runs the blocks in **then**; if it is no, the blocks in **else**. Only one of the two paths runs, then the program carries on below.",
              "Il blocco **if** prima fa la domanda nell'esagono. Se la risposta è sì esegue i blocchi in **then**, se è no quelli in **else**. Si percorre solo una delle due strade, poi il programma prosegue sotto."),
            L("问题用 **比较** 积木来写：把 **距离** 放在左边，选 <，右边写 20。意思是“距离小于 20 厘米吗？”。",
              "Write the question with a **compare** block: put **distance** on the left, choose <, write 20 on the right. It means \"is the distance less than 20 cm?\".",
              "La domanda si scrive con un blocco di **confronto**: a sinistra **distance**, scegli <, a destra scrivi 20. Vuol dire \"la distanza è minore di 20 cm?\"."),
            L("放在 **无限循环** 里，程序每秒问十次，所以灯会马上跟着变化。六边形的 **触碰传感器被按下** 也可以直接放进 **如果** 里。",
              "Inside **forever** the program asks ten times a second, so the light changes immediately. The hexagonal **touch sensor is pressed** block can also go straight into **if**.",
              "Dentro **forever** il programma lo chiede dieci volte al secondo, così la luce cambia subito. Anche il blocco esagonale **touch sensor is pressed** può andare direttamente in **if**."),
        ],
        "try": [
            L("拼出程序，把手慢慢靠近传感器：在 20 厘米的地方灯会变色。", "Build it and bring your hand slowly towards the sensor: at 20 cm the light changes.", "Costruiscilo e avvicina piano la mano al sensore: a 20 cm la luce cambia colore."),
            L("把 20 改成 50，再试一次。", "Change 20 to 50 and try again.", "Cambia 20 in 50 e riprova."),
        ],
        "challenge": L("点 **如果** 积木上的 ⊕，加一个 **否则如果**：小于 10 厘米红灯，小于 30 厘米橙灯，其他绿灯。",
                       "Click ⊕ on the **if** block to add an **else if**: red below 10 cm, orange below 30 cm, green otherwise.",
                       "Fai clic sul ⊕ del blocco **if** per aggiungere un **else if**: rosso sotto i 10 cm, arancione sotto i 30 cm, verde negli altri casi."),
    },
    {
        "num": 10, "slug": "10-variables",
        "title": L("变量：会记数的程序", "Variables: a program that counts", "Variabili: un programma che conta"),
        "goal": L("用变量记住一个数字：数一数触碰传感器被按了几次。",
                  "Use a variable to remember a number: count how many times the touch sensor is pressed.",
                  "Usare una variabile per ricordare un numero: contare quante volte viene premuto il sensore di contatto."),
        "new": ["touchEvent", "setVar", "changeVar", "getVar"],
        "sim": False,
        "setup": L("触碰传感器接 **3** 口。", "Touch sensor on port **3**.", "Sensore di contatto sulla porta **3**."),
        "programs": [{
            "id": "l10",
            "code": "let count = 0\nbrick.showLargeString(\"COUNTER\", 1)\n"
                    "sensors.nxtTouch3.onEvent(ButtonEvent.Pressed, function () {\n    count += 1\n"
                    "    music.playTone(Note.C5, music.beat(BeatFraction.Eighth))\n})\n"
                    "brick.buttonEnter.onEvent(ButtonEvent.Pressed, function () {\n    count = 0\n})\n"
                    "forever(function () {\n    brick.showLargeNumber(count, 3)\n    pause(100)\n})\n",
            "flow": [start(do("brick", "屏幕：COUNTER", "Screen: COUNTER", "Schermo: COUNTER")),
                     event("nxt", "触碰传感器按下时", "When the touch sensor is pressed", "Quando premi il sensore di contatto",
                           do("variables", "count 加 1", "count + 1", "count + 1"), BEEP),
                     event("brick", "按中间键时", "When ENTER is pressed", "Quando premi ENTER",
                           do("variables", "count = 0", "count = 0", "count = 0")),
                     forever(do("brick", "屏幕：count", "Screen: count", "Schermo: count"),
                             wait("等 0.1 秒", "Wait 0.1 s", "Aspetta 0,1 s"))],
        }],
        "explain": [
            L("**变量** 像一个贴了名字的盒子，里面放一个数字。程序可以往盒子里放数字，也可以读出盒子里的数字。",
              "A **variable** is like a box with a name on it that holds a number. The program can put a number in the box and read it back.",
              "Una **variabile** è come una scatola con un nome che contiene un numero. Il programma può metterci un numero e rileggerlo."),
            L("在 **变量** 类别里点 **创建变量**，起名 count。然后就有了三种积木：**设置** 放一个新数字，**改变** 加上一个数，圆形的 **count** 读出现在的数字。",
              "In the **Variables** category click **Make a Variable** and call it count. You then get three kinds of block: **set** puts in a new number, **change** adds to it, and the round **count** block reads the current number.",
              "Nella categoria **Variables** fai clic su **Make a Variable** e chiamala count. Avrai tre tipi di blocco: **set** mette un numero nuovo, **change** ci aggiunge qualcosa, il blocco tondo **count** legge il numero attuale."),
            L("这个程序有四个部分同时工作：开机时写标题；每次触碰加 1；中间键清零；无限循环一直显示 count。",
              "This program has four parts working at the same time: on start writes the title, each touch adds 1, ENTER resets to 0, and forever keeps showing count.",
              "Questo programma ha quattro parti che lavorano insieme: on start scrive il titolo, ogni tocco aggiunge 1, ENTER azzera, forever continua a mostrare count."),
        ],
        "try": [
            L("创建变量 count，按图拼出四个部分。", "Make the variable count and build the four parts from the picture.", "Crea la variabile count e costruisci le quattro parti come nell'immagine."),
            L("按十次触碰传感器，再按中间键。", "Press the touch sensor ten times, then press ENTER.", "Premi il sensore di contatto dieci volte, poi premi ENTER."),
        ],
        "challenge": L("数拍手：在无限循环里，如果声音 > 60，就把 count 加 1，再等 0.3 秒。",
                       "Count claps: in forever, if the sound is > 60, add 1 to count and wait 0.3 seconds.",
                       "Conta i battiti di mani: in forever, se il suono è > 60, aggiungi 1 a count e aspetta 0,3 secondi."),
    },
    {
        "num": 11, "slug": "11-design",
        "title": L("设计你自己的机器人", "Design your own robot", "Progetta il tuo robot"),
        "goal": L("把学过的积木组合起来：一个会自己躲开障碍物的机器人，以及设计新程序的方法。",
                  "Put the blocks together: a robot that avoids obstacles by itself, and a method for designing new programs.",
                  "Mettere insieme i blocchi: un robot che evita gli ostacoli da solo, e un metodo per progettare programmi nuovi."),
        "new": [],
        "sim": False,
        "setup": L("小车：B 左轮，C 右轮，超声波传感器接 **2** 口，朝前装。",
                   "Car: B left wheel, C right wheel, ultrasonic sensor on port **2** facing forward.",
                   "Macchinina: B ruota sinistra, C ruota destra, sensore a ultrasuoni sulla porta **2** rivolto in avanti."),
        "programs": [{
            "id": "l11",
            "code": "brick.showLargeString(\"ENTER = go\", 1)\nbrick.buttonEnter.pauseUntil(ButtonEvent.Pressed)\nbrick.clearScreen()\n"
                    "forever(function () {\n    if (sensors.nxtUltrasonic2.distance() < 20) {\n        motors.largeBC.stop()\n"
                    "        music.playTone(Note.C5, music.beat(BeatFraction.Quarter))\n"
                    "        motors.largeBC.tank(-40, -40, 1, MoveUnit.Rotations)\n"
                    "        motors.largeBC.tank(40, -40, 1, MoveUnit.Rotations)\n    } else {\n"
                    "        motors.largeBC.tank(50, 50)\n    }\n    pause(20)\n})\n",
            "flow": [start(do("brick", "屏幕：ENTER = go", "Screen: ENTER = go", "Schermo: ENTER = go"), WAIT_ENTER,
                           do("brick", "清屏", "Clear the screen", "Cancella lo schermo")),
                     forever(ask("nxt", "距离 < 20 厘米？", "Distance < 20 cm?", "Distanza < 20 cm?",
                                 [do("motors", "停", "Stop", "Fermati"), BEEP,
                                  do("motors", "后退 1 圈", "Back 1 turn", "Indietro 1 giro"),
                                  do("motors", "转弯", "Turn", "Gira")],
                                 [do("motors", "向前走", "Drive forward", "Vai avanti")]))],
        }],
        "explain": [
            L("这个程序只用了学过的积木：等中间键（第 7 课）、无限循环（第 5 课）、如果……否则（第 9 课）、坦克电机（第 4 课）。",
              "This program uses only blocks you already know: wait for ENTER (lesson 7), forever (lesson 5), if… else (lesson 9), tank motors (lesson 4).",
              "Questo programma usa solo blocchi che conosci già: aspetta ENTER (lezione 7), forever (lezione 5), if… else (lezione 9), tank motors (lezione 4)."),
            L("设计新程序的方法：① 用一句话说出机器人要做什么。② 画出思路图：哪些步骤，问什么问题，“是”和“否”各做什么。③ 为每个方框找到积木。④ 一小块一小块地测试。⑤ 每次只改一个数字，看看有什么变化。",
              "A method for new programs: ① Say in one sentence what the robot should do. ② Draw the flowchart: which steps, which questions, what happens on yes and on no. ③ Find a block for each box. ④ Test a small piece at a time. ⑤ Change one number at a time and watch what changes.",
              "Un metodo per i programmi nuovi: ① Di' in una frase cosa deve fare il robot. ② Disegna lo schema: quali passi, quali domande, cosa succede con sì e con no. ③ Trova un blocco per ogni riquadro. ④ Prova un pezzetto alla volta. ⑤ Cambia un numero alla volta e osserva cosa cambia."),
        ],
        "try": [
            L("在地上用书或盒子搭一个小迷宫，让机器人在里面走。", "Build a small maze on the floor with books or boxes and let the robot drive through it.", "Costruisci un piccolo labirinto per terra con libri o scatole e fai girare il robot dentro."),
            L("把 20 改成 10 或 40，看哪个效果最好。", "Change 20 to 10 or 40 and see which works best.", "Cambia 20 in 10 o 40 e guarda cosa funziona meglio."),
        ],
        "challenge": L("再加一个触碰传感器当保险杠：超声波没看到的东西，撞到了也要后退。",
                       "Add the touch sensor as a bumper: if the robot hits something the ultrasonic sensor missed, it backs up too.",
                       "Aggiungi il sensore di contatto come paraurti: se il robot urta qualcosa che gli ultrasuoni non hanno visto, torna indietro lo stesso."),
    },
]


# ---------------------------------------------------------------- lesson 0: how blocks work

LESSON0 = {
    "slug": "00-blocks",
    "title": L("积木是怎么工作的", "How blocks work", "Come funzionano i blocchi"),
    "goal": L("认识编辑器、积木的形状和颜色，以及怎样读思路图。",
              "Get to know the editor, the shapes and colours of the blocks, and how to read the flowcharts.",
              "Conoscere l'editor, le forme e i colori dei blocchi e come leggere gli schemi."),
    "intro": L("BrickCode 里的程序是用积木拼出来的。每块积木是一条命令，拼在一起，就说明了机器人要做什么。这一课先认识编辑器和积木，从第 1 课开始编程。",
               "In BrickCode a program is built from blocks. Each block is an instruction; snapped together, they tell the robot what to do. This lesson introduces the editor and the blocks; programming starts in lesson 1.",
               "In BrickCode un programma si costruisce con i blocchi. Ogni blocco è un'istruzione; agganciati insieme, dicono al robot cosa fare. Questa lezione presenta l'editor e i blocchi; dalla lezione 1 si programma. BrickCode non ha la versione italiana, quindi i blocchi e i menu sono in inglese: in queste lezioni i nomi dei blocchi sono scritti come appaiono sullo schermo."),
    "editor_h": L("编辑器", "The editor", "L'editor"),
    "editor": [
        L("**模拟器：** 一个虚拟的程序块。不用机器人，也能看到屏幕、听到声音、看到电机转动。",
          "**Simulator:** a virtual brick. It shows the screen, plays the sounds and turns the motors without the real robot.",
          "**Simulatore:** un mattoncino virtuale. Mostra lo schermo, suona e fa girare i motori anche senza il robot."),
        L("**积木类别：** 每种颜色是一类积木。点一下类别，就能看到里面的积木。",
          "**Categories:** each colour is a family of blocks. Click a category to see its blocks.",
          "**Categorie:** ogni colore è una famiglia di blocchi. Fai clic su una categoria per vederne i blocchi."),
        L("**编程区：** 把积木拖到这里拼起来。不要的积木拖回类别区就删掉了。",
          "**Workspace:** drag the blocks here and snap them together. Drag a block back onto the categories to delete it.",
          "**Area di lavoro:** trascina qui i blocchi e agganciali. Per cancellare un blocco, trascinalo di nuovo sulle categorie."),
        L("**下载：** 把程序存成一个文件，再拷贝到程序块上（见首页“开始编程”）。",
          "**Download:** saves the program as a file to copy onto the brick (see Getting started on the home page).",
          "**Download:** salva il programma in un file da copiare sul mattoncino (vedi Per cominciare nella pagina iniziale)."),
        L("**积木 / JavaScript：** 在积木和文字代码之间切换。网站上每个程序都可以复制代码，粘贴到 JavaScript 里，再切回积木。",
          "**Blocks / JavaScript:** switches between blocks and text code. Every program on this site can be copied, pasted into JavaScript and turned back into blocks.",
          "**Blocchi / JavaScript:** passa dai blocchi al codice testuale e viceversa. Ogni programma del sito si può copiare, incollare in JavaScript e ritrasformare in blocchi."),
    ],
    "shapes_h": L("积木的形状", "Block shapes", "Le forme dei blocchi"),
    "shapes_intro": L("积木的形状说明它能拼在哪里，就像拼图一样。",
                      "The shape of a block tells you where it fits, like a jigsaw piece.",
                      "La forma di un blocco dice dove si incastra, come un pezzo di puzzle."),
    "shapes": [
        (["onstart", "forever", "buttonEvent"],
         L("开始积木", "Hat blocks", "Blocchi di partenza"),
         L("上面是圆的，下面有缺口。程序从它们开始。**当开机时** 运行一次；**无限循环** 一遍又一遍地运行；**当按钮……按下时** 这样的事件积木在某件事发生时运行。",
           "Rounded on top, with a slot underneath. Programs start from them. **on start** runs once; **forever** runs again and again; event blocks such as **on button … pressed** run when something happens.",
           "Arrotondati in alto, con un incavo sotto. I programmi partono da qui. **on start** viene eseguito una volta; **forever** ancora e ancora; i blocchi evento come **on button … pressed** quando succede qualcosa.")),
        (["showLargeString", "motorRun"],
         L("命令积木", "Command blocks", "Blocchi comando"),
         L("上面有缺口，下面有凸起，可以一块接一块地拼起来。每块做一件事：写字、演奏一个音、让电机转动。",
           "A notch on top and a bump underneath, so they stack one under another. Each one does one thing: write text, play a note, turn a motor.",
           "Un incavo sopra e una sporgenza sotto, così si impilano uno sotto l'altro. Ognuno fa una cosa: scrivere, suonare una nota, far girare un motore.")),
        (["distance", "getVar"],
         L("数值积木", "Value blocks", "Blocchi valore"),
         L("圆形的积木给出一个数字，比如超声波传感器测到的距离。它们放进别的积木的圆形空位里。",
           "Round blocks give a number, for example the distance measured by the ultrasonic sensor. They go into the round holes of other blocks.",
           "I blocchi tondi danno un numero, per esempio la distanza misurata dal sensore a ultrasuoni. Vanno nei fori tondi degli altri blocchi.")),
        (["touchPressed", "compare"],
         L("判断积木", "Yes/no blocks", "Blocchi sì/no"),
         L("六边形的积木回答一个问题，答案只有“是”（true）或“否”（false），比如“触碰传感器被按下了吗？”。它们放进 **如果** 积木的六边形空位里。",
           "Hexagonal blocks answer a question with yes (true) or no (false), for example \"is the touch sensor pressed?\". They go into the hexagonal hole of an **if** block.",
           "I blocchi esagonali rispondono a una domanda con sì (true) o no (false), per esempio \"il sensore di contatto è premuto?\". Vanno nel foro esagonale di un blocco **if**.")),
        (["repeat", "ifelse"],
         L("包裹积木", "C blocks", "Blocchi a C"),
         L("形状像字母 C，可以把别的积木包在里面。**重复** 把里面的积木执行好几次；**如果** 只在回答是“是”的时候执行里面的积木。",
           "Shaped like a C, they hold other blocks inside. **repeat** runs the blocks inside several times; **if** runs them only when the answer is yes.",
           "Hanno la forma di una C e contengono altri blocchi. **repeat** esegue i blocchi interni più volte; **if** solo quando la risposta è sì.")),
    ],
    "rules_h": L("程序怎样运行", "How a program runs", "Come funziona un programma"),
    "rules": [
        L("**从上到下：** 积木按顺序一块一块地执行，一块执行完才轮到下一块。",
          "**Top to bottom:** the blocks run in order, one at a time; each block finishes before the next one starts.",
          "**Dall'alto in basso:** i blocchi vengono eseguiti in ordine, uno alla volta; ognuno finisce prima che cominci il successivo."),
        L("**要拼上：** 只有接在开始积木下面的积木才会运行。没接上的积木会变成灰色，程序不理它们。把积木拖到另一块旁边，看到连接的提示再松手。",
          "**Snap them in:** only blocks attached under a hat block run. Loose blocks turn grey and the program ignores them. Drag a block next to another and let go when you see the connection highlight.",
          "**Agganciali:** vengono eseguiti solo i blocchi agganciati sotto un blocco di partenza. Quelli staccati diventano grigi e il programma li ignora. Avvicina un blocco a un altro e lascialo quando vedi il segno di aggancio."),
        L("**同时运行：** 一个程序可以有好几个开始积木。**当开机时**、**无限循环** 和事件积木各自运行，互相不等待。",
          "**At the same time:** a program can have several hat blocks. **on start**, **forever** and the event blocks each run on their own without waiting for each other.",
          "**Contemporaneamente:** un programma può avere più blocchi di partenza. **on start**, **forever** e i blocchi evento funzionano ognuno per conto suo, senza aspettarsi."),
    ],
    "fields_h": L("积木上可以改的地方", "Parts you can change", "Le parti che puoi cambiare"),
    "fields_blocks": ["showLargeString", "pauseUntilButton", "touchPauseUntil"],
    "fields": [
        L("**白色椭圆：** 点一下，输入文字或数字。", "**White ovals:** click and type a text or a number.", "**Ovali bianchi:** fai clic e scrivi un testo o un numero."),
        L("**小三角：** 打开一个列表来选择，比如哪个按钮，按下还是松开。", "**Small triangles:** open a list to choose from, for example which button, pressed or released.", "**Triangolini:** aprono un elenco tra cui scegliere, per esempio quale pulsante, premuto o rilasciato."),
        L("**端口图片：** 选择传感器接在哪个端口，必须和连接线一致：光线 1、超声波 2、触碰 3、声音 4。电机积木用 A、B、C、D 选端口。",
          "**Port picture:** chooses the port of the sensor and must match the cable: light 1, ultrasonic 2, touch 3, sound 4. Motor blocks use A, B, C, D.",
          "**Immagine della porta:** sceglie la porta del sensore e deve corrispondere al cavo: luce 1, ultrasuoni 2, contatto 3, suono 4. I blocchi dei motori usano A, B, C, D."),
        L("**⊕ 和 ⊖：** 显示或隐藏积木的附加部分，比如电机转多远，或者 **如果** 积木的 **否则**。",
          "**⊕ and ⊖:** show or hide extra parts of a block, such as how far a motor turns, or the **else** of an **if** block.",
          "**⊕ e ⊖:** mostrano o nascondono parti aggiuntive di un blocco, come quanto gira un motore o l'**else** di un blocco **if**."),
    ],
    "colours_h": L("颜色和类别", "Colours and categories", "Colori e categorie"),
    "colours_intro": L("积木的颜色和它所在类别的颜色一样，看颜色就知道去哪里找。这套机器人的传感器积木在 **NXT** 类别里；**传感器** 类别是给 EV3 传感器用的。",
                       "A block has the colour of its category, so the colour tells you where to find it. The sensor blocks for this kit are in the **NXT** category; the **Sensors** category is for EV3 sensors.",
                       "Un blocco ha il colore della sua categoria, quindi il colore dice dove trovarlo. I blocchi dei sensori di questo kit sono nella categoria **NXT**; la categoria **Sensors** è per i sensori EV3."),
    "flow_h": L("怎样读思路图", "How to read the flowcharts", "Come leggere gli schemi"),
    "flow_intro": L("每一课和每个项目都有一张思路图，用简单的形状画出程序在做什么。先看思路图，再看积木。",
                    "Every lesson and project has a flowchart that shows what the program does with simple shapes. Look at the flowchart first, then at the blocks.",
                    "Ogni lezione e ogni progetto ha uno schema che mostra con forme semplici cosa fa il programma. Guarda prima lo schema, poi i blocchi."),
    "flow_items": [
        L("**圆角标签：** 程序从这里开始（当开机时、无限循环或事件）。", "**Rounded label:** where a script starts (on start, forever or an event).", "**Etichetta arrotondata:** dove parte uno script (on start, forever o un evento)."),
        L("**彩色方框：** 一个动作。颜色和积木的类别一样。", "**Coloured box:** an action. The colour is the category of the block.", "**Riquadro colorato:** un'azione. Il colore è quello della categoria del blocco."),
        L("**六边形：** 一个问题。回答“是”走左边，回答“否”走右边。", "**Hexagon:** a question. Yes goes left, no goes right.", "**Esagono:** una domanda. Con sì si va a sinistra, con no a destra."),
        L("**绿色方框和回头的箭头：** 重复里面的步骤。", "**Green box with a return arrow:** repeat the steps inside.", "**Riquadro verde con freccia di ritorno:** ripeti i passi all'interno."),
        L("**回到顶部的箭头：** 无限循环，做完又从头开始。", "**Arrow back to the top:** forever, start again from the top.", "**Freccia che torna in cima:** forever, ricomincia dall'inizio."),
    ],
    "flow_example": [forever(do("brick", "一个动作", "An action", "Un'azione"),
                             ask("nxt", "一个问题？", "A question?", "Una domanda?",
                                 [do("music", "回答是“是”", "If yes", "Se sì")], [do("motors", "回答是“否”", "If no", "Se no")]),
                             loop("重复 2 次", "Repeat 2 times", "Ripeti 2 volte", do("motors", "重复的动作", "Repeated action", "Azione ripetuta")))],
    "test_h": L("在哪里测试", "Where to test", "Dove provare"),
    "test": L("**模拟器** 可以测试屏幕、声音、按钮和电机。传感器要在真机器人上测试：把程序下载到程序块上，方法见首页的“开始编程”。",
              "The **simulator** is enough for the screen, sounds, buttons and motors. Sensors need the real robot: download the program to the brick as described in Getting started on the home page.",
              "Il **simulatore** basta per schermo, suoni, pulsanti e motori. I sensori vanno provati sul robot vero: scarica il programma sul mattoncino come spiegato in Per cominciare nella pagina iniziale."),
}


# ---------------------------------------------------------------- project flowcharts

GO_FORWARD = do("motors", "向前走", "Drive forward", "Vai avanti")
BACK_TURN = [do("motors", "后退 1 圈", "Back 1 turn", "Indietro 1 giro"), do("motors", "转弯", "Turn", "Gira")]
SCREEN_ENTER = do("brick", "屏幕：按中间键", "Screen: press ENTER", "Schermo: premi ENTER")

PROJECT_FLOWS = {
    "01": [start(SCREEN_ENTER, WAIT_ENTER,
                 do("motors", "电机 A 转 1 圈", "Motor A: 1 turn", "Motore A: 1 giro"),
                 do("motors", "电机 B 转 1 圈", "Motor B: 1 turn", "Motore B: 1 giro"),
                 do("motors", "电机 C 转 1 圈", "Motor C: 1 turn", "Motore C: 1 giro"),
                 do("motors", "电机 D 转 1 圈", "Motor D: 1 turn", "Motore D: 1 giro"),
                 do("brick", "屏幕：Done", "Screen: Done", "Schermo: Done"))],
    "02": [event("brick", "按 ◀ 或 ▶ 时", "When ◀ or ▶ is pressed", "Quando premi ◀ o ▶",
                 do("variables", "选另一个电机", "Choose another motor", "Scegli un altro motore")),
           event("brick", "按中间键时", "When ENTER is pressed", "Quando premi ENTER",
                 do("motors", "角度归零", "Reset the angle to 0", "Azzera l'angolo")),
           forever(ask("brick", "按着 ▲ 或 ▼？", "▲ or ▼ held down?", "▲ o ▼ tenuto premuto?",
                       [do("motors", "选中的电机转动", "The chosen motor turns", "Il motore scelto gira")],
                       [do("motors", "电机停", "The motor stops", "Il motore si ferma")]),
                   ask("nxt", "距离 < 15 厘米？", "Distance < 15 cm?", "Distanza < 15 cm?",
                       [do("brick", "红灯", "Red light", "Luce rossa")],
                       [ask("nxt", "触碰传感器按下？", "Touch pressed?", "Contatto premuto?",
                            [do("brick", "橙灯", "Orange light", "Luce arancione")],
                            [do("brick", "绿灯", "Green light", "Luce verde")])]),
                   do("brick", "屏幕：6 行数值", "Screen: 6 lines of values", "Schermo: 6 righe di valori"))],
    "03": [start(SCREEN_ENTER, WAIT_ENTER, GO_FORWARD),
           event("nxt", "触碰传感器按下时", "When the touch sensor is pressed", "Quando premi il sensore di contatto",
                 BEEP, *BACK_TURN, GO_FORWARD)],
    "04": [start(SCREEN_ENTER, WAIT_ENTER),
           forever(ask("nxt", "距离 < 20 厘米？", "Distance < 20 cm?", "Distanza < 20 cm?",
                       [do("motors", "停", "Stop", "Fermati"), BEEP, *BACK_TURN], [GO_FORWARD]))],
    "05": [start(do("brick", "屏幕：Clap!", "Screen: Clap!", "Schermo: Clap!")),
           forever(ask("nxt", "声音 > 60？", "Sound > 60?", "Suono > 60?",
                       [do("variables", "running 开↔关", "Switch running on/off", "Inverti running (sì↔no)"),
                        ask("variables", "running？", "running?", "running?",
                            [GO_FORWARD], [do("motors", "停", "Stop", "Fermati")]),
                        wait("等 0.5 秒", "Wait 0.5 s", "Aspetta 0,5 s")], []))],
    "06": [start(SCREEN_ENTER, WAIT_ENTER),
           forever(do("variables", "error = 光线 − 45", "error = light − 45", "error = luce − 45"),
                   do("motors", "左轮 30 + error，右轮 30 − error", "Left 30 + error, right 30 − error", "Sinistra 30 + error, destra 30 − error"))],
    "07": [start(do("nxt", "“很近”= 15 厘米", "\"Near\" = 15 cm", "\"Vicino\" = 15 cm")),
           event("nxt", "物体靠近时", "When an object comes near", "Quando un oggetto si avvicina",
                 do("brick", "红灯", "Red light", "Luce rossa"), BEEP),
           event("nxt", "检测到物体时", "When an object is detected", "Quando un oggetto viene rilevato",
                 ask("nxt", "距离 > 15？", "Distance > 15?", "Distanza > 15?", [do("brick", "绿灯", "Green light", "Luce verde")], [])),
           forever(do("brick", "屏幕：距离", "Screen: distance", "Schermo: distanza"), wait("等 0.1 秒", "Wait 0.1 s", "Aspetta 0,1 s"))],
    "08": [event("nxt", "触碰传感器按下时", "When the touch sensor is pressed", "Quando premi il sensore di contatto",
                 do("variables", "playing 开↔关", "Switch playing on/off", "Inverti playing (sì↔no)")),
           forever(do("nxt", "d = 距离", "d = distance", "d = distanza"),
                   ask("logic", "playing，并且 5 ≤ d < 65？", "playing and 5 ≤ d < 65?", "playing e 5 ≤ d < 65?",
                       [do("math", "用 d 选一个音", "Pick a note from d", "Scegli una nota da d"),
                        do("music", "演奏这个音", "Play the note", "Suona la nota")],
                       [do("brick", "提示，橙灯", "Hint on screen, orange light", "Messaggio, luce arancione")]))],
    "09": [forever(do("nxt", "等触碰", "Wait for a touch", "Aspetta un tocco"),
                   do("brick", "红灯，随机等 1.5–5 秒", "Red light, random wait 1.5–5 s", "Luce rossa, attesa casuale 1,5–5 s"),
                   ask("nxt", "等的时候按了？", "Pressed while waiting?", "Premuto durante l'attesa?",
                       [do("music", "太早了！嘘声", "Too early! Boo", "Troppo presto! Buu")],
                       [do("brick", "绿灯 GO!", "Green light, GO!", "Luce verde, GO!"),
                        do("control", "计时，直到按下", "Time until the press", "Misura il tempo fino alla pressione"),
                        ask("variables", "比纪录快？", "Faster than the record?", "Più veloce del record?",
                            [do("music", "新纪录！欢呼", "New record! Cheers", "Nuovo record! Applausi")], [])]),
                   wait("等 1 秒", "Wait 1 s", "Aspetta 1 s"))],
    "10": [event("brick", "按中间键时", "When ENTER is pressed", "Quando premi ENTER",
                 do("variables", "纪录归零", "Reset the record", "Azzera il record")),
           forever(do("nxt", "读声音", "Read the sound level", "Leggi il suono"),
                   do("motors", "指针转到 声音 × 0.9 度", "Needle to sound × 0.9°", "Lancetta a suono × 0,9°"),
                   do("brick", "屏幕：音量条和纪录", "Screen: bar and record", "Schermo: barra e record"),
                   ask("nxt", "声音 > 80？", "Sound > 80?", "Suono > 80?",
                       [do("brick", "红灯", "Red light", "Luce rossa")],
                       [ask("nxt", "声音 > 40？", "Sound > 40?", "Suono > 40?",
                            [do("brick", "橙灯", "Orange light", "Luce arancione")],
                            [do("brick", "绿灯", "Green light", "Luce verde")])]))],
    "11": [event("brick", "按中间键时", "When ENTER is pressed", "Quando premi ENTER",
                 do("motors", "A 和 D 角度归零", "Zero the angles of A and D", "Azzera gli angoli di A e D")),
           event("nxt", "触碰传感器按下时", "When the touch sensor is pressed", "Quando premi il sensore di contatto",
                 do("music", "喇叭", "Horn", "Clacson")),
           forever(do("motors", "速度 = D 的角度", "Speed = angle of D", "Velocità = angolo di D"),
                   do("motors", "转向 = A 的角度", "Steering = angle of A", "Sterzo = angolo di A"),
                   ask("nxt", "向前走，并且距离 < 15？", "Going forward and distance < 15?", "Avanti e distanza < 15?",
                       [do("variables", "速度 = 0，红灯", "Speed = 0, red light", "Velocità = 0, luce rossa")],
                       [do("brick", "绿灯", "Green light", "Luce verde")]),
                   do("motors", "左轮 速度 + 转向，右轮 速度 − 转向", "Left speed + steering, right speed − steering", "Sinistra velocità + sterzo, destra velocità − sterzo"))],
    "12": [start(do("brick", "屏幕：locked", "Screen: locked", "Schermo: locked")),
           forever(ask("variables", "箱子关着？", "Box closed?", "Scrigno chiuso?",
                       [do("nxt", "数 3 秒内拍了几下", "Count the claps within 3 s", "Conta i battiti entro 3 s"),
                        ask("variables", "正好 3 下？", "Exactly 3 claps?", "Esattamente 3 battiti?",
                            [do("motors", "A 转 90°，打开，欢呼", "A turns 90°, opens, fanfare", "A gira di 90°, si apre, fanfara")],
                            [do("music", "错误的声音", "Error sound", "Suono di errore")])],
                       [ask("nxt", "触碰传感器按下？", "Touch pressed?", "Contatto premuto?",
                            [do("motors", "A 转回来，关上", "A turns back, closes", "A torna indietro, si chiude")], [])]))],
    "13": [forever(ask("nxt", "被摸了？", "Touched?", "Toccato?",
                       [do("brick", "爱心眼睛，扭一扭", "Heart eyes, wiggle", "Occhi a cuore, scodinzola")],
                       [ask("nxt", "声音很大？", "Loud noise?", "Rumore forte?",
                            [do("motors", "头晕，转圈", "Dizzy, spin round", "Stordito, giravolta")],
                            [ask("nxt", "距离 < 60？", "Distance < 60?", "Distanza < 60?",
                                 [do("motors", "开心，跟到 20 厘米", "Happy, follow at 20 cm", "Felice, segue a 20 cm")],
                                 [do("music", "孤单，每 5 秒呜呜叫", "Lonely, whines every 5 s", "Triste, guaisce ogni 5 s")])])]))],
    "14": [start(do("motors", "A 角度归零", "Zero the angle of A", "Azzera l'angolo di A")),
           forever(loop("从 −80° 到 80°，每次 5°", "From −80° to 80°, 5° at a time", "Da −80° a 80°, 5° alla volta",
                        do("motors", "A 转到这个角度", "Turn A to this angle", "Ruota A a questo angolo"),
                        do("nxt", "测距离", "Measure the distance", "Misura la distanza"),
                        do("brick", "在屏幕上画点", "Draw a dot on the screen", "Disegna un punto sullo schermo")),
                   do("motors", "指向最近的物体，嘀", "Point at the nearest object, beep", "Punta l'oggetto più vicino, beep"),
                   do("loops", "再从 80° 扫回 −80°", "Sweep back from 80° to −80°", "Scansione di ritorno da 80° a −80°"))],
    "15": [start(do("nxt", "等触碰", "Wait for a touch", "Aspetta un tocco"),
                 loop("重复 3 次", "Repeat 3 times", "Ripeti 3 volte",
                      do("brick", "显示 3、2、1，嘀", "Show 3, 2, 1 and beep", "Mostra 3, 2, 1 e beep")),
                 do("brick", "FIGHT!", "FIGHT!", "FIGHT!")),
           forever(ask("nxt", "光线 < 40（边线）？", "Light < 40 (edge)?", "Luce < 40 (bordo)?",
                       [do("motors", "后退，转弯", "Back up and turn", "Indietro e gira")],
                       [ask("nxt", "距离 < 40？", "Distance < 40?", "Distanza < 40?",
                            [do("motors", "全速推！", "Push at full speed!", "Spingi al massimo!")],
                            [do("motors", "原地转圈找对手", "Spin to find the opponent", "Gira per cercare l'avversario")])]))],
    "16": [event("brick", "按 ◀ 或 ▶ 时", "When ◀ or ▶ is pressed", "Quando premi ◀ o ▶",
                 do("variables", "选图案", "Choose a drawing", "Scegli il disegno")),
           forever(WAIT_ENTER,
                   ask("variables", "选的是花？", "Flower chosen?", "Scelto il fiore?",
                       [loop("重复 8 次", "Repeat 8 times", "Ripeti 8 volte",
                             do("motors", "画弧线 2 秒", "Curve for 2 s", "Curva per 2 s"),
                             do("motors", "小转弯", "Short turn", "Piccola svolta"))],
                       [do("motors", "螺旋、波浪或惊喜", "Spiral, waves or surprise", "Spirale, onde o sorpresa")]),
                   do("music", "停，魔法声", "Stop, magic sound", "Stop, suono magico"))],
    "17": [start(do("brick", "屏幕：计数", "Screen: counts", "Schermo: conteggi")),
           forever(do("nxt", "等触碰", "Wait for a touch", "Aspetta un tocco"),
                   do("nxt", "读光线", "Read the light", "Leggi la luce"),
                   ask("nxt", "光线 > 45？", "Light > 45?", "Luce > 45?",
                       [do("motors", "白色：+1，A 拨向一边", "White: +1, A flicks one way", "Bianco: +1, A spinge da una parte")],
                       [do("motors", "黑色：+1，A 拨向另一边", "Black: +1, A flicks the other way", "Nero: +1, A spinge dall'altra")]),
                   do("brick", "屏幕：计数", "Screen: counts", "Schermo: conteggi"),
                   do("nxt", "等松开", "Wait for release", "Aspetta il rilascio"))],
}

# Lessons to do before each project
PROJECT_LESSONS = {
    "01": [1, 3, 7], "02": [6, 8, 9, 10], "03": [4, 7, 10], "04": [4, 7, 9, 11], "05": [4, 9, 10],
    "06": [4, 8, 10], "07": [8, 9, 10], "08": [8, 9, 10], "09": [7, 9, 10], "10": [3, 8, 10],
    "11": [3, 4, 6, 8, 9, 10], "12": [3, 8, 9, 10], "13": [4, 8, 9, 10], "14": [3, 5, 8, 10],
    "15": [4, 5, 8, 9], "16": [4, 5, 6, 10], "17": [3, 7, 8, 9, 10],
}


def lesson_projects(num):
    """Projects that list this lesson as a prerequisite."""
    return [p for p, ls in PROJECT_LESSONS.items() if num in ls]


# ---------------------------------------------------------------- UI strings

LT = {
    "zh": {
        "nav_learn": "学编程",
        "learn_h": "一步一步学编程",
        "learn_intro": "先认识积木，再一课一课地学。每一课只学几块新积木，有一个小程序、一张思路图、动手试试和一个挑战。学完这些课，项目里的程序就都能看懂了。",
        "learn_btn": "从第 0 课开始",
        "lesson": "第 {n} 课",
        "goal_h": "这一课的目标",
        "setup_h": "准备",
        "new_h": "新积木",
        "category": "类别",
        "flow_h": "程序的思路",
        "program_h": "积木程序",
        "explain_h": "它是怎么工作的",
        "try_h": "动手试试",
        "challenge_h": "挑战",
        "used_in_h": "用到这一课的项目",
        "sim_ok": "可以在模拟器里试",
        "robot_needed": "需要真机器人（传感器）",
        "show_js": "显示 JavaScript 代码（可以复制）",
        "yes": "是", "no": "否", "again": "再来", "done": "做完", "end": "结束",
        "proj_flow_h": "程序的思路",
        "proj_blocks_h": "积木程序",
        "proj_lessons_h": "先学这些课",
        "proj_code_h": "JavaScript 代码",
        "all_lessons": "所有课程",
        "home_learn_text": "不会编程也没关系。第 0 课介绍积木，第 1 到第 11 课一步一步地教，每一课都有积木图和思路图。",
        "print_learn_intro": "每一课都有积木程序和思路图。扫描二维码打开这一课的网页。",
    },
    "en": {
        "nav_learn": "Learn",
        "learn_h": "Learn to program, step by step",
        "learn_intro": "Start with how blocks work, then go one lesson at a time. Each lesson adds a few new blocks and has a small program, a flowchart, things to try and a challenge. After these lessons you can understand every project.",
        "learn_btn": "Start with lesson 0",
        "lesson": "Lesson {n}",
        "goal_h": "Goal",
        "setup_h": "Set-up",
        "new_h": "New blocks",
        "category": "category",
        "flow_h": "How the program works",
        "program_h": "The program in blocks",
        "explain_h": "How it works",
        "try_h": "Try it",
        "challenge_h": "Challenge",
        "used_in_h": "Projects that use this lesson",
        "sim_ok": "Works in the simulator",
        "robot_needed": "Needs the real robot (sensors)",
        "show_js": "Show the JavaScript code (to copy)",
        "yes": "yes", "no": "no", "again": "again", "done": "done", "end": "end",
        "proj_flow_h": "How the program works",
        "proj_blocks_h": "The program in blocks",
        "proj_lessons_h": "Lessons to do first",
        "proj_code_h": "JavaScript code",
        "all_lessons": "All lessons",
        "home_learn_text": "No programming experience needed. Lesson 0 introduces the blocks; lessons 1 to 11 teach step by step, each with block pictures and a flowchart.",
        "print_learn_intro": "Each lesson has its program in blocks and a flowchart. Scan the QR code to open the lesson online.",
    },
    "it": {
        "nav_learn": "Impara",
        "learn_h": "Impara a programmare, passo dopo passo",
        "learn_intro": "Comincia da come funzionano i blocchi, poi procedi una lezione alla volta. Ogni lezione aggiunge pochi blocchi nuovi e ha un programmino, uno schema, delle prove e una sfida. Finite le lezioni, capirai tutti i progetti.",
        "learn_btn": "Comincia dalla lezione 0",
        "lesson": "Lezione {n}",
        "goal_h": "Obiettivo",
        "setup_h": "Preparazione",
        "new_h": "Blocchi nuovi",
        "category": "categoria",
        "flow_h": "Come funziona il programma",
        "program_h": "Il programma a blocchi",
        "explain_h": "Come funziona",
        "try_h": "Prova",
        "challenge_h": "Sfida",
        "used_in_h": "Progetti che usano questa lezione",
        "sim_ok": "Funziona nel simulatore",
        "robot_needed": "Serve il robot vero (sensori)",
        "show_js": "Mostra il codice JavaScript (da copiare)",
        "yes": "sì", "no": "no", "again": "ancora", "done": "finito", "end": "fine",
        "proj_flow_h": "Come funziona il programma",
        "proj_blocks_h": "Il programma a blocchi",
        "proj_lessons_h": "Lezioni da fare prima",
        "proj_code_h": "Codice JavaScript",
        "all_lessons": "Tutte le lezioni",
        "home_learn_text": "Non serve saper programmare. La lezione 0 presenta i blocchi; le lezioni da 1 a 11 insegnano passo dopo passo, ognuna con le immagini dei blocchi e uno schema.",
        "print_learn_intro": "Ogni lezione ha il programma a blocchi e lo schema. Il codice QR apre la lezione online.",
    },
}


# ---------------------------------------------------------------- block images to render

def _strip(code):
    return "\n".join(l for l in code.splitlines() if not l.strip().startswith("//")).strip() + "\n"


def render_list():
    items = []
    for bid, b in BLOCKS.items():
        item = {"id": "b-" + bid, "code": b["code"], "mode": b.get("mode", "program")}
        if "find" in b:
            item["find"] = b["find"]
        items.append(item)
    for lesson in LESSONS:
        for prog in lesson["programs"]:
            items.append({"id": prog["id"], "code": prog["code"]})
    for f in sorted((ROOT / "examples").glob("[0-9][0-9]-*.ts")):
        items.append({"id": "p" + f.name[:2], "code": _strip(f.read_text(encoding="utf-8")), "density": 1.5})
    return items


RENDER = render_list()
