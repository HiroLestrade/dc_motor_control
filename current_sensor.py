from machine import Pin, ADC

class CurrentSensor:
    def __init__(self, adc_pin, alpha=1, voltage_bias=2.5, sensitivity=0.066):
        self.adc_pin = adc_pin
        self.adc = ADC(Pin(adc_pin))
        self.alpha = alpha
        self.voltage_bias = voltage_bias
        self.sensitivity = sensitivity
        self.value = 0
        self.voltage = 0
        self.current = 0
        self.current_f = 0
        
    def measurement(self):
        self.value = self.adc.read_u16()
        self.voltage = self.value * 3.3 / 65535
        self.current = (self.voltage - self.voltage_bias) / self.sensitivity
        self.current_f = self.alpha * self.current + (1 - self.alpha) * self.current_f
        return self.current_f
