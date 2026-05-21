import serial

ser = serial.Serial(
    port="/dev/serial0",
    baudrate=115200,
    timeout=1
)

print("Listening UART from STM32...")

while True:
    line = ser.readline().decode("utf-8", errors="ignore").strip()
    if line:
        print("STM32:", line)