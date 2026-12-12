// EN: Remote-control car with motors as knobs. Motors B and C drive the car. Motors A and D are not driven:
//     you turn them by hand, connected with the longest cables. D is the throttle (turn forward to go,
//     back to reverse), A is the steering wheel. ENTER sets both knobs back to zero. The car refuses to hit
//     anything closer than 15 cm in front, and the touch sensor is the horn.
// 中文：用电机当旋钮的遥控车。电机 B 和 C 驱动小车。电机 A 和 D 不通电：用最长的连接线接上，
//     用手转动它们。D 是油门（往前转就前进，往后转就后退），A 是方向盘。按中间键把两个旋钮归零。
//     前方 15 厘米以内有东西时，小车不会撞上去；触碰传感器是喇叭。
// IT: Auto radiocomandata con i motori come manopole. I motori B e C muovono l'auto. I motori A e D non
//     sono alimentati: li giri a mano, collegati con i cavi più lunghi. D è l'acceleratore (avanti per
//     andare, indietro per la retromarcia), A è il volante. ENTER riporta le due manopole a zero.
//     L'auto si ferma se c'è qualcosa a meno di 15 cm davanti; il sensore di contatto è il clacson.
//
// Ports / 端口 / Porte: B = left motor 左电机 motore sinistro, C = right motor 右电机 motore destro,
//                       D = throttle knob 油门旋钮 manopola acceleratore, A = steering knob 方向盘旋钮 manopola volante,
//                       2 = ultrasonic 超声波 ultrasuoni, 3 = touch 触碰 contatto

motors.largeA.clearCounts()
motors.largeD.clearCounts()
brick.buttonEnter.onEvent(ButtonEvent.Pressed, function () {
    motors.largeA.clearCounts()
    motors.largeD.clearCounts()
    music.playTone(880, 100)
})
sensors.nxtTouch3.onEvent(ButtonEvent.Pressed, function () {
    music.playSoundEffect(sounds.mechanicalHorn1)
})

brick.showLargeString("REMOTE CONTROL", 1)
brick.showLargeString("D = speed", 2)
brick.showLargeString("A = steer", 3)
forever(function () {
    let speed = Math.constrain(Math.idiv(motors.largeD.angle(), 2), -100, 100)
    let steer = Math.constrain(Math.idiv(motors.largeA.angle(), 3), -60, 60)
    if (Math.abs(speed) < 8) {
        speed = 0
    }
    let distance = sensors.nxtUltrasonic2.distance()
    if (speed > 0 && distance < 15) {
        speed = 0
        brick.setStatusLight(StatusLight.Red)
        brick.showLargeString("STOP! " + distance + " cm", 6)
    } else {
        brick.setStatusLight(StatusLight.Green)
        brick.showLargeString("ENTER = zero", 6)
    }
    if (speed == 0 && steer == 0) {
        motors.largeBC.stop()
    } else {
        motors.largeBC.tank(Math.constrain(speed + steer, -100, 100), Math.constrain(speed - steer, -100, 100))
    }
    brick.showLargeString("speed " + speed + " %", 4)
    brick.showLargeValue("steer", steer, 5)
    pause(20)
})
