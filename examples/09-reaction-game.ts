// EN: Reaction game. Press the touch sensor to start, wait while the light is red, and press again as soon as
//     it turns green. The screen shows your time in milliseconds and the best time. Pressing too early
//     loses the round. No building needed: play with friends and see who is fastest.
// 中文：反应速度游戏。按一下触碰传感器开始，灯是红色时等待，灯一变绿就马上再按。
//     屏幕会显示你的反应时间（毫秒）和最好成绩。按早了这一轮就输了。
//     不需要搭建：可以和朋友比一比谁最快。
// IT: Gioco dei riflessi. Premi il sensore di contatto per iniziare, aspetta finché la luce è rossa e premi di
//     nuovo appena diventa verde. Lo schermo mostra il tempo in millisecondi e il record. Chi preme troppo
//     presto perde il turno. Non serve costruire nulla: sfida gli amici.
//
// Ports / 端口 / Porte: 3 = touch 触碰 contatto

let best = 0

brick.showLargeString("REACTION GAME", 1)
forever(function () {
    brick.setStatusLight(StatusLight.Off)
    brick.showLargeString("touch = start", 2)
    sensors.nxtTouch3.pauseUntil(ButtonEvent.Pressed)
    sensors.nxtTouch3.pauseUntil(ButtonEvent.Released)

    brick.showLargeString("wait GREEN...", 2)
    brick.showLargeString("", 3)
    brick.showLargeString("", 4)
    brick.setStatusLight(StatusLight.Red)
    let goTime = control.millis() + Math.randomRange(1500, 5000)
    let early = false
    while (control.millis() < goTime) {
        if (sensors.nxtTouch3.isPressed()) {
            early = true
            break
        }
        pause(5)
    }

    if (early) {
        brick.setStatusLight(StatusLight.Orange)
        brick.showLargeString("too early!", 3)
        music.playSoundEffectUntilDone(sounds.expressionsBoo)
    } else {
        brick.setStatusLight(StatusLight.Green)
        brick.showLargeString("GO!", 2)
        let start = control.millis()
        while (!(sensors.nxtTouch3.isPressed())) {
            pause(1)
        }
        let time = control.millis() - start
        brick.showLargeString("time " + time + " ms", 3)
        if (best == 0 || time < best) {
            best = time
            brick.showLargeString("NEW RECORD!", 4)
            music.playSoundEffectUntilDone(sounds.expressionsCheering)
        } else {
            music.playTone(660, 200)
        }
        brick.showLargeString("best " + best + " ms", 5)
    }
    sensors.nxtTouch3.pauseUntil(ButtonEvent.Released)
    pause(1000)
})
