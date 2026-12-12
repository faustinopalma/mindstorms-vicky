// EN: Sorting machine. Build a holder where a LEGO brick sits about 1 cm in front of the light sensor, and an
//     arm on motor A that can push the brick to the left or to the right. Put a brick in the holder and press
//     the touch sensor: the machine measures it, says "white" or "black" and pushes it into the right pile.
//     The screen counts the bricks of each kind. Use the sensor dashboard (02) to set "MIDDLE": halfway
//     between the light value of a white brick and of a black brick.
// 中文：分拣机。搭一个支架，让乐高积木停在光线传感器前面大约 1 厘米的地方，再在电机 A 上装一个手臂，
//     可以把积木推到左边或右边。把积木放进支架，按触碰传感器：分拣机测量积木，说出 “white”（白色）
//     或 “black”（黑色），再把它推到对应的一堆。屏幕会统计每种积木的数量。
//     用传感器面板（02）设置 "MIDDLE"：白色积木和黑色积木光线数值的中间值。
// IT: Macchina smistatrice. Costruisci un supporto dove un mattoncino LEGO si ferma a circa 1 cm dal sensore di
//     luce e un braccio sul motore A che spinge il mattoncino a sinistra o a destra. Metti un mattoncino nel
//     supporto e premi il sensore di contatto: la macchina lo misura, dice "white" o "black" e lo spinge nel
//     mucchio giusto. Lo schermo conta i mattoncini di ogni tipo. Con il pannello sensori (02) imposta
//     "MIDDLE": il valore a metà tra la luce di un mattoncino bianco e di uno nero.
//
// Ports / 端口 / Porte: A = sorting arm 分拣手臂 braccio smistatore, 1 = light 光线 luce, 3 = touch 触碰 contatto

let MIDDLE = 45
let whites = 0
let blacks = 0

motors.largeA.setBrake(true)

function showCount() {
    brick.showLargeString("SORTER", 1)
    brick.showLargeValue("white", whites, 2)
    brick.showLargeValue("black", blacks, 3)
    brick.showLargeString("put a brick,", 5)
    brick.showLargeString("press touch", 6)
}

showCount()
forever(function () {
    sensors.nxtTouch3.pauseUntil(ButtonEvent.Pressed)
    let value = sensors.nxtLight1.light(NXTLightIntensityMode.Reflected)
    brick.showLargeValue("light", value, 4)
    if (value > MIDDLE) {
        whites += 1
        music.playSoundEffectUntilDone(sounds.colorsWhite)
        motors.largeA.run(40, 90, MoveUnit.Degrees)
        motors.largeA.run(-40, 90, MoveUnit.Degrees)
    } else {
        blacks += 1
        music.playSoundEffectUntilDone(sounds.colorsBlack)
        motors.largeA.run(-40, 90, MoveUnit.Degrees)
        motors.largeA.run(40, 90, MoveUnit.Degrees)
    }
    showCount()
    sensors.nxtTouch3.pauseUntil(ButtonEvent.Released)
})
