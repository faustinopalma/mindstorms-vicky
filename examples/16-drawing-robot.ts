// EN: Drawing robot. Fix a felt-tip pen to the back of a two-wheeled robot, with the tip touching a large sheet
//     of paper, and the robot draws patterns while it drives. LEFT and RIGHT choose the drawing, ENTER
//     starts it. If you build a pen lifter on motor A, the program lifts the pen between drawings.
// 中文：画画机器人。在两轮机器人的后面固定一支水彩笔，笔尖碰到一大张纸，机器人一边走一边画出图案。
//     用左右键选择图案，按中间键开始画。如果在电机 A 上做了一个抬笔装置，程序会在两幅画之间把笔抬起来。
// IT: Robot disegnatore. Fissa un pennarello sul retro di un robot a due ruote, con la punta appoggiata su un
//     grande foglio, e il robot disegna mentre si muove. SINISTRA e DESTRA scelgono il disegno, ENTER lo
//     avvia. Se costruisci un alzapenna sul motore A, il programma solleva la penna tra un disegno e l'altro.
//
// Ports / 端口 / Porte: B = left motor 左电机 motore sinistro, C = right motor 右电机 motore destro,
//                       A = pen lifter (optional) 抬笔电机（可选） alzapenna (facoltativo)
//
// EN: With a pen lifter on motor A, set PEN_LIFTER to true and start with the pen up.
// 中文：如果在电机 A 上做了抬笔装置，把 PEN_LIFTER 改成 true，开始时笔要抬起。
// IT: Con l'alzapenna sul motore A, imposta PEN_LIFTER a true e parti con la penna sollevata.

let PEN_LIFTER = false
let drawings = ["flower", "spiral", "waves", "surprise"]
let choice = 0

motors.largeA.setBrake(true)

function penUp() {
    if (PEN_LIFTER) {
        motors.largeA.run(20, 45, MoveUnit.Degrees)
    }
}

function penDown() {
    if (PEN_LIFTER) {
        motors.largeA.run(-20, 45, MoveUnit.Degrees)
    }
}

function showMenu() {
    brick.showLargeString("DRAWING ROBOT", 1)
    brick.showLargeString("< " + drawings[choice] + " >", 3)
    brick.showLargeString("ENTER = draw", 5)
}

brick.buttonLeft.onEvent(ButtonEvent.Pressed, function () {
    choice = (choice + drawings.length - 1) % drawings.length
    showMenu()
})
brick.buttonRight.onEvent(ButtonEvent.Pressed, function () {
    choice = (choice + 1) % drawings.length
    showMenu()
})

showMenu()
forever(function () {
    brick.buttonEnter.pauseUntil(ButtonEvent.Pressed)
    brick.showLargeString("drawing...", 5)
    brick.setStatusLight(StatusLight.GreenPulse)
    penDown()
    if (choice == 0) {
        for (let i = 0; i < 8; i++) {
            motors.largeBC.tank(50, 10, 2, MoveUnit.Seconds)
            motors.largeBC.tank(30, -30, 0.3, MoveUnit.Seconds)
        }
    } else if (choice == 1) {
        for (let left = 10; left <= 50; left += 2) {
            motors.largeBC.tank(left, 50, 0.5, MoveUnit.Seconds)
        }
    } else if (choice == 2) {
        for (let i = 0; i < 6; i++) {
            motors.largeBC.tank(50, 20, 1, MoveUnit.Seconds)
            motors.largeBC.tank(20, 50, 1, MoveUnit.Seconds)
        }
    } else {
        for (let i = 0; i < 10; i++) {
            motors.largeBC.tank(Math.randomRange(-40, 60), Math.randomRange(-40, 60), 1, MoveUnit.Seconds)
        }
    }
    motors.largeBC.stop()
    penUp()
    brick.setStatusLight(StatusLight.Green)
    music.playSoundEffect(sounds.expressionsMagicWand)
    showMenu()
})
