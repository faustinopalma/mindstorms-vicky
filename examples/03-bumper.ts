// EN: Bumper robot. Drives forward; when the touch sensor hits something, it beeps, backs up and turns.
// 中文：碰撞机器人。机器人向前走；触碰传感器碰到东西时，它会发出提示音，后退并转弯。
// IT: Robot paraurti. Va avanti; quando il sensore di contatto urta qualcosa, emette un suono, torna indietro e gira.
//
// Ports / 端口 / Porte: B = left motor 左电机 motore sinistro, C = right motor 右电机 motore destro, 3 = touch 触碰 contatto

sensors.nxtTouch3.onEvent(ButtonEvent.Pressed, function () {
    music.playTone(880, 200)
    motors.largeBC.tank(-40, -40, 1, MoveUnit.Rotations)
    motors.largeBC.tank(40, -40, 1, MoveUnit.Rotations)
    motors.largeBC.tank(50, 50)
})
brick.showLargeString("Press the", 1)
brick.showLargeString("centre button", 2)
brick.buttonEnter.pauseUntil(ButtonEvent.Pressed)
motors.largeBC.tank(50, 50)
