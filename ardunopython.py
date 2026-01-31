import serial
import time
import datetime

line1 = True
arduino_port = "COM3"
baud = 9600
filename = 'finaloutput.txt'
try:
    ser = serial.Serial(arduino_port, baud)
    print("Connected to Arduino port:" + arduino_port)
    while True:
        try:
            line = ser.readline().decode('utf-8').strip()
            timestamp = datetime.datetime.now().strftime('%Y %m %d   %H %M %S')
            with open(filename, 'a') as pyfile:
                print(f"File created at {filename}")
                if line1:
                    pyfile.write(f"{line}\n")
                    print(f"{line}\n")
                    line1 = False
                else:   
                        pyfile.write(f"{timestamp}        {line} \n")
                        print(f"{timestamp}        {line} \n")
        except KeyboardInterrupt as e:
            print(e)
            print("Closed serial port")
            pyfile.close()
            
            break

except serial.SerialException as e:
    print(f"Could not open serial port {arduino_port}: {e}")

finally:
    if ser.is_open:
        ser.close()
