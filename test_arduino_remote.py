#!/usr/bin/env python3
"""
Arduino Remote Control Tester
Python script to test the Arduino IR remote control system
"""

import serial
import time
import sys

def test_arduino_remote():
    """Test the Arduino remote control system"""
    
    # Configuration
    ARDUINO_PORT = 'COM4'  # Change this to your Arduino port
    BAUD_RATE = 9600
    
    print("Arduino Remote Control Tester")
    print("=" * 40)
    print(f"Connecting to Arduino on {ARDUINO_PORT}...")
    
    try:
        # Connect to Arduino
        arduino = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=2)
        time.sleep(2)  # Wait for Arduino to initialize
        
        print("✓ Connected successfully!")
        print("Waiting for Arduino startup messages...\n")
        
        # Read startup messages
        time.sleep(1)
        while arduino.in_waiting:
            response = arduino.readline().decode().strip()
            if response:
                print(f"Arduino: {response}")
        
        print("\n" + "=" * 40)
        print("MANUAL CONTROL MODE")
        print("=" * 40)
        print("Commands:")
        print("  f = Forward (single)")
        print("  b = Backward (single)") 
        print("  cf = Continuous Forward (endless)")
        print("  cb = Continuous Backward (endless)")
        print("  s = Stop")
        print("  t = Run test sequence")
        print("  h = Help")
        print("  q = Quit")
        print("=" * 40)
        
        while True:
            # Get user input
            command = input("\nEnter command: ").strip().lower()
            
            if command == 'q' or command == 'quit':
                print("Exiting...")
                break
            elif command == 'f' or command == 'forward':
                send_command(arduino, "FORWARD")
            elif command == 'b' or command == 'backward':
                send_command(arduino, "BACKWARD")
            elif command == 'cf' or command == 'continuous_forward':
                print("⚠️  STARTING CONTINUOUS FORWARD - Car will move endlessly!")
                print("   Send 's' to stop when needed.")
                send_command(arduino, "CONTINUOUS_FORWARD")
            elif command == 'cb' or command == 'continuous_backward':
                print("⚠️  STARTING CONTINUOUS BACKWARD - Car will move endlessly!")
                print("   Send 's' to stop when needed.")
                send_command(arduino, "CONTINUOUS_BACKWARD")
            elif command == 's' or command == 'stop':
                send_command(arduino, "STOP")
            elif command == 't' or command == 'test':
                send_command(arduino, "TEST")
            elif command == 'h' or command == 'help':
                send_command(arduino, "HELP")
            elif command == '':
                continue  # Empty input, just continue
            else:
                print(f"Unknown command: {command}")
                print("Type 'h' for help or 'q' to quit")
        
        arduino.close()
        print("Connection closed.")
        
    except serial.SerialException as e:
        print(f"✗ Failed to connect to Arduino: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure Arduino is connected to the correct port")
        print("2. Check that no other programs are using the serial port")
        print("3. Try uploading the arduino_test_manual.ino sketch first")
        return False
    except KeyboardInterrupt:
        print("\nInterrupted by user")
        if 'arduino' in locals():
            arduino.close()
        return False

def send_command(arduino, command):
    """Send a command to Arduino and read the response"""
    try:
        # Send command
        arduino.write((command + '\n').encode())
        arduino.flush()
        
        print(f"Sent: {command}")
        
        # Read response with timeout
        start_time = time.time()
        while time.time() - start_time < 3:  # 3 second timeout
            if arduino.in_waiting:
                response = arduino.readline().decode().strip()
                if response:
                    print(f"Arduino: {response}")
            time.sleep(0.1)
            
    except Exception as e:
        print(f"Error sending command: {e}")

def auto_test_sequence():
    """Run an automatic test sequence"""
    ARDUINO_PORT = 'COM4'
    BAUD_RATE = 9600
    
    print("Running automatic test sequence...")
    
    try:
        arduino = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=2)
        time.sleep(2)
        
        # Clear any startup messages
        while arduino.in_waiting:
            arduino.readline()
        
        test_commands = [
            ("FORWARD", "Testing forward movement"),
            ("STOP", "Stopping movement"),
            ("BACKWARD", "Testing backward movement"), 
            ("STOP", "Stopping movement"),
            ("TEST", "Running Arduino internal test")
        ]
        
        for command, description in test_commands:
            print(f"\n{description}...")
            send_command(arduino, command)
            time.sleep(2)  # Wait between commands
        
        print("\nAutomatic test completed!")
        arduino.close()
        
    except Exception as e:
        print(f"Test failed: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == 'auto':
        auto_test_sequence()
    else:
        test_arduino_remote()
