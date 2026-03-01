from RPLCD.i2c import CharLCD
from gpiozero import InputDevice, DistanceSensor
import spidev
import time

# ----------------- LCD Setup -----------------
lcd = CharLCD('PCF8574', 0x27, cols=16, rows=2)

# ----------------- MCP3008 for LM35 -----------------
spi = spidev.SpiDev()
spi.open(0, 0)  # bus 0, device 0
spi.max_speed_hz = 1350000

def read_adc(channel):
    # MCP3008 expects 3-byte message
    adc = spi.xfer2([1, (8 + channel) << 4, 0])
    data = ((adc[1]&3) << 8) + adc[2]
    return data

def read_temp():
    raw = read_adc(0)  # LM35 connected to CH0
    voltage = (raw * 3.3) / 1023  # Convert to voltage
    temp_c = voltage * 100       # LM35: 10mV per °C
    return temp_c

# ----------------- IR Sensor -----------------
ir_sensor = InputDevice(17)  # GPIO17

# ----------------- Ultrasonic Sensor -----------------
ultrasonic = DistanceSensor(echo=22, trigger=27)

# ----------------- Main Loop -----------------
try:
    while True:
        temp = read_temp()
        ir = "Detected" if ir_sensor.is_active else "No Obstacle"
        distance = ultrasonic.distance * 100  # meters → cm

        lcd.clear()
        lcd.write_string(f"T:{temp:.1f}C D:{distance:.0f}cm")
        lcd.cursor_pos = (1, 0)
        lcd.write_string(f"IR:{ir}")

        print(f"Temp: {temp:.1f}C | Distance: {distance:.0f}cm | IR: {ir}")
        time.sleep(1)

except KeyboardInterrupt:
    lcd.clear()
    print("Program stopped")
