from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.3

while True:
    if cp.light < 30:
        cp.pixels.fill((0, 200, 180))
    else:
        cp.pixels.fill((0, 0, 0))