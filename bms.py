import Adafruit_ADS1x15

adc = Adafruit_ADS1x15.ADS1115()
GAIN = 1  # Set gain for measurement

def read_battery_voltage():
    voltage = adc.read_adc(0, gain=GAIN) * 0.001  # Convert ADC value to voltage
    print(f"Battery Voltage: {voltage}V")
    return voltage

read_battery_voltage()
