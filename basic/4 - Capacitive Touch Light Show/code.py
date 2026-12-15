from adafruit_circuitplayground import cp
import time
cp.pixels.brightness = 0.2
cp.pixels.fill((0, 0, 0))
while True:
    if cp.touch_A1:
        if cp.pixels[6] == (0, 0, 0):
            cp.pixels[6] = (255, 0, 0)
        else:
            cp.pixels[6] = (0, 0, 0)
        time.sleep(1)

    if cp.touch_A2:
        if cp.pixels[7] == (0, 0, 0):
            cp.pixels[7] = (255, 128, 0)
            cp.pixels[8] = (255, 128, 0)
        else:
            cp.pixels[7] = (0, 0, 0)
            cp.pixels[8] = (0, 0, 0)
        time.sleep(1)

    if cp.touch_A3:
        if cp.pixels[9] == (0, 0, 0):
            cp.pixels[9] = (255, 255, 0)
        else:
            cp.pixels[9] = (0, 0, 0)
        time.sleep(1)

    if cp.touch_A4:
        if cp.pixels[0] == (0, 0, 0):
            cp.pixels[0] = (0, 255, 0)
        else:
            cp.pixels[0] = (0, 0, 0)
        time.sleep(1)

    if cp.touch_A5:
        if cp.pixels[1] == (0, 0, 0):
            cp.pixels[1] = (0, 255, 255)
            cp.pixels[2] = (0, 255, 255)
        else:
            cp.pixels[1] = (0, 0, 0)
            cp.pixels[2] = (0, 0, 0)
        time.sleep(1)

    if cp.touch_A6:
        if cp.pixels[3] == (0, 0, 0):
            cp.pixels[3] = (0, 0, 255)
            cp.pixels[4] = (0, 0, 255)
        else:
            cp.pixels[3] = (0, 0, 0)
            cp.pixels[4] = (0, 0, 0)
        time.sleep(1)

    if cp.touch_A7:
        if cp.pixels[5] == (0, 0, 0):
            cp.pixels[5] = (160, 0, 255)
        else:
            cp.pixels[5] = (0, 0, 0)
        time.sleep(1)