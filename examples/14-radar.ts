// EN: Radar. Fix the ultrasonic sensor on the hub of motor A, pointing straight ahead, and start the program.
//     The motor sweeps the sensor from left to right and the screen draws a map of what it sees, like a
//     ship's radar: the brick is at the bottom centre, the arcs are 50 cm and 100 cm. At the end of each
//     sweep the sensor points at the closest object and beeps.
// 中文：雷达。把超声波传感器装在电机 A 的输出轴上，朝正前方，然后启动程序。电机带着传感器从左扫到右，
//     屏幕像轮船上的雷达一样画出它看到的东西：程序块在屏幕下方中间，两条弧线分别是 50 厘米和 100 厘米。
//     每扫完一次，传感器会指向最近的物体并发出“嘀”声。
// IT: Radar. Fissa il sensore a ultrasuoni sul mozzo del motore A, rivolto in avanti, e avvia il programma.
//     Il motore fa ruotare il sensore da sinistra a destra e lo schermo disegna una mappa di ciò che vede,
//     come il radar di una nave: il brick è in basso al centro, gli archi sono a 50 cm e a 100 cm.
//     Alla fine di ogni giro il sensore punta l'oggetto più vicino ed emette un bip.
//
// Ports / 端口 / Porte: A = radar motor 雷达电机 motore radar, 2 = ultrasonic 超声波 ultrasuoni

let CX = 89
let CY = 127

motors.largeA.setBrake(true)
motors.largeA.clearCounts()

function turnTo(angle: number) {
    let delta = angle - motors.largeA.angle()
    if (delta > 0) {
        motors.largeA.run(20, delta, MoveUnit.Degrees)
    } else if (delta < 0) {
        motors.largeA.run(-20, -delta, MoveUnit.Degrees)
    }
}

function drawGrid() {
    screen.fill(0)
    for (let a = -90; a <= 90; a += 6) {
        let r = a * Math.PI / 180
        screen.setPixel(CX + Math.round(50 * Math.sin(r)), CY - Math.round(50 * Math.cos(r)), 1)
        screen.setPixel(CX + Math.round(100 * Math.sin(r)), CY - Math.round(100 * Math.cos(r)), 1)
    }
    screen.fillRect(CX - 3, CY - 3, 7, 4, 1)
}

function sweep(from: number, to: number, step: number) {
    let nearest = 255
    let nearestAngle = 0
    drawGrid()
    for (let a = from; step > 0 ? a <= to : a >= to; a += step) {
        turnTo(a)
        pause(120)
        let d = sensors.nxtUltrasonic2.distance()
        let r = a * Math.PI / 180
        screen.drawLine(CX, CY, CX + Math.round(10 * Math.sin(r)), CY - Math.round(10 * Math.cos(r)), 1)
        if (d < 110) {
            screen.fillRect(CX + Math.round(d * Math.sin(r)) - 1, CY - Math.round(d * Math.cos(r)) - 1, 3, 3, 1)
        }
        if (d < nearest) {
            nearest = d
            nearestAngle = a
        }
    }
    if (nearest < 255) {
        turnTo(nearestAngle)
        screen.fillRect(0, 0, 178, 10, 0)
        screen.print("closest " + nearest + " cm", 2, 1, 1, image.font8)
        music.playTone(1200, 150)
        pause(1500)
    }
}

brick.showString("RADAR", 1)
forever(function () {
    sweep(-80, 80, 5)
    sweep(80, -80, -5)
})
