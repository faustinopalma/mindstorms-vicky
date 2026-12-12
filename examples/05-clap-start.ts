// EN: Clap to start and stop. One loud clap starts the robot, the next clap stops it.
//     If the robot reacts to normal talking, raise the number 60; if it does not hear the clap, lower it.
// 中文：拍手启动和停止。大声拍一次手，机器人开始走；再拍一次，机器人停下。
//     如果机器人对普通说话也有反应，就把数字 60 调高；如果听不到拍手，就调低。
// IT: Battimano per partire e fermarsi. Un battito forte fa partire il robot, il successivo lo ferma.
//     Se il robot reagisce anche a chi parla, alza il numero 60; se non sente il battito, abbassalo.
//
// Ports / 端口 / Porte: B = left motor 左电机 motore sinistro, C = right motor 右电机 motore destro, 4 = sound 声音 suono

let running = false
brick.showLargeString("Clap!", 1)
forever(function () {
    if (sensors.nxtSound4.soundLevel(NXTSoundSensorMode.Db) > 60) {
        running = !(running)
        if (running) {
            motors.largeBC.tank(50, 50)
        } else {
            motors.largeBC.stop()
        }
        pause(500)
    }
    pause(10)
})
