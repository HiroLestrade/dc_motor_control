from machine import Pin, PWM, ADC
import time
from dcmotor import DCMotor
from current_sensor import CurrentSensor
from encoder import Encoder
from pid import PID

motor = DCMotor(4,2,3)
current = CurrentSensor(26, 0.05)
encoder = Encoder(1, 0)
pid = PID(1,0.0001,0)

t = 0
t_prev1 = 0
T1 = 5000

q_ref = 270

try:
    while True:
        t = time.ticks_us()
        
        dt = time.ticks_diff(t, t_prev1)
        
        if dt >= T1:
            q = encoder.angle
            
            #qd = trajectory(t)
            
            u = pid.control(t, dt, q, q_ref)
            
            if u >  100:	u =  100
            if u < -100:	u = -100
            
            direction = 1 if u >= 0 else -1
            motor.on(int(abs(u)), direction)
            
            print(f"{q}, {pid.e/q_ref * 100}, {u}")
            t_prev1 = t
            
except KeyboardInterrupt:
    print("Saliendo...\n")
    motor.stop()
