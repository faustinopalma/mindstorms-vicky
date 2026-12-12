/**
 * LEGO MINDSTORMS NXT Ultrasonic Sensor (9846) for the EV3 brick.
 *
 * The NXT sensor talks I2C, while the EV3 ultrasonic sensor talks UART, so the
 * built-in EV3 ultrasonic blocks cannot read it. This driver configures the
 * lms2012 I2C kernel driver (/dev/lms_iic) the same way the LEGO firmware does
 * (see typedata.rcf, type 5 "NXT-US-CM") and reads the distance it polls.
 */

enum NXTUltrasonicSensorEvent {
    //% block="object detected"
    ObjectDetected = 10,
    //% block="object near"
    ObjectNear = sensors.ThresholdState.Low
}

namespace sensors.internal.nxtus {
    const CONN_NXT_IIC = 120;
    const DEVICE_TYPE_IIC_UNKNOWN = 100;
    const NXT_US_TYPE = 5;
    const NUM_PORTS = 4;

    const ANALOG_SIZE = 5172;
    const ANALOG_IN_CONN = 5160;

    const IIC_SIZE = 42744;
    const IIC_RAW = 4192;
    const IIC_ACTUAL = 42592;
    const IIC_STATUS = 42608;
    const IIC_DATA_READY = 0x08;
    const DATA_LENGTH = 32;
    const LOG_ENTRIES = 300;

    const IIC_SET_CONN = 0xc00c6902;
    const IIC_READ_TYPE_INFO = 0xc03c6903;
    const IIC_SET = 0xc02c6906;

    const STR_PORT = 0;
    const STR_TIME = 2;
    const STR_TYPE = 4;
    const STR_MODE = 5;
    const STR_MANUFACTURER = 6;
    const STR_SETUP_LNG = 24;
    const STR_SETUP_STRING = 28;
    const STR_POLL_LNG = 32;
    const STR_POLL_STRING = 36;
    const STR_READ_LNG = 40;
    const STR_SIZE = 44;

    // Same strings as the LEGO firmware: write 0x02 (continuous) to register 0x41,
    // then poll register 0x42 (first echo, in cm) at I2C address 0x01 (0x02 >> 1).
    const SETUP_STRING = 0x01410200;
    const POLL_STRING = 0x01420000;
    const POLL_INTERVAL_MS = 100;

    const DCM_KEEP = 0x2D; // '-'
    const DCM_NXT_IIC = 0x31; // '1': 9 V on pin 1, as required by the NXT ultrasonic sensor

    const STATE_IDLE = 0;
    const STATE_BUSY = 1;
    const STATE_READY = 2;

    let simulated: number = -1;
    let analogMM: MMap;
    let iicMM: MMap;
    let dcmMM: MMap;
    let states: number[];

    export function isSimulator(): boolean {
        if (simulated < 0) simulated = control.deviceFirmwareVersion() == "vSIM" ? 1 : 0;
        return simulated == 1;
    }

    function init() {
        if (states) return;
        states = [STATE_IDLE, STATE_IDLE, STATE_IDLE, STATE_IDLE];
        analogMM = control.mmap("/dev/lms_analog", ANALOG_SIZE, 0);
        iicMM = control.mmap("/dev/lms_iic", IIC_SIZE, 0);
        dcmMM = control.mmap("/dev/lms_dcm", 0, 0);
    }

    function connection(port: number): number {
        return analogMM.getNumber(NumberFormat.UInt8LE, ANALOG_IN_CONN + port);
    }

    function powerOn(port: number) {
        const buf = control.createBuffer(NUM_PORTS);
        buf.fill(DCM_KEEP);
        buf[port] = DCM_NXT_IIC;
        dcmMM.write(buf);
    }

    function setConnection(port: number) {
        // Other ports keep their current connection so that their drivers are not reset.
        const devcon = control.createBuffer(3 * NUM_PORTS);
        for (let p = 0; p < NUM_PORTS; p++) {
            devcon[p] = connection(p);
            devcon[NUM_PORTS + p] = DEVICE_TYPE_IIC_UNKNOWN;
            devcon[2 * NUM_PORTS + p] = 0;
        }
        devcon[NUM_PORTS + port] = NXT_US_TYPE;
        iicMM.ioctl(IIC_SET_CONN, devcon);
    }

    function readTypeInfo(port: number): Buffer {
        const info = control.createBuffer(STR_SIZE);
        info[STR_PORT] = port;
        iicMM.ioctl(IIC_READ_TYPE_INFO, info);
        return info;
    }

