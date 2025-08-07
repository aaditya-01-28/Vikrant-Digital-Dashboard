import serial
import pynmea2

port = "/dev/ttyS0"  # Adjust port if needed
ser = serial.Serial(port, baudrate=9600, timeout=1)

def get_gps_data():
    while True:
        line = ser.readline().decode('ascii', errors='replace')
        if line.startswith("$GPGGA"):
            msg = pynmea2.parse(line)
            print(f"Latitude: {msg.latitude}, Longitude: {msg.longitude}")

get_gps_data()
