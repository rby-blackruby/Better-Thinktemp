import glob
import subprocess

FAN_PATH = "/proc/acpi/ibm/fan"

def __write_fan(command: str):
    with open(FAN_PATH, "w") as f:
        f.write(command)

def set_fan_level(level: int):
    if not 0 <= level <= 7:
        level = "auto"

    __write_fan(f"level {level}")

def stop_fan():
    __write_fan("level 0")

def reset_fan_to_auto():
    __write_fan("level auto")

def get_fan_info():
    with open(FAN_PATH) as f:
        data = f.read().splitlines()
    speed = [x for x in data if "speed" in x][0].split(":")[1].strip()
    level = [x for x in data if "level" in x][0].split(":")[1].strip()
    return speed, level

def get_hwmon_fans():
    fans = []
    for path in glob.glob("/sys/class/hwmon/hwmon*/fan*_input"):
        try:
            with open(path) as f:
                rpm = f.read().strip()
                if rpm and rpm != "0":
                    fans.append(rpm)
        except:
            pass
    return fans

def get_cpu_temp():
    # Routing to devnull, otherwise sensors that are not exposed to be readable
    # still get picked up and throw the following error:
    # ERROR: Can't get value of subfeature temp1_max_alarm: Can't read
    output = subprocess.check_output(["sensors"], stderr=subprocess.DEVNULL).decode()
    for line in output.splitlines():
        if "Package id 0" in line:
            return float(line.split("+")[1].split("°")[0])
    return 0.0