    function startPolling(port: number, info: Buffer) {
        const str = control.createBuffer(STR_SIZE);
        str.write(STR_MANUFACTURER, info.slice(STR_MANUFACTURER, 18));
        str[STR_PORT] = port;
        str.setNumber(NumberFormat.Int16LE, STR_TIME, POLL_INTERVAL_MS);
        str[STR_TYPE] = NXT_US_TYPE;
        str[STR_MODE] = 0;
        str[STR_SETUP_LNG] = 3;
        str.setNumber(NumberFormat.UInt32LE, STR_SETUP_STRING, SETUP_STRING);
        str[STR_POLL_LNG] = 2;
        str.setNumber(NumberFormat.UInt32LE, STR_POLL_STRING, POLL_STRING);
        str[STR_READ_LNG] = 1;
        iicMM.ioctl(IIC_SET, str);
    }

    function dataReady(port: number): boolean {
        return (iicMM.getNumber(NumberFormat.UInt8LE, IIC_STATUS + port) & IIC_DATA_READY) != 0;
    }

    function setup(port: number) {
        control.dmesg(`NXT US: setup port ${port + 1}`);
        powerOn(port);
        setConnection(port);

        // The driver identifies the sensor (manufacturer "LEGO", type "Sonar") before it accepts IIC_SET.
        let info = readTypeInfo(port);
        const start = control.millis();
        while (info[STR_MANUFACTURER] == 0 && control.millis() - start < 3000) {
            pause(50);
            if (connection(port) != CONN_NXT_IIC) return;
            info = readTypeInfo(port);
        }
        control.dmesg(`NXT US: id ${info.slice(STR_MANUFACTURER, 18).toHex()}`);

        startPolling(port, info);
        const t0 = control.millis();
        while (!dataReady(port) && control.millis() - t0 < 1000) pause(20);
        control.dmesg(`NXT US: port ${port + 1} ${dataReady(port) ? "ready" : "no data yet"}`);
    }

    /**
     * Returns true when the sensor on the 0-based port is configured and polled by the driver.
     */
    export function ensureReady(port: number): boolean {
        init();
        while (states[port] == STATE_BUSY) pause(20);
        if (connection(port) != CONN_NXT_IIC) {
            states[port] = STATE_IDLE;
            return false;
        }
        if (states[port] == STATE_READY) return true;

        states[port] = STATE_BUSY;
        setup(port);
        states[port] = connection(port) == CONN_NXT_IIC ? STATE_READY : STATE_IDLE;
        return states[port] == STATE_READY;
    }

    /**
     * Last distance in cm read by the driver on the 0-based port; 255 means no echo.
     */
    export function readDistance(port: number): number {
        if (!ensureReady(port)) return 255;
        const index = iicMM.getNumber(NumberFormat.UInt16LE, IIC_ACTUAL + 2 * port);
        return iicMM.getNumber(NumberFormat.UInt8LE,
            IIC_RAW + DATA_LENGTH * LOG_ENTRIES * port + DATA_LENGTH * index);
    }
}

namespace sensors {

    //% fixedInstances
    export class NXTUltrasonicSensor extends control.Component {
        private portIndex: number; // 0-based
        private proximityThreshold: ThresholdDetector;
        private movementThreshold: number;
        private poller: internal.Poller;
        private simSensor: UltraSonicSensor;

        constructor(port: number) {
            super();
            this.portIndex = port - 1;
            this.proximityThreshold = new ThresholdDetector(this.id(), 0, 255, 20, 100);
            this.movementThreshold = 1;
        }

        /**
         * Port number (1-4) the sensor is connected to.
         */
        port(): number {
            return this.portIndex + 1;
        }

        private startPolling() {
            if (this.poller) return;
            this.poller = new internal.Poller(50,
                () => this.distance(),
                (prev, curr) => this.update(prev, curr));
        }

        private update(prev: number, curr: number) {
            this.proximityThreshold.setLevel(curr);
            if (Math.abs(prev - curr) > this.movementThreshold)
                control.raiseEvent(this.id(), NXTUltrasonicSensorEvent.ObjectDetected);
        }

        /**
         * Registers code to run when an object is close or detected
         * @param event the condition to watch
         * @param handler the code to run when detected
         */
        //% blockId=nxtUltrasonicOn
        //% block="on **nxt ultrasonic** %this|%event"
        //% parts="ultrasonicsensor"
        //% blockNamespace=sensors
        //% this.fieldEditor="images"
        //% this.fieldOptions.columns="4"
        //% this.fieldOptions.width="300"
        //% weight=100 blockGap=8
        //% subcategory="NXT"
        //% group="Ultrasonic Sensor"
        onEvent(event: NXTUltrasonicSensorEvent, handler: () => void) {
            control.onEvent(this.id(), event, handler);
            this.startPolling();
        }

