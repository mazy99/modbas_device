import minimalmodbus
import serial


class ModbasDevice:
    def __init__(self, port: str, slave_id: int = 1, baudrate: int = 9600) -> None:
        self.instrument = minimalmodbus.Instrument(port, slave_id)
        self.instrument.serial.baudrate = baudrate
        self.instrument.serial.bytesize = 8
        self.instrument.serial.parity = serial.PARITY_NONE
        self.instrument.serial.stopbits = 1

        self.instrument.serial.timeout = 1
        self.instrument.mode = minimalmodbus.MODE_RTU

    def read_register(
        self, register_address: int, number_of_decimals: int, functioncode: int
    ) -> float:
        return self.instrument.read_register(
            register_address, number_of_decimals, functioncode
        )
