class PID:
    def __init__(self, kp, ki, kd):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.e = 0
        self.int_e = 0
        self.dedt = 0
    
    def control(self, t, dt, q, qd):
        t = t / 1000000
        dt = dt/1000000
        self.e = qd - q
        self.int_e = self.int_e + self.e * dt
        self.dedt = self.e/dt
        u = self.kp * self.e + self.ki * self.int_e + self.kd * self.dedt
        return u