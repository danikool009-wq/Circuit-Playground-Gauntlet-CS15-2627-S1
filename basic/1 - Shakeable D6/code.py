import random
from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.2

while True:
    if cp.shake(shake_threshold=15):
        roll = random.randint(1, 6)
        print(roll)


        cp.pixels.fill((0, 0, 0))
        cp.pixels[0] = (255, 255, 255)
        if roll >= 2:
            cp.pixels[1] = (255, 255, 255)
        if roll >= 3:
            cp.pixels[2] = (255, 255, 255)
        if roll >= 4:
            cp.pixels[3] = (255, 255, 255)
        if roll >= 5:
            cp.pixels[4] = (255, 255, 255)
        if roll >= 6:
            cp.pixels[5] = (255, 255, 255)