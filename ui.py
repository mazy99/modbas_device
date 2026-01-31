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
        self.time_display = Static("Время измерения: -- с")
        self.mean_temp_display = Static("Средняя температура: -- °C")
        self.mean_humidity_display = Static("Средняя влажность: -- %")
        self.max_temp_display = Static("Максимальная температура: -- °C")
        self.max_humidity_display = Static("Максимальная влажность: -- %")

        with Vertical():
            yield self.temp_display
            yield self.humidity_display
            yield self.time_display
            yield self.mean_temp_display
            yield self.mean_humidity_display
            yield self.max_temp_display
            yield self.max_humidity_display

    def update_graphs(self, data):
        """Обновление данных на текстовых виджетах."""
        time, temp, humidity = data
        mean_temp = sum(temp) / len(temp)
        mean_humidity = sum(humidity) / len(humidity)
        max_temp = max(temp)
        max_humidity = max(humidity)

        self.temp_display.update(f"Температура: {temp[-1]:.1f} °C")
        self.temp_display.add_class("temp")

        self.humidity_display.update(f"Влажность: {humidity[-1]:.1f} %")
        self.humidity_display.add_class("humidity")

        self.time_display.update(f"Время измерения: {time[-1]:.1f} с")
        self.time_display.add_class("mean")

        self.mean_temp_display.update(f"Средняя температура: {mean_temp:.1f} °C")
        self.mean_temp_display.add_class("mean")

        self.mean_humidity_display.update(f"Средняя влажность: {mean_humidity:.1f} %")
        self.mean_humidity_display.add_class("mean")

        self.max_temp_display.update(f"Максимальная температура: {max_temp:.1f} °C")
        self.max_temp_display.add_class("max")

        self.max_humidity_display.update(
            f"Максимальная влажность: {max_humidity:.1f} %"
        )
        self.max_humidity_display.add_class("max")


class GraphApp(App):
    """Приложение для отображения данных температуры и влажности."""

    CSS_PATH = "styles/styles.tcss"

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
            self.graph_container.temp_display.update("Ошибка: COM-порты не найдены.")
            return

        try:
            device = ModbasDevice(port)
            self.sensor = ClimateSensorDevice(device)
            self.time_data: list[float] = []
            self.temp_data: list[float] = []
            self.humidity_data: list[float] = []
            self.set_interval(0.5, self.update_graphs)
        except Exception as e:
            self.graph_container.temp_display.update(f"Ошибка инициализации: {e}")

    def update_graphs(self) -> None:
        """Получение данных и обновление виджетов."""
        try:
            temperature = self.sensor.get_temperature()
            humidity = self.sensor.get_humidity()
            time = len(self.time_data) * 0.5

            self.time_data.append(time)
            self.temp_data.append(temperature)
            self.humidity_data.append(humidity)

            self.graph_container.update_graphs(
                (self.time_data, self.temp_data, self.humidity_data)
            )
        except Exception as e:
            self.graph_container.temp_display.update(f"Ошибка обновления данных: {e}")

    def action_toggle_dark(self) -> None:
        """Действие для переключения темной темы."""
        self.theme: str = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )
