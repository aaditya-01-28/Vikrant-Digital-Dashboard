import serial
import time

ser = serial.Serial('/dev/ttyUSB0', baudrate=57600, timeout=1)

def enroll_fingerprint():
    ser.write(b'\xEF\x01\xFF\xFF\xFF\xFF\x01\x00\x03\x01\x00\x05')  # Enroll command
    time.sleep(2)
    response = ser.read(12)
    if response:
        print("Fingerprint enrolled successfully!")

def verify_fingerprint():
    ser.write(b'\xEF\x01\xFF\xFF\xFF\xFF\x01\x00\x03\x02\x00\x06')  # Verify command
    time.sleep(2)
    response = ser.read(12)
    if response:
        print("User Verified!")
    else:
        print("Authentication Failed.")

# Test Authentication
enroll_fingerprint()
verify_fingerprint()
