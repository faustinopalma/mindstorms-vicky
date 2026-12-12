// EN: Distance alarm. Uses the event blocks of the NXT ultrasonic sensor: the brick light turns red and beeps
//     when a hand comes closer than 15 cm, and turns green again when the hand moves away.
// 中文：距离警报。使用 NXT 超声波传感器的事件积木：手靠近到 15 厘米以内时，程序块的灯变红并发出提示音；
//     手移开后，灯重新变绿。
// IT: Allarme distanza. Usa i blocchi evento del sensore NXT a ultrasuoni: la luce del mattoncino diventa rossa e suona
//     quando una mano si avvicina a meno di 15 cm, e torna verde quando la mano si allontana.
//
// Ports / 端口 / Porte: 2 = ultrasonic 超声波 ultrasuoni

sensors.nxtUltrasonic2.setThreshold(NXTUltrasonicSensorEvent.ObjectNear, 15)
sensors.nxtUltrasonic2.onEvent(NXTUltrasonicSensorEvent.ObjectNear, function () {
    brick.setStatusLight(StatusLight.Red)
    music.playTone(880, 300)
})
sensors.nxtUltrasonic2.onEvent(NXTUltrasonicSensorEvent.ObjectDetected, function () {
    if (sensors.nxtUltrasonic2.distance() > 15) {
        brick.setStatusLight(StatusLight.Green)
    }
})
forever(function () {
    brick.showValue("distance cm", sensors.nxtUltrasonic2.distance(), 1)
    pause(100)
})
