// EN: Robot pet. A two-wheeled robot that behaves like a puppy: it follows your hand and tries to stay
//     20 cm away from it, looks sad when nobody is near, purrs and wiggles when you pat the touch sensor
//     on its head, and spins around when you clap. Its eyes on the screen show how it feels.
// 中文：机器宠物。一个两轮机器人，像小狗一样：它跟着你的手走，并且尽量和手保持 20 厘米的距离；
//     附近没有人时会难过；拍拍它头上的触碰传感器，它会发出呼噜声并摇一摇；拍手时它会转圈。
//     屏幕上的眼睛会显示它的心情。
// IT: Robot cucciolo. Un robot a due ruote che si comporta come un cagnolino: segue la tua mano cercando di
//     restare a 20 cm, è triste quando non c'è nessuno vicino, fa le fusa e scodinzola quando gli
//     accarezzi il sensore di contatto sulla testa e gira su se stesso quando batti le mani.
//     Gli occhi sullo schermo mostrano il suo umore.
//
// Ports / 端口 / Porte: B = left motor 左电机 motore sinistro, C = right motor 右电机 motore destro,
//                       2 = ultrasonic 超声波 ultrasuoni, 3 = touch 触碰 contatto, 4 = sound 声音 suono

let mood = ""
let lonelySince = 0

function setMood(m: string) {
    if (m != mood) {
        mood = m
        if (m == "happy") {
            brick.showImage(images.eyesAwake, 0)
            brick.setStatusLight(StatusLight.Green)
        } else if (m == "lonely") {
            brick.showImage(images.eyesTear, 0)
            brick.setStatusLight(StatusLight.Orange)
        } else if (m == "love") {
            brick.showImage(images.eyesLove, 0)
            brick.setStatusLight(StatusLight.GreenPulse)
        } else if (m == "dizzy") {
            brick.showImage(images.eyesDizzy, 0)
            brick.setStatusLight(StatusLight.OrangeFlash)
        }
    }
}

lonelySince = control.millis()
forever(function () {
    if (sensors.nxtTouch3.isPressed()) {
        motors.largeBC.stop()
        setMood("love")
        music.playSoundEffect(sounds.animalsCatPurr)
        for (let i = 0; i < 3; i++) {
            motors.largeBC.tank(30, -30, 150, MoveUnit.MilliSeconds)
            motors.largeBC.tank(-30, 30, 150, MoveUnit.MilliSeconds)
        }
        pause(500)
    } else if (sensors.nxtSound4.soundLevel(NXTSoundSensorMode.DbA) > 60) {
        setMood("dizzy")
        music.playSoundEffect(sounds.animalsDogBark1)
        motors.largeBC.tank(60, -60, 2, MoveUnit.Rotations)
    } else {
        let d = sensors.nxtUltrasonic2.distance()
        if (d < 60) {
            setMood("happy")
            lonelySince = control.millis()
            let speed = Math.constrain((d - 20) * 3, -50, 60)
            if (Math.abs(d - 20) < 3) {
                motors.largeBC.stop()
            } else {
                motors.largeBC.tank(speed, speed)
            }
        } else {
            motors.largeBC.stop()
            setMood("lonely")
            if (control.millis() - lonelySince > 5000) {
                music.playSoundEffectUntilDone(sounds.animalsDogWhine)
                lonelySince = control.millis()
            }
        }
    }
    pause(20)
})
