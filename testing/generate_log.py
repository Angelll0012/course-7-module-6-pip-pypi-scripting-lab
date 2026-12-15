from datetime import datetime

def generate_log(log_data):

    # Check whether the input is a list
    if not isinstance(log_data, list):
        raise ValueError("Input must be a list")

    # Generate a filename using today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Write the log entries into the file
    with open(filename, "w") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    # Display confirmation
    print(f"Log written to {filename}")


if __name__ == "__main__":
    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported",
        "Added succesfully"
    ]

    generate_log(log_data)
