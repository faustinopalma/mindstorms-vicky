// EN: Motor check. Press the centre button: motors A, B, C and D turn one rotation each, one after the other.
// 中文：电机检查。按下中间按钮，电机 A、B、C、D 依次各转一圈。
// IT: Prova motori. Premi il pulsante centrale: i motori A, B, C e D fanno un giro ciascuno, uno dopo l'altro.

brick.showLargeString("Press the", 1)
brick.showLargeString("centre button", 2)
brick.buttonEnter.pauseUntil(ButtonEvent.Pressed)
brick.showLargeString("Motor A", 4)
motors.largeA.run(40, 1, MoveUnit.Rotations)
brick.showLargeString("Motor B", 4)
motors.largeB.run(40, 1, MoveUnit.Rotations)
brick.showLargeString("Motor C", 4)
motors.largeC.run(40, 1, MoveUnit.Rotations)
brick.showLargeString("Motor D", 4)
motors.largeD.run(40, 1, MoveUnit.Rotations)
brick.showLargeString("Done", 4)
