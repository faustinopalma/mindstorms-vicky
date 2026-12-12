// EN: Obstacle avoider. Drives forward; when the ultrasonic sensor sees something closer than 20 cm,
//     it stops, backs up and turns, without touching the obstacle.
// 中文：避障机器人。机器人向前走；当超声波传感器看到 20 厘米以内的东西时，它会停下、后退并转弯，
//     不会碰到障碍物。
// IT: Evita ostacoli. Va avanti; quando il sensore a ultrasuoni vede qualcosa a meno di 20 cm,
//     si ferma, torna indietro e gira senza toccare l'ostacolo.
//
// Ports / 端口 / Porte: B = left motor 左电机 motore sinistro, C = right motor 右电机 motore destro,
//                       2 = ultrasonic 超声波 ultrasuoni

brick.showLargeString("Press the", 1)
brick.showLargeString("centre button", 2)
brick.buttonEnter.pauseUntil(ButtonEvent.Pressed)
forever(function () {
    if (sensors.nxtUltrasonic2.distance() < 20) {
        motors.largeBC.stop()
        music.playTone(440, 200)
        motors.largeBC.tank(-40, -40, 1, MoveUnit.Rotations)
        motors.largeBC.tank(40, -40, 1, MoveUnit.Rotations)
    } else {
        motors.largeBC.tank(50, 50)
    }
    pause(20)
})
