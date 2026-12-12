// EN: Motor check. Press the centre button: motors A, B, C and D turn one rotation each, one after the other.
// 中文：马达检查。按下中间按钮，马达 A、B、C、D 依次各转一圈。
// IT: Prova motori. Premi il pulsante centrale: i motori A, B, C e D fanno un giro ciascuno, uno dopo l'altro.

brick.showString("Press centre button", 1)
brick.buttonEnter.pauseUntil(ButtonEvent.Pressed)
brick.showString("Motor A", 3)
motors.largeA.run(40, 1, MoveUnit.Rotations)
brick.showString("Motor B", 3)
motors.largeB.run(40, 1, MoveUnit.Rotations)
brick.showString("Motor C", 3)
motors.largeC.run(40, 1, MoveUnit.Rotations)
brick.showString("Motor D", 3)
motors.largeD.run(40, 1, MoveUnit.Rotations)
brick.showString("Done", 3)
