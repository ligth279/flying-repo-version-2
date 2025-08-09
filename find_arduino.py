#!/usr/bin/env python3
"""
Arduino Port Scanner
Scans for available COM ports to help find your Arduino
"""

import serial.tools.list_ports

def find_arduino_ports():
    """Find and list all available COM ports, highlighting potential Arduino ports"""
    print("Scanning for available COM ports...")
    print("=" * 50)
    
    ports = serial.tools.list_ports.comports()
    arduino_ports = []
    
    if not ports:
        print("No COM ports found!")
        return []
    
    for port in ports:
        print(f"Port: {port.device}")
        print(f"  Description: {port.description}")
        print(f"  Hardware ID: {port.hwid}")
        
        # Check if this might be an Arduino
        description_lower = port.description.lower()
        hwid_lower = port.hwid.lower()
        
        if any(keyword in description_lower for keyword in ['arduino', 'usb serial', 'ch340', 'ftdi']):
            arduino_ports.append(port.device)
            print(f"  -> Possible Arduino detected!")
        
        if any(keyword in hwid_lower for keyword in ['arduino', 'ch340', 'ftdi', '2341']):
            if port.device not in arduino_ports:
                arduino_ports.append(port.device)
            print(f"  -> Arduino hardware detected!")
        
        print()
    
    if arduino_ports:
        print(f"Recommended Arduino ports: {', '.join(arduino_ports)}")
        print(f"Try updating config.py with: ARDUINO_PORT = '{arduino_ports[0]}'")
    else:
        print("No Arduino devices detected.")
        print("Make sure your Arduino is connected and drivers are installed.")
    
    return arduino_ports

def test_port(port_name, baud_rate=9600):
    """Test if we can connect to a specific port"""
    try:
        print(f"Testing connection to {port_name}...")
        ser = serial.Serial(port_name, baud_rate, timeout=1)
        ser.close()
        print(f"✓ Successfully connected to {port_name}")
        return True
    except Exception as e:
        print(f"✗ Failed to connect to {port_name}: {e}")
        return False

if __name__ == "__main__":
    arduino_ports = find_arduino_ports()
    
    if arduino_ports:
        print("\nTesting connections...")
        for port in arduino_ports:
            test_port(port)
    
    input("\nPress Enter to exit...")
