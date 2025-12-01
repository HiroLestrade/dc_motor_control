from machine import Pin, PWM, ADC
import time
import uos
import struct
import sys
import select
from dcmotor import DCMotor
from current_sensor import CurrentSensor
from encoder import Encoder
from pid import PID

buf = bytearray(8)
buf_receive = bytearray(4)

poll = select.poll()
poll.register(sys.stdin, select.POLLIN)

#uart = UART(0, baudrate=9600, bits=8, parity=None, stop=1, tx=Pin(0), rx=Pin(1))
uos.dupterm(None)

motor = DCMotor(4,2,3)
current = CurrentSensor(26, 0.05)
encoder = Encoder(6, 5)
pid = PID(1,0.1,0)

t = 0

t_prev1 = 0
T1 = 1000

t_prev2 = 0
T2 = 1000

t_prev3 = 0
T3 = 1000

q_ref = 0

led = Pin('LED', Pin.OUT)
led.off()

try:
    while True:
        t = time.ticks_us()
        
        dt1 = time.ticks_diff(t, t_prev1)
        if dt1 >= T1:
            q = encoder.angle
            
            #qd = trajectory(t)
            
            u = pid.control(t, dt1, q, q_ref)
            
            if u > 100:		u = 100
            if u < -100:	u = -100
            
            direction = 1 if u >= 0 else -1
            motor.on(int(abs(u)), direction)
            
            #print(f"{q}, {pid.e/q_ref * 100}, {u}")
            print(f"{q}")
            t_prev1 = t
            
        dt2 = time.ticks_diff(t, t_prev2)
        if dt2 >= T2:
            struct.pack_into('<ff', buf, 0, q, q_ref)
            sys.stdout.buffer.write(b'V')
            sys.stdout.buffer.write(buf)
            sys.stdout.buffer.write(b'\n')
            t_prev2 = t
            
        dt3 = time.ticks_diff(t, t_prev3)
        if dt3 >= T3:
            if poll.poll(0):  
                head = sys.stdin.buffer.read(1)
                if head == b'V':
                    q_ref = struct.unpack('<f', buf_receive)
                    led.toggle()
            t_prev3 = t
except KeyboardInterrupt:
    print("Saliendo...\n")
    motor.stop()

