import RPi.GPIO as GPIO #import RPi.GPIO module
from time import time,sleep
from hal import hal_led as led
from hal import hal_servo as servo

def init():
    GPIO.setmode(GPIO.BCM) #choose BCM mode
    GPIO.setwarnings(False)
    GPIO.setup(22,GPIO.IN) #set GPIO 22 as input


def read_slide_switch():
    if GPIO.input(22):
        return 1
    else:        
        return 0 

def blink_led(delay):
    # Led Blink
    led.init()

    led.set_output(0, 1)
    sleep(delay)

    led.set_output(0, 0)
    sleep(delay)

    led.set_output(0, 1)
    sleep(delay)

    led.set_output(0, 0)
    sleep(delay)
    
def main():
    init()
    print("slide switch")
    
    start_time = 0
    
    while True:
        
        state = read_slide_switch()
        if state == 1: 
            start_time = 0
            blink_led(0.2)
        else:
            # start timer
            if start_time == 0: 
                start_time  = time()
                
            elapsed_time = time() - start_time
            
           
         
            
            if elapsed_time < 5:
                blink_led(0.1)
            else:
                led.set_output(0, 0)
            
        
# Main entry point
if __name__ == "__main__":
    main()