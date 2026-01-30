import serial.tools.list_ports


def get_port() -> serial.tools.list_ports.comports:

    ports = serial.tools.list_ports.comports()

    for port in ports:
        return port.device
