import time
from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.3

colors = [
    (255, 0, 0),
    (255, 100, 0),
    (255, 200, 0),
    (150, 255, 0),
    (0, 255, 0),
    (0, 255, 150),
    (0, 200, 255),
    (0, 0, 255),
    (120, 0, 255),
    (255, 0, 150),
]

while True:
    i = 0
    while i < 10:
        cp.pixels[i] = colors[i]
        i = i + 1

    if cp.switch:
        first = colors.pop(0)
        colors.append(first)
    else:
        last = colors.pop()
        colors.insert(0, last)

    time.sleep(1)