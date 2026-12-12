/**
 * Large text on the EV3 screen: 6 lines of 14 characters, twice the size of "show string".
 */
namespace brick {
    const LARGE_LINES = 6;
    const LARGE_LINE_HEIGHT = 21;
    const LARGE_CHAR_HEIGHT = 16;
    const LARGE_X = 2;
    const LARGE_Y = 2;

    let largeFont: image.Font;

    /**
     * Shows text in large letters on the screen: 6 lines, 14 characters per line.
     * @param text the text to show, eg: "Hello"
     * @param line the line number (1-6), eg: 1
     */
    //% blockId=nxtShowLargeString block="show large string %text|at line %line"
    //% weight=96 group="Screen" inlineInputMode="inline" blockGap=8
    //% line.min=1 line.max=6
    export function showLargeString(text: string, line: number) {
        // Same screen mode switch as "show string": the first call clears the screen,
        // and from then on the port view no longer draws over the text.
        showString("", 0);

        line = (line - 1) >> 0;
        if (line < 0 || line >= LARGE_LINES) return;
        if (!largeFont) largeFont = image.doubledFont(image.font8);

        const y = LARGE_Y + LARGE_LINE_HEIGHT * line;
        screen.fillRect(0, y, screen.width, LARGE_CHAR_HEIGHT + 2, 0);
        screen.print(text, LARGE_X, y, 1, largeFont);
    }

    /**
     * Shows a number in large digits on the screen.
     * @param value the number to show
     * @param line the line number (1-6), eg: 1
     */
    //% blockId=nxtShowLargeNumber block="show large number %value|at line %line"
    //% weight=95 group="Screen" inlineInputMode="inline" blockGap=8
    //% line.min=1 line.max=6
    export function showLargeNumber(value: number, line: number) {
        showLargeString("" + value, line);
    }

    /**
     * Shows a name and a number in large letters on the screen, for example "light 45".
     * @param name the name of the value, eg: "light"
     * @param value the number to show
     * @param line the line number (1-6), eg: 1
     */
    //% blockId=nxtShowLargeValue block="show large value %name|= %value|at line %line"
    //% weight=94 group="Screen" inlineInputMode="inline" blockGap=8
    //% line.min=1 line.max=6
    export function showLargeValue(name: string, value: number, line: number) {
        showLargeString(name + " " + value, line);
    }
}
