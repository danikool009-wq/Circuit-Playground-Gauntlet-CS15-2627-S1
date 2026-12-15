from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.3

while True:
    a, b, c = cp.acceleration

    red = (a + 10) * 12.75
    green = (b + 10) * 12.75
    blue = (c + 10) * 12.75

    red = int(red)
    green = int(green)
    blue = int(blue)

    if red < 0:
        red = 0
    if red > 255:
        red = 255
    if green < 0:
        green = 0
    if green > 255:
        green = 255
    if blue < 0:
        blue = 0
    if blue > 255:
        blue = 255

    cp.pixels.fill((red, green, blue))