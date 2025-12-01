from machine import Pin

class Encoder:
    def __init__(self, pinA, pinB):
        self.count = 0
        self.angle = 0
        self.pinA = Pin(pinA, Pin.IN, Pin.PULL_DOWN)
        self.pinB = Pin(pinB, Pin.IN, Pin.PULL_DOWN)
        self.pinA.irq(trigger=Pin.IRQ_RISING, handler=self.channel_a_handler)
        self.pinB.irq(trigger=Pin.IRQ_RISING, handler=self.channel_b_handler)
    
    def channel_a_handler(self, pin):
        if self.pinB.value() == 0:
            self.count = self.count + 1
        else:
            self.count = self.count - 1
        self.angle = self.count / 560 * 360

    def channel_b_handler(self, pin):
        if self.pinA.value() == 0:
            self.count = self.count - 1
        else:
            self.count = self.count + 1
        self.angle = self.count / 560 * 360        
    
    
    
    