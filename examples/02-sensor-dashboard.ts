// EN: Sensor dashboard. Shows the value of every sensor on the screen. Use it to check the cables and to find
//     the numbers for your own programs (for example the light value on white and on black).
// 中文：传感器面板。在屏幕上显示每个传感器的数值。可以用来检查连接线，也可以找到自己程序需要的数值
//     （例如白色和黑色上的光线数值）。
// IT: Pannello sensori. Mostra sullo schermo il valore di ogni sensore. Serve a controllare i cavi e a trovare
//     i numeri per i propri programmi (per esempio il valore della luce sul bianco e sul nero).
//
// Ports / 端口 / Porte: 1 = light 光线 luce, 2 = ultrasonic 超声波 ultrasuoni, 3 = touch 触碰 contatto, 4 = sound 声音 suono

forever(function () {
    brick.showLargeValue("light", sensors.nxtLight1.light(NXTLightIntensityMode.Reflected), 1)
    brick.showLargeValue("cm", sensors.nxtUltrasonic2.distance(), 2)
    if (sensors.nxtTouch3.isPressed()) {
        brick.showLargeString("touch YES", 3)
    } else {
        brick.showLargeString("touch no", 3)
    }
    brick.showLargeValue("sound", sensors.nxtSound4.soundLevel(NXTSoundSensorMode.Db), 4)
    pause(100)
})
