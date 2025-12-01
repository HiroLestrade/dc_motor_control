from machine import Pin, PWM
import time

class DCMotor:
    def __init__(self, pin_en, pin_A, pin_B, freq=1000):
        self.pin_en = Pin(pin_en, Pin.OUT)
        self.pin_A = PWM(Pin(pin_A))
        self.pin_A.freq(freq)
        self.pin_A.duty_u16(0)
        self.pin_B = PWM(Pin(pin_B))
        self.pin_B.freq(freq)
        self.pin_B.duty_u16(0)
        self.freq = freq

    def on(self, duty=100, direction=1):
        self.pin_en.high()
        if duty < 0 or duty > 100 or (direction != 1 and direction != -1):
            return
        if(direction == 1):
            self.pin_A.duty_u16((duty * 65535) // 100)
            self.pin_B.duty_u16(0)
        else:
            self.pin_A.duty_u16(0)
            self.pin_B.duty_u16((duty * 65535) // 100)

    def stop(self):
        self.pin_A.duty_u16(0)
        self.pin_B.duty_u16(0)
        self.pin_en.low()
