import serial

# Ouvre le port série (adapter si nécessaire : ttyACM0, ttyUSB1, etc.)
ser = serial.Serial('/dev/ttyACM0', 9600, timeout=1)

print("Lecture des données...")

while True:
    data = ser.read(1)  # Lire 4 octets
    if data:

        # Affichage en ASCII
        ascii_values = data.decode('ascii', errors='replace')

        print("ASCII :", ascii_values)

        for byte in data:
            print(f"  {byte:02X}    {byte:08b}")
        print()

