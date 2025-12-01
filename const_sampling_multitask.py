import time
import math

t = 0
t_prev1 = 0
T1 = 1000
t_prev2 = 0
T2 = 2000
t_prev3 = 0
T3 = 5000

y1 = 0
y2 = 0
f = 2

while True:
    t = time.ticks_us()
    
    if(time.ticks_diff(t, t_prev1) >= T1):
        y1 = math.sin(2*math.pi*f * t/100000)
        t_prev1 = t
        
    if(time.ticks_diff(t, t_prev2) >= T2):
        y2 = math.cos(2*math.pi*f * t/100000)
        t_prev2 = t
    
    if(time.ticks_diff(t, t_prev3) >= T3):
        print(f"{y1} \t {y2}")
        t_prev3 = t