from textual.app import App, ComposeResult
from textual.containers import Container, Vertical
from textual.widgets import Footer, Header, Static

from climate_sensore import ClimateSensorDevice
from get_port import get_port
from modbas_devices import ModbasDevice


class DualGraph(Container):
    """Контейнер для отображения данных температуры и влажности."""

    def compose(self) -> ComposeResult:
        """Создание дочерних виджетов для контейнера."""
        self.temp_display = Static("Температура: -- °C")
        self.humidity_display = Static("Влажность: -- %")

        with Vertical():
            yield self.temp_display
            yield self.humidity_display

    def update_graphs(self, data):
        """Обновление данных на текстовых виджетах."""
        _, temp, humidity = data
        self.temp_display.update(f"Температура: {temp[-1]:.1f} °C")
        self.humidity_display.update(f"Влажность: {humidity[-1]:.1f} %")


class GraphApp(App):
    """Приложение для отображения данных температуры и влажности."""

    BINDINGS = [("d", "toggle_dark", "Переключить темную тему")]

    def compose(self) -> ComposeResult:
        """Создание дочерних виджетов для приложения."""
        yield Header()
        yield Footer()
        self.graph_container = DualGraph()
        yield self.graph_container

    def on_mount(self) -> None:
        """Инициализация обновления данных."""
        port = get_port()
        if not port:
            self.exit("No COM ports found.")

        device = ModbasDevice(port)
        self.sensor = ClimateSensorDevice(device)
        self.time_data: list[float] = []
        self.temp_data: list[float] = []
        self.humidity_data: list[float] = []
        self.set_interval(1, self.update_graphs)

    def update_graphs(self) -> None:
        """Получение данных и обновление виджетов."""
        try:
            temperature = self.sensor.get_temperature()
            humidity = self.sensor.get_humidity()

            self.time_data.append(len(self.time_data))
            self.temp_data.append(temperature)
            self.humidity_data.append(humidity)

            self.graph_container.update_graphs(
                (self.time_data, self.temp_data, self.humidity_data)
            )
        except Exception as e:
            self.exit(f"Ошибка при обновлении данных: {e}")

    def action_toggle_dark(self) -> None:
        """Действие для переключения темной темы."""
        self.theme: str = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )
