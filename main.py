import vgamepad
import subprocess
import json
import time

gamepad = vgamepad.VX360Gamepad()

send = gamepad.update
def steer(value):
    gamepad.left_joystick(x_value=value, y_value=0)
    send()

# hyprland only
def getsteer():
    out = subprocess.run(["hyprctl", "-j", "cursorpos"], capture_output=True, text=True)
    if (out.returncode == 0):
        data = json.loads(out.stdout)
        print(data["x"], data["y"])
        return (data["x"], data["y"])
    return (0, 0)

while True:
    pos = getsteer()
    # assume 1920x1080
    center = 1920 / 2
    x = pos[0]
    if (x < center):
        x = 32767 - (x / center * 32767)
        x *= -1
    elif (x > center):
        x = (x - center) / center * 32767
    else:
        x = 0
    steer(int(x))

    time.sleep(0.01)
