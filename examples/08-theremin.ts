// EN: Theremin. A musical instrument played without touching it: move your hand above the ultrasonic sensor
//     and the brick plays the note for that height, from low (close) to high (far). The touch sensor
//     switches the sound on and off. No building needed.
// 中文：特雷门琴。一种不用碰就能演奏的乐器：手在超声波传感器上方移动，程序块就会按照手的高度
//     弹出音符，越近越低，越远越高。触碰传感器用来打开或关闭声音。不需要搭建。
// IT: Theremin. Uno strumento che si suona senza toccarlo: muovi la mano sopra il sensore a ultrasuoni
//     e il brick suona la nota corrispondente all'altezza, dal grave (vicino) all'acuto (lontano).
//     Il sensore di contatto accende e spegne il suono. Non serve costruire nulla.
//
// Ports / 端口 / Porte: 2 = ultrasonic 超声波 ultrasuoni, 3 = touch 触碰 contatto

let notes = [262, 294, 330, 349, 392, 440, 494, 523, 587, 659, 698, 784, 880, 988, 1047]
let names = ["do", "re", "mi", "fa", "sol", "la", "si", "DO", "RE", "MI", "FA", "SOL", "LA", "SI", "DO+"]
let playing = true

sensors.nxtTouch3.onEvent(ButtonEvent.Pressed, function () {
    playing = !(playing)
})

brick.showLargeString("THEREMIN", 1)
brick.showLargeString("close = low", 2)
brick.showLargeString("far = high", 3)
brick.showLargeString("touch = on/off", 6)
forever(function () {
    let d = sensors.nxtUltrasonic2.distance()
    if (playing && d >= 5 && d < 65) {
        let i = Math.idiv(d - 5, 4)
        brick.showLargeValue("cm", d, 4)
        brick.showLargeString("note " + names[i], 5)
        brick.setStatusLight(StatusLight.Green)
        music.playTone(notes[i], 120)
    } else {
        brick.showLargeString(playing ? "hand closer" : "silent", 4)
        brick.showLargeString("", 5)
        brick.setStatusLight(StatusLight.Orange)
        pause(120)
    }
})
