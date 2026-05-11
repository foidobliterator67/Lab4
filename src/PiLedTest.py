import socket
import time
from time import sleep


# Local imports

#from ..hal import hal_dc_motor as dc_motor


from hal import hal_led as led
# from hal import hal_lcd as LCD
# from hal import hal_dc_motor as dc_motor
# from hal import hal_buzzer as buzzer
# from hal import hal_servo as servo
from hal import hal_input_switch as switch
import version as ver
from PiDemo import blink_led
import time



def blink_w_switch():
    local_ip_address = socket.gethostbyname("raspberrypi")
    switch.init()
    while switch.read_slide_switch() == 1:
        blink_led(0.1)
        if switch.read_slide_switch() == 0:
            start_time = time.time()
            seconds_to_run = 5

            while time.time() - start_time < seconds_to_run and switch.read_slide_switch() == 0:
                blink_led(0.05)

        else:
            pass
            

    # while True:
    #     if switch.read_slide_switch() == 1:
    #         blink_led(0.1)
    # elif switch.read_slide_switch() == 0:
    #     for i in range(1, 50):
    #         blink_led(0.05)


blink_w_switch()
