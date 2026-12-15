from adafruit_circuitplayground import cp

while True:
    x = cp.acceleration[0]
    y = cp.acceleration[1]
    cp.pixels.fill((0, 0, 0))

    if x > 1:
        cp.pixels[8] = (255, 0, 0)
        cp.play_tone(440, 0.1)
    elif x < -1:
        cp.pixels[2] = (255, 0, 0)
        cp.play_tone(330, 0.1)
    elif y > 1:
        cp.pixels[5] = (0, 0, 255)
        cp.play_tone(520, 0.1)
    elif y < -1:
        cp.pixels[0] = (0, 0, 255)
        cp.play_tone(260, 0.1)
    else:
        cp.pixels.fill((0, 255, 0))
        cp.play_tone(880, 0.1)