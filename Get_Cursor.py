import pyautogui

print("Move mouse to the position to get coordinates. Press CTRL+C to stop.")

while True:
    x, y = pyautogui.position()
    print(f"X: {x} Y: {y}", end="\r")


#
