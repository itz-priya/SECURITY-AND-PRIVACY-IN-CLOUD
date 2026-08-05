# Log Monitoring System with Incident Management

def generate_incident(log_group, log_stream, log_message):

    # Detect anomaly in log message
    anomaly_keywords = [
        "failed login",
        "unauthorized access",
        "error",
        "attack"
    ]

    anomaly_detected = False

    for keyword in anomaly_keywords:
        if keyword in log_message.lower():
            anomaly_detected = True
            break

    # Generate incident
    if anomaly_detected:

        incident_title = (
            "Anomaly Detected in Log Stream: "
            + log_stream
        )

        incident_description = (
            "Anomaly detected in log group: "
            + log_group
            + "\nLog message: "
            + log_message
        )

        print("INCIDENT GENERATED")
        print("------------------------------")
        print("Title:", incident_title)
        print("Description:")
        print(incident_description)
        print("Impact: 1")
        print("Urgency: 1")
        print("Severity: 1")

    else:
        print("No anomaly detected.")
        print("No incident generated.")


# Sample log event
log_group = "CloudSecurityLogs"
log_stream = "Server-01"

log_message = (
    "Unauthorized access detected "
    "from unknown IP address"
)

# Monitor log and generate incident
generate_incident(
    log_group,
    log_stream,
    log_message
)