        /**
         * Waits for the event to occur
         * @param event the condition to wait for
         */
        //% blockId=nxtUltrasonicWait
        //% block="pause until **nxt ultrasonic** %this| %event"
        //% parts="ultrasonicsensor"
        //% blockNamespace=sensors
        //% this.fieldEditor="images"
        //% this.fieldOptions.columns="4"
        //% this.fieldOptions.width="300"
        //% weight=99 blockGap=8
        //% subcategory="NXT"
        //% group="Ultrasonic Sensor"
        pauseUntil(event: NXTUltrasonicSensorEvent) {
            this.startPolling();
            if (event == NXTUltrasonicSensorEvent.ObjectNear
                && this.distance() <= this.proximityThreshold.threshold(ThresholdState.Low))
                return;
            control.waitForEvent(this.id(), event);
        }

        /**
         * Gets the distance from the sonar in centimeters (255 when nothing is in range)
         */
        //% blockId=nxtUltrasonicGetDistance
        //% block="**nxt ultrasonic** %this|distance"
        //% parts="ultrasonicsensor"
        //% blockNamespace=sensors
        //% this.fieldEditor="images"
        //% this.fieldOptions.columns="4"
        //% this.fieldOptions.width="300"
        //% weight=98
        //% subcategory="NXT"
        //% group="Ultrasonic Sensor"
        distance(): number {
            if (internal.nxtus.isSimulator()) {
                // The simulator has no I2C bus: it shows the EV3 ultrasonic sensor with its distance slider.
                if (!this.simSensor) this.simSensor = new UltraSonicSensor(this.port());
                return this.simSensor.distance();
            }
            return internal.nxtus.readDistance(this.portIndex);
        }

        /**
         * Sets a threshold value
         * @param condition the near or detected condition
         * @param value the value threshold in centimeters
         */
        //% blockId=nxtUltrasonicSetThreshold
        //% block="set **nxt ultrasonic** %this|%condition|to %value"
        //% blockNamespace=sensors
        //% this.fieldEditor="images"
        //% this.fieldOptions.columns="4"
        //% this.fieldOptions.width="300"
        //% value.min=0 value.max=255 value.defl=20
        //% weight=89 blockGap=8
        //% subcategory="NXT"
        //% group="Ultrasonic Sensor"
        setThreshold(condition: NXTUltrasonicSensorEvent, value: number) {
            switch (condition) {
                case NXTUltrasonicSensorEvent.ObjectNear: this.proximityThreshold.setLowThreshold(value); break;
                case NXTUltrasonicSensorEvent.ObjectDetected: this.movementThreshold = value; break;
            }
        }

        /**
         * Gets the threshold value
         * @param condition the near or detected condition
         */
        //% blockId=nxtUltrasonicGetThreshold
        //% block="**nxt ultrasonic** %this|%condition"
        //% blockNamespace=sensors
        //% this.fieldEditor="images"
        //% this.fieldOptions.columns="4"
        //% this.fieldOptions.width="300"
        //% weight=88
        //% subcategory="NXT"
        //% group="Ultrasonic Sensor"
        threshold(condition: NXTUltrasonicSensorEvent): number {
            switch (condition) {
                case NXTUltrasonicSensorEvent.ObjectNear: return this.proximityThreshold.threshold(ThresholdState.Low);
                case NXTUltrasonicSensorEvent.ObjectDetected: return this.movementThreshold;
            }
            return 0;
        }
    }

    //% whenUsed block="1" weight="95" fixedInstance jres=icons.port1
    export const nxtUltrasonic1: NXTUltrasonicSensor = new NXTUltrasonicSensor(1);

    //% whenUsed block="2" weight="90" fixedInstance jres=icons.port2
    export const nxtUltrasonic2: NXTUltrasonicSensor = new NXTUltrasonicSensor(2);

    //% whenUsed block="3" weight="90" fixedInstance jres=icons.port3
    export const nxtUltrasonic3: NXTUltrasonicSensor = new NXTUltrasonicSensor(3);

    //% whenUsed block="4" weight="90" fixedInstance jres=icons.port4
    export const nxtUltrasonic4: NXTUltrasonicSensor = new NXTUltrasonicSensor(4);
}
