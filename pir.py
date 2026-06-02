from gpiozero import MotionSensor
from time import sleep

pir = MotionSensor(17)

antal_biler = 0

while True:

    pir.wait_for_motion()

    antal_biler += 1

    print("Bil kørt ind")
    print("Antal biler:", antal_biler)

    sleep(3)
