import minimalmodbus
from interface import GraphApp

from climate_sensore import ClimateSensorDevice
from get_port import get_port
from modbas_devices import ModbasDevice


def main():

    port = get_port()
    if not port:
        print("No COM ports found.")
        return

    device = ModbasDevice(port)
    sensor = ClimateSensorDevice(device)

    try:
        temperature = sensor.get_temperature()
        humidity = sensor.get_humidity()
        print(f"Temperature: {temperature:.1f} °C")
        print(f"Humidity: {humidity:.1f} %RH")
    except minimalmodbus.NoResponseError:
        print("Ошибка: датчик не ответил (No response).")
    except minimalmodbus.InvalidResponseError:
        print("Ошибка: неверный ответ от датчика (Invalid response).")
    except Exception as e:
        print("Другая ошибка:", e)


if __name__ == "__main__":
    main()
    GraphApp().run()
