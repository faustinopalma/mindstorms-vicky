// EN: Line follower. Follows the edge of a black line on a white surface.
//     First run the sensor dashboard (02) and write down the light value on white and on black;
//     put the number halfway between them in "target".
// 中文：巡线机器人。沿着白色地面上黑线的边缘走。
//     先运行传感器面板（02），记下白色和黑色上的光线数值，把两者中间的数字填到 "target"。
// IT: Segui linea. Segue il bordo di una linea nera su una superficie bianca.
//     Prima avvia il pannello sensori (02) e annota il valore della luce sul bianco e sul nero;
//     metti in "target" il numero a metà tra i due.
//
// Ports / 端口 / Porte: B = left motor 左电机 motore sinistro, C = right motor 右电机 motore destro, 1 = light 光线 luce

let target = 45
let error = 0
brick.showLargeString("Press the", 1)
brick.showLargeString("centre button", 2)
brick.buttonEnter.pauseUntil(ButtonEvent.Pressed)
forever(function () {
    error = sensors.nxtLight1.light(NXTLightIntensityMode.Reflected) - target
    motors.largeBC.tank(30 + error, 30 - error)
    pause(10)
})
