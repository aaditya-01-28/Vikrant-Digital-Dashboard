# 🚲 E-Bike Smart Dashboard System

This project implements a smart dashboard system for an **E-Bike**, integrating real-time data monitoring, visualization, and hardware interfacing using various Python modules and microcontroller-based components. It simulates vehicle parameters like speed, battery, GPS location, fingerprint authentication, temperature, and Bluetooth communication.

---

## 📦 Features

- **Real-Time Dashboard**: Displays live speed, battery percentage, temperature, location, and alert indicators using PyQt6 GUI.
- **Fingerprint Authentication**: Enrolls and verifies users before bike ignition.
- **GPS Tracking**: Fetches and logs live latitude/longitude coordinates using NMEA parsing.
- **Battery Monitoring**: Uses ADC to monitor and display battery voltage.
- **Bluetooth Communication**: Sends bike telemetry wirelessly to paired devices.
- **Background Removal**: Removes image backgrounds for custom display branding.

---

## 🗂️ Project Structure

| File | Description |
|------|-------------|
| `ui.py` | Basic E-Bike dashboard with speed, battery, indicator, headlight, branding |
| `ui2.py` | Advanced dashboard with temperature, distance tracking, alerts, and dynamic visuals |
| `fingprint.py` | Fingerprint enroll and verification script using serial communication |
| `gps.py` | GPS data fetch using NMEA parsing over serial |
| `bms.py` | Battery voltage monitoring using ADS1115 ADC |
| `bt.py` | Bluetooth server for sending bike data periodically |
| `bg.py` | Removes background from image using `rembg` and `PIL` |
| `test.py` | ML test using KNN on the Iris dataset (likely for experiment or testing UI integrations) |
| `tempCodeRunnerFile.py` | Temporary file, can be ignored or deleted |

---

## 🛠️ Technologies Used

- **Python 3.x**
- **PyQt6** – GUI interface for dashboard
- **Pillow (PIL)** – Image processing
- **rembg** – Background removal
- **pyserial** – Serial communication with hardware (fingerprint & GPS)
- **pynmea2** – GPS sentence parser
- **Adafruit_ADS1x15** – Battery voltage monitoring (via I2C ADC)
- **bluetooth (PyBluez)** – Wireless communication
- **scikit-learn** – For ML-based testing (in `test.py`)

---

## 🔌 Hardware Requirements

- Raspberry Pi (or other Linux-supported microcontroller)
- Fingerprint Sensor (via Serial)
- GPS Module (e.g., NEO-6M)
- ADS1115 ADC Module
- Bluetooth Module (HC-05/06 or Pi built-in)
- LCD or Monitor to display dashboard
- 12V Battery (with safe voltage range)
- Optional: Relay/Actuator to control bike ignition

---

## 🚀 Getting Started

### 1. Install Dependencies

```bash
pip install PyQt6 pynmea2 pyserial pillow rembg scikit-learn adafruit-ads1x15 pybluez
```

### 2. Run the UI Dashboard

```bash
python ui2.py  # for advanced dashboard
```

### 3. Test Fingerprint Sensor

```bash
python fingprint.py
```

### 4. Start GPS Logging

```bash
python gps.py
```

### 5. Monitor Battery Voltage

```bash
python bms.py
```

### 6. Start Bluetooth Data Transmission

```bash
python bt.py
```

---

## 📡 Live Tracking & Telemetry

- `gps.py` tracks the bike's location.
- `bt.py` sends real-time data (speed, battery) via Bluetooth to a connected phone or display.

---

## 🔐 Authentication Flow

- The `fingprint.py` module is used to enroll and verify users.
- If the user is verified, ignition can be allowed (can be linked to relay logic).

---

## 🧪 Future Improvements

- Add ultrasonic sensor integration for auto-stopping (for lift or bucket motor systems).
- Log ride data and alerts to a cloud database.
- Add WebSocket or MQTT support for remote monitoring.
- Integrate water or fire detection module.

---

## 👤 Author

**Aaditya Prabhakar**  
📧 aadityaprabhakar01@gmail.com  
🔗 [LinkedIn](https://www.linkedin.com/in/aaditya-prabhakar-ab4ab527a)