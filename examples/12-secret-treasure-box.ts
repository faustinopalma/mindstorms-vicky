// EN: Secret treasure box. Build a box whose lid is opened by motor A. The box opens only when someone claps
//     the secret number of times (3) within three seconds; a wrong number gets a buzz. Press the touch
//     sensor to close the lid. Before starting, close the lid by hand: the program counts from there.
// 中文：秘密宝箱。搭一个盒子，用电机 A 打开盖子。只有在三秒内拍手拍对秘密的次数（3 次）时，
//     盒子才会打开；次数不对会发出“嗡”的声音。按触碰传感器关上盖子。开始前先用手把盖子关好，
//     程序从这个位置开始计算。
// IT: Scrigno segreto. Costruisci una scatola il cui coperchio è aperto dal motore A. Si apre solo se qualcuno
//     batte le mani il numero segreto di volte (3) entro tre secondi; con il numero sbagliato si sente un
//     ronzio. Premi il sensore di contatto per chiudere. Prima di iniziare chiudi il coperchio a mano:
//     il programma parte da quella posizione.
//
// Ports / 端口 / Porte: A = lid motor 盖子电机 motore coperchio, 3 = touch 触碰 contatto, 4 = sound 声音 suono

let SECRET = 3
let LOUD = 50
let isOpen = false
let claps = 0
let firstClap = 0

motors.largeA.setBrake(true)
motors.largeA.clearCounts()

function showState() {
    brick.showLargeString("TREASURE BOX", 1)
    if (isOpen) {
        brick.showImage(images.objectsPirate, 0)
    } else {
        brick.showLargeString("locked", 2)
        brick.showLargeString("clap the code", 3)
        brick.showLargeValue("claps", claps, 5)
    }
}

showState()
forever(function () {
    if (!(isOpen)) {
        if (sensors.nxtSound4.soundLevel(NXTSoundSensorMode.DbA) > LOUD) {
            if (claps == 0) {
                firstClap = control.millis()
            }
            claps += 1
            music.playTone(523 + claps * 100, 80)
            showState()
            // Wait for the clap to fade so one clap is not counted twice
            pause(250)
        }
        if (claps > 0 && control.millis() - firstClap > 3000) {
            if (claps == SECRET) {
                brick.setStatusLight(StatusLight.Green)
                motors.largeA.run(30, 90, MoveUnit.Degrees)
                isOpen = true
                showState()
                music.playSoundEffectUntilDone(sounds.expressionsFanfare)
            } else {
                brick.setStatusLight(StatusLight.Red)
                music.playSoundEffectUntilDone(sounds.informationError)
                brick.setStatusLight(StatusLight.Off)
            }
            claps = 0
            showState()
        }
    } else if (sensors.nxtTouch3.isPressed()) {
        motors.largeA.run(-30, 90, MoveUnit.Degrees)
        isOpen = false
        brick.setStatusLight(StatusLight.Off)
        brick.clearScreen()
        showState()
        sensors.nxtTouch3.pauseUntil(ButtonEvent.Released)
    }
    pause(10)
})
