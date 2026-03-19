from rich.align import Align
from rich.columns import Columns
from rich.layout import Layout
from rich.padding import Padding
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from core.fan import FanMode
from core import hw_interface

ASCII_BANNER = Text(
"""████████╗██╗  ██╗██╗███╗   ██╗██╗  ██╗████████╗███████╗███╗   ███╗██████╗
╚══██╔══╝██║  ██║██║████╗  ██║██║ ██╔╝╚══██╔══╝██╔════╝████╗ ████║██╔══██╗
   ██║   ███████║██║██╔██╗ ██║█████╔╝    ██║   █████╗  ██╔████╔██║██████╔╝
   ██║   ██╔══██║██║██║╚██╗██║██╔═██╗    ██║   ██╔══╝  ██║╚██╔╝██║██╔═══╝
   ██║   ██║  ██║██║██║ ╚████║██║  ██╗   ██║   ███████╗██║ ╚═╝ ██║██║
   ╚═╝   ╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝     ╚═╝╚═╝""",
style="bold cyan"
)

def build_layout(fan_mode: FanMode, temp, threshold):
    speed, level = hw_interface.get_fan_info()

    color = "green"
    if temp >= 60:
        color = "yellow"
    if temp >= 75:
        color = "red"

    status = Table.grid(padding=1)
    status.add_row("CPU Temp:", f"[{color}]{temp:.1f} °C[/]")

    hwmon_fans = hw_interface.get_hwmon_fans()

    if len(hwmon_fans) > 1:
        for i, rpm in enumerate(hwmon_fans, 1):
            status.add_row(f"Fan {i}:", f"{rpm} RPM")
    else:
        status.add_row("Fan Speed:", f"{speed} RPM")

    status.add_row("Fan Mode:", fan_mode.name)
    status.add_row("Fan Level:", level)
    status.add_row("Fallback:", f"{threshold} °C")

    status_panel = Panel(status, title="Status", expand=False)

    controls = Table.grid(padding=1)
    controls.add_row("0", "Fan OFF")
    controls.add_row("1–7", "Manual Levels")
    controls.add_row("a", "Auto Mode")
    controls.add_row("s", "Silent (dynamic curve)")
    controls.add_row("b", "Balanced (3)")
    controls.add_row("p", "Performance (6)")
    controls.add_row("q", "Quit + Restore Auto")

    controls_panel = Panel(controls, title="Controls", expand=False)

    body = Align.center(
        Columns([status_panel, controls_panel], equal=True, expand=False)
    )

    header = Align.center(Panel(ASCII_BANNER, expand=False))

    layout = Layout()
    layout.split_column(
        Layout(header, size=17),
        Layout(Padding(body, (1, 0, 0, 0)))
    )

    return layout
