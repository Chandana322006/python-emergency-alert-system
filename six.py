def get_sensor_data():
    d={"heart_rate":80,"movement":"high","location":"bangalore"}
    return d
def check_panic(heart_rate, movement):
    if heart_rate > 110 and movement=="high":  # Example threshold for panic
        return True
    return False
def generate_alert(location,heart_rate):
    alert_message="Emergency detected at location: " + location + ", Heart Rate: " + str(heart_rate)
    return alert_message
def send_notification(alert_message):
    print(alert_message)
    return alert_message
def log_event(data):
    print(data)
    return data
def run_system():
    sensor_data = get_sensor_data()

    panic = check_panic(
        heart_rate=sensor_data["heart_rate"],
        movement=sensor_data["movement"]
    )

    if panic:
        location = sensor_data["location"]
        heart_rate = sensor_data["heart_rate"]

        alert = generate_alert(location, heart_rate)
        send_notification(alert)

        log_event({
            "event": "panic_alert",
            "location": location,
            "heart_rate": heart_rate,
            "movement": sensor_data["movement"]
        })

    else:
        log_event({"event": "normal"})
        print("System Normal")
        


run_system()

