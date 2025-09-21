import tempfile
import os

def run_simulation():
    # Insecure temporary file creation - vulnerability
    temp_file_path = tempfile.mktemp(suffix=".tmp")
    with open(temp_file_path, "w") as f:
        f.write("Simulation data: High voltage test results.\n")
        f.write("Status: Running\n")
    print(f"Simulation started, data being written to {temp_file_path}")

    # Simulate some high voltage calculations
    voltage = 1000000  # 1 MV
    current = 15      # Amps
    power = voltage * current
    print(f"Calculated power: {power} Watts")

    # Simulate a potential error condition
    if voltage > 1000000:
        print("ERROR: Voltage overload detected!")
        # In a real scenario, this might lead to a crash or incorrect results
        return False

    with open(temp_file_path, "a") as f:
        f.write("Status: Completed\n")
    print("Simulation completed successfully.")
    return True

if __name__ == "__main__":
    if run_simulation():
        print("Main simulation process finished.")
    else:
        print("Main simulation process failed due to an error.")
