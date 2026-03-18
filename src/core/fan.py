from enum import Enum

from core import hw_interface
from core.safety_guard import CPU_TEMP_THRESHOLD


def set_speed(fan_mode: FanMode, cpu_temp: int, fan_level: int | None = None):
    if cpu_temp > CPU_TEMP_THRESHOLD:
        hw_interface.reset_fan_to_auto()
        return

    match fan_mode:
        case FanMode.AUTO:
            hw_interface.reset_fan_to_auto()
        case FanMode.SILENT:
            __apply_silent_mode(cpu_temp)
        case FanMode.BALANCED:
            hw_interface.set_fan_level(3)
        case FanMode.PERFORMANCE:
            hw_interface.set_fan_level(6)
        case FanMode.OFF:
            hw_interface.stop_fan()
        case FanMode.MANUAL:
            hw_interface.set_fan_level(fan_level)

def reset_fan_default():
    hw_interface.reset_fan_to_auto()

# Todo: read fan curve from config file
def __apply_silent_mode(temp):
    if temp < 80:  # drop to 0 only when clearly cool
        hw_interface.stop_fan()
    elif temp < 85:
        hw_interface.set_fan_level(1)
    elif temp < 90:
        hw_interface.set_fan_level(2)
    else:
        hw_interface.reset_fan_to_auto()

class FanMode(Enum):
    AUTO = "auto"
    SILENT = "silent"
    BALANCED = "balanced"
    PERFORMANCE = "performance"
    OFF = "off"
    MANUAL = "manual"
