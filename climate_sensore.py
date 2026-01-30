from modbas_devices import ModbasDevice


class ClimateSensorDevice:

    def __init__(self, devices: ModbasDevice) -> None:
        self.devices = devices

    def get_temperature(self) -> float:
        raw_temp = self.devices.read_register(1, 0, functioncode=4)
        return raw_temp * 0.1

    def get_humidity(self) -> float:
        raw_humi = self.devices.read_register(2, 0, functioncode=4)
        return raw_humi * 0.1
