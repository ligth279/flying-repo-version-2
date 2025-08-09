# Arduino IR Remote Control Test Setup

## Hardware Connections

### Arduino Uno to HY-200TX-SA Transmitter:

```
Arduino Uno          HY-200TX-SA
-----------          -----------
5V            --->   V+ (Power)
GND           --->   V- (Ground)
Digital Pin 2 --->   Forward switch input point
Digital Pin 3 --->   Backward switch input point
```

### Detailed Connection Steps:

1. **Power Connections:**
   - Connect Arduino 5V pin to HY-200TX-SA V+ terminal
   - Connect Arduino GND pin to HY-200TX-SA V- terminal

2. **Signal Connections:**
   - Locate the forward switch on your HY-200TX-SA remote
   - Remove or bypass the forward switch
   - Connect Arduino Digital Pin 2 to the forward switch input point
   - Locate the backward switch on your HY-200TX-SA remote  
   - Remove or bypass the backward switch
   - Connect Arduino Digital Pin 3 to the backward switch input point

3. **Optional LED Indicator:**
   - The built-in LED on Pin 13 will show activity
   - External LED can be connected to Pin 13 with 220Ω resistor

## Software Setup

### 1. Upload Arduino Code:
   - Open `arduino_test_manual.ino` in Arduino IDE
   - Select your Arduino board and COM port (COM4)
   - Upload the sketch

### 2. Test with Python Script:
   - Run `python test_arduino_remote.py` for manual control
   - Run `python test_arduino_remote.py auto` for automatic testing

## Testing Instructions

### Manual Testing:
1. Open Arduino Serial Monitor (9600 baud)
2. Type commands:
   - `F` or `FORWARD` - Move forward
   - `B` or `BACKWARD` - Move backward  
   - `S` or `STOP` - Stop movement
   - `T` or `TEST` - Run test sequence
   - `H` or `HELP` - Show help

### Python Testing:
1. Run the Python test script
2. Use keyboard commands (f, b, s, t, h, q)
3. Watch Arduino responses in terminal

## Troubleshooting

### Common Issues:

1. **Arduino not detected:**
   - Check USB cable connection
   - Verify COM port in Device Manager
   - Try different USB port

2. **Commands not working:**
   - Check wiring connections
   - Verify HY-200TX-SA power LED is on
   - Test continuity of connections

3. **Remote car not responding:**
   - Check battery in remote car
   - Verify HY-200TX-SA is paired with car
   - Test original remote buttons work first

### Signal Testing:

- Use multimeter to check voltage on pins D2/D3
- Should be 0V normally, 5V when active
- LED on Pin 13 should blink during commands

## Expected Behavior:

1. **Forward Command:** Pin D2 goes HIGH for 200ms
2. **Backward Command:** Pin D3 goes HIGH for 200ms  
3. **Stop Command:** Both pins go LOW
4. **Status LED:** Blinks during signal transmission

## Next Steps:

Once manual testing works:
1. Test with the moving dustbin camera system
2. Verify object detection triggers correct movements
3. Fine-tune detection sensitivity and movement duration
