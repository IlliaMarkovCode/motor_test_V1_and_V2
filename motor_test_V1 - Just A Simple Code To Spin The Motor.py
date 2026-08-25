import RPi.GPIO as GPIO
import time

# Use physical pin numbering
GPIO.setmode(GPIO.BOARD)
#Motor Controller #1

# Motor B pins
PWMB = 38
BIN2 = 36
BIN1 = 32

# Standby pin
STBY = 31

#Motor Controller #2

# Motor B pins
PWMB_2 = 16
BIN2_2 = 22
BIN1_2 = 18

# Standby pin
STBY_2 = 15

# Set pins as outputs con #1
GPIO.setup(PWMB, GPIO.OUT)
GPIO.setup(BIN1, GPIO.OUT)
GPIO.setup(BIN2, GPIO.OUT)
GPIO.setup(STBY, GPIO.OUT)

# Set pins as outputs con #2
GPIO.setup(PWMB_2, GPIO.OUT)
GPIO.setup(BIN1_2, GPIO.OUT)
GPIO.setup(BIN2_2, GPIO.OUT)
GPIO.setup(STBY_2, GPIO.OUT)

# PWM for motor speed con #1
pwm = GPIO.PWM(PWMB, 1000)  # 1000 Hz
pwm.start(0)

# PWM for motor speed con #2
pwm_2 = GPIO.PWM(PWMB_2, 1000)
pwm_2.start(0)

def spin_forward(speed, time_length):
     print("Motor forward")

     # Forward
     GPIO.output(BIN1, GPIO.HIGH)
     GPIO.output(BIN2, GPIO.LOW)
     # 50% speed
     pwm.ChangeDutyCycle(speed)
     time.sleep(time_length)
     # Stop motor
     pwm.ChangeDutyCycle(0)

def spin_backward(speed, time_length):
     print("Motor backward")

     # Backward
     GPIO.output(BIN1, GPIO.LOW)
     GPIO.output(BIN2, GPIO.HIGH)
     # 50% speed
     pwm.ChangeDutyCycle(speed)
     time.sleep(time_length)
     # Stop motor
     pwm.ChangeDutyCycle(0)

def stop(time_length):
     pwm.ChangeDutyCycle(0)
     time.sleep(time_length)

try:
     # Enable motor driver
     GPIO.output(STBY_2, GPIO.HIGH)
     GPIO.output(STBY, GPIO.HIGH)
     spin_backward(50, 5)
     stop(1)
     spin_forward(50, 5)

    # Forward
     GPIO.output(BIN1_2, GPIO.HIGH)
     GPIO.output(BIN2_2, GPIO.LOW)
     # 50% speed
     pwm_2.ChangeDutyCycle(50)
     time.sleep(3)

finally:
    # Disable motor driver
    GPIO.output(STBY, GPIO.LOW)
    GPIO.output(STBY_2, GPIO.LOW)

    pwm.stop()
    pwm_2.stop()
    GPIO.cleanup()
