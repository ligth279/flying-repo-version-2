#!/usr/bin/env python3
"""
Simple Arduino Test - Quick connection and command test
"""

import serial
import time

def simple_test():
    """Simple test to check basic Arduino communication"""
    
    ARDUINO_PORT = 'COM4'
    BAUD_RATE = 9600
    
    print("Simple Arduino Connection Test")
    print("=" * 35)
    
    try:
        # Connect to Arduino
        print(f"Connecting to {ARDUINO_PORT}...")
        arduino = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=3)
        time.sleep(3)  # Give Arduino time to initialize
        
        print("✓ Connected!")
        
        # Read any startup messages
        print("\nArduino startup messages:")
        print("-" * 25)
        time.sleep(1)
        while arduino.in_waiting:
            try:
                response = arduino.readline().decode('utf-8', errors='ignore').strip()
                if response:
                    print(f"Arduino: {response}")
            except Exception as e:
                print(f"Error reading: {e}")
        
        print("\nSending test commands...")
        print("-" * 25)
        
        # Test basic commands
        test_commands = ['H', 'F', 'S']
        
        for cmd in test_commands:
            print(f"\nSending: {cmd}")
            arduino.write((cmd + '\n').encode())
            arduino.flush()
            
            # Wait for response
            time.sleep(0.5)
            response_count = 0
            while arduino.in_waiting and response_count < 5:
                try:
                    response = arduino.readline().decode('utf-8', errors='ignore').strip()
                    if response:
                        print(f"Arduino: {response}")
                        response_count += 1
                except Exception as e:
                    print(f"Error reading response: {e}")
                    break
        
        print("\n✓ Test completed successfully!")
        arduino.close()
        return True
        
    except serial.SerialException as e:
        print(f"✗ Serial connection error: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    simple_test()
