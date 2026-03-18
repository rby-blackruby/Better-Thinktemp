import atexit
import signal
import sys

from core import hw_interface

CPU_TEMP_THRESHOLD = 90 # Celsius

def apply_safety_guard():
    atexit.register(__cleanup)  # set fan to level auto on normal exit
    sys.excepthook = __on_crash  # set fan to level auto on unhandled exceptions
    signal.signal(signal.SIGINT, __on_signal)  # reset fan on Ctrl+C
    signal.signal(signal.SIGTERM, __on_signal)  # reset fan on kill

def __cleanup():
    hw_interface.reset_fan_to_auto()

def __on_crash(exc_type, exc_value, exc_traceback):
    hw_interface.reset_fan_to_auto()
    sys.__excepthook__(exc_type, exc_value, exc_traceback)

def __on_signal(sig, frame):
    hw_interface.reset_fan_to_auto()
    sys.exit(0)
