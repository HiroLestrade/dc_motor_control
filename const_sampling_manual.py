import time

t = 0
t_prev = 0
T = 1000

while True:
    t = time.ticks_us()
    if(t - t_prev >= T):
        print(100*(t - t_prev)/T - 100)
        t_prev = t
