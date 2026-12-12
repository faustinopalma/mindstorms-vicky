// Shows the distance measured by an NXT ultrasonic sensor on port 2
// and beeps when an object comes closer than 20 cm.
sensors.nxtUltrasonic2.setThreshold(NXTUltrasonicSensorEvent.ObjectNear, 20)
sensors.nxtUltrasonic2.onEvent(NXTUltrasonicSensorEvent.ObjectNear, function () {
    music.playTone(880, 200)
})
forever(function () {
    brick.showLargeValue("cm", sensors.nxtUltrasonic2.distance(), 1)
    pause(100)
})