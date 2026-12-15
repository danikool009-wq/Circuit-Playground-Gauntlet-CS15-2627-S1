import random
from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.2
cp.pixels.fill((0, 0, 0))

winner = 0
wait = random.randint(3000, 8000)
count = 0

while winner == 0 and count < wait:
    if cp.button_a:
        winner = 2
    elif cp.button_b:
        winner = 1
    count = count + 1

if winner == 0:
    cp.pixels.fill((255, 255, 255))
    while winner == 0:
        if cp.button_a:
            winner = 1
        elif cp.button_b:
            winner = 2

if winner == 1:
    cp.pixels.fill((0, 0, 255))
else:
    cp.pixels.fill((0, 255, 0))