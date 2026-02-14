import RPi.GPIO as gp

gp.setmode(gp.BCM)
ir_right = 2
ir_left = 3

gp.setup(ir_left, gp.IN)
gp.setup(ir_right, gp.IN)

while True:
    vr = gp.input(ir_right)
    vl = gp.input(ir_left)

    kgdigdigigsd