#!/usr/bin/env python3
"""
Test script for the simple Arduino code
"""

import serial
import time

def test_simple_arduino():
    """Test the simple Arduino sketch"""
    
    print("Testing Simple Arduino Sketch")
    print("=" * 35)
    
    try:
        # Connect
        arduino = serial.Serial('COM4', 9600, timeout=2)
        time.sleep(3)  # Wait for Arduino reset
        
        print("✓ Connected to Arduino")
        
        # Read startup messages
        print("\nStartup messages:")
        for i in range(10):  # Read up to 10 lines
            if arduino.in_waiting:
                line = arduino.readline().decode('utf-8', errors='ignore').strip()
                if line:
                    print(f"Arduino: {line}")
            time.sleep(0.2)
        
        print("\nTesting commands...")
        
        # Test commands
        commands = ['H', 'F', 'B', 'S', 'TEST']
        
        for cmd in commands:
            print(f"\n--- Testing command: {cmd} ---")
            arduino.write((cmd + '\n').encode())
            arduino.flush()
            
            # Read responses
            time.sleep(1)
            for i in range(5):  # Read up to 5 response lines
                if arduino.in_waiting:
                    response = arduino.readline().decode('utf-8', errors='ignore').strip()
                    if response:
                        print(f"Arduino: {response}")
                time.sleep(0.2)
        
        arduino.close()
        print("\n✓ Test completed!")
        
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == "__main__":
    test_simple_arduino()
