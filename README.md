# Python Emergency Alert System

A simple emergency alert system that monitors sensor data and detects panic conditions.

## Functions

- `get_sensor_data()` - Retrieves sensor data (heart rate, movement, location)
- `check_panic(heart_rate, movement)` - Checks if panic condition is met
- `generate_alert(location, heart_rate)` - Generates emergency alert message
- `send_notification(alert_message)` - Sends the alert notification
- `log_event(data)` - Logs events to console
- `run_system()` - Main system that runs the emergency detection flow

## Usage

```bash
python six.py
```

## How It Works

1. The system fetches sensor data including heart rate, movement, and location
2. It checks if the heart rate is above 110 AND movement is "high"
3. If panic is detected, it generates and sends an alert
4. Otherwise, it logs a "normal" event