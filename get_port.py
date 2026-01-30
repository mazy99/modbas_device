import serial.tools.list_ports

def get_port() -> str:

    ports = serial.tools.list_ports.comports()

    for port in ports:
        return port.device
    