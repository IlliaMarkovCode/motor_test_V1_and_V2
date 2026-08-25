import RPi.GPIO as GPIO
import time

# Use physical pin numbering
GPIO.setmode(GPIO.BOARD)

#Motor Controller #1

# Motor B pins
PWMB = 38
BIN2 = 36
BIN1 = 32

# Motor A pins
PWMA = 37
AIN2 = 35
AIN1 = 33

# Standby pin
STBY = 31



#Motor Controller #2

# Motor B pins
PWMB_2 = 16
BIN2_2 = 22
BIN1_2 = 18

# Motor A pins
PWMA_2 = 29
AIN2_2 = 26
AIN1_2 = 24

# Standby pin
STBY_2 = 15

# Set pins as outputs con #1
# Motor B
GPIO.setup(PWMB, GPIO.OUT)
GPIO.setup(BIN1, GPIO.OUT)
GPIO.setup(BIN2, GPIO.OUT)

# Motor A
GPIO.setup(PWMA, GPIO.OUT)
GPIO.setup(AIN1, GPIO.OUT)
GPIO.setup(AIN2, GPIO.OUT)

#Standby
GPIO.setup(STBY, GPIO.OUT)

# Set pins as outputs con #2
# Motor B
GPIO.setup(PWMB_2, GPIO.OUT)
GPIO.setup(BIN1_2, GPIO.OUT)
GPIO.setup(BIN2_2, GPIO.OUT)

# Motor A
GPIO.setup(PWMA_2, GPIO.OUT)
GPIO.setup(AIN1_2, GPIO.OUT)
GPIO.setup(AIN2_2, GPIO.OUT)

#Standby
GPIO.setup(STBY_2, GPIO.OUT)

# PWM for motor speed con #1

# Motor B
pwm_b= GPIO.PWM(PWMB, 1000)  # 1000 Hz
pwm_b.start(0)

# Motor A
pwm_a = GPIO.PWM(PWMA, 1000)
pwm_a.start(0)

# PWM for motor speed con #2

# Motor B
pwm_2_b = GPIO.PWM(PWMB_2, 1000)
pwm_2_b.start(0)

# Motor A
pwm_2_a = GPIO.PWM(PWMA_2, 1000)
pwm_2_a.start(0)

def motorConntrollerOne(speed, time_length, motor_A_or_B, clockwise):
     if motor_A_or_B == "B":
          if clockwise:  
               GPIO.output(BIN1, GPIO.HIGH)
               GPIO.output(BIN2, GPIO.LOW)
               pwm_b.ChangeDutyCycle(speed)
          else:
               GPIO.output(BIN1, GPIO.LOW)
               GPIO.output(BIN2, GPIO.HIGH)
               pwm_b.ChangeDutyCycle(speed)
     
     else:
          if clockwise:
               GPIO.output(AIN1, GPIO.HIGH)
               GPIO.output(AIN2, GPIO.LOW)
               pwm_a.ChangeDutyCycle(speed)
          else:
               GPIO.output(AIN1, GPIO.LOW)
               GPIO.output(AIN2, GPIO.HIGH)
               pwm_a.ChangeDutyCycle(speed)

     
     time.sleep(time_length)
     
     pwm_a.ChangeDutyCycle(0)
     pwm_b.ChangeDutyCycle(0)

def motorConntrollerTwo(speed, time_length, motor_A_or_B, clockwise):
     if motor_A_or_B == "B":
          if clockwise:  
               GPIO.output(BIN1_2, GPIO.HIGH)
               GPIO.output(BIN2_2, GPIO.LOW)
               pwm_2_b.ChangeDutyCycle(speed)
          else:
               GPIO.output(BIN1_2, GPIO.LOW)
               GPIO.output(BIN2_2, GPIO.HIGH)
               pwm_2_b.ChangeDutyCycle(speed)
     
     else:
          if clockwise:
               GPIO.output(AIN1_2, GPIO.HIGH)
               GPIO.output(AIN2_2, GPIO.LOW)
               pwm_2_a.ChangeDutyCycle(speed)
          else:
               GPIO.output(AIN1_2, GPIO.LOW)
               GPIO.output(AIN2_2, GPIO.HIGH)
               pwm_2_a.ChangeDutyCycle(speed)

     
     time.sleep(time_length)
     
     pwm_2_a.ChangeDutyCycle(0)
     pwm_2_b.ChangeDutyCycle(0)


def stopConntrollerOne(time_length, motor_A_or_B):
     if motor_A_or_B == "B":
          pwm_b.ChangeDutyCycle(0)
     else:
          pwm_a.ChangeDutyCycle(0)
     time.sleep(time_length)

def stopConntrollerTwo(time_length, motor_A_or_B):
     if motor_A_or_B == "B":
          pwm_2_b.ChangeDutyCycle(0)
     else:
          pwm_2_a.ChangeDutyCycle(0)
     time.sleep(time_length)

def enableMotorDrivers():
     # Enable motor driver
     GPIO.output(STBY_2, GPIO.HIGH)
     GPIO.output(STBY, GPIO.HIGH)

def disableMotorDrivers():
     # Disable motor driver
     GPIO.output(STBY, GPIO.LOW)
     GPIO.output(STBY_2, GPIO.LOW)
  
try:
    enableMotorDrivers()
    #put your motor controlls in here
    motorConntrollerOne(50, 3, "B", True)
    motorConntrollerOne(50, 3, "A", True)
    motorConntrollerTwo(50, 3, "B", True)
    motorConntrollerTwo(50, 3, "A", False)

finally:
    disableMotorDrivers()
    pwm_a.stop()
    pwm_2_a.stop()
    pwm_b.stop()
    pwm_2_b.stop()
    GPIO.cleanup()
