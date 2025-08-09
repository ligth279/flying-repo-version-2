# Wiring Diagram for Moving Dustbin Project

## Hardware Components
- Arduino Uno
- HY-200TX-SA 433MHz Transmitter Module
- Remote Control Car (433MHz receiver)
- Computer with Camera (for OpenCV)
- USB Cable (Arduino to Computer)

## Arduino Uno to HY-200TX-SA Connections

### Power Connections
```
Arduino Uno    →    HY-200TX-SA
5V             →    V+ (Power Supply Positive)
GND            →    V- (Power Supply Negative)
```

### Signal Connections (Switch Replacement)
```
Arduino Uno    →    HY-200TX-SA
Digital Pin 2  →    Forward Switch Input Point
Digital Pin 3  →    Backward Switch Input Point
```

## Detailed Connection Steps

### Step 1: Power Connections
1. Connect Arduino 5V pin to HY-200TX-SA V+ terminal
2. Connect Arduino GND pin to HY-200TX-SA V- terminal

### Step 2: Switch Replacement
1. **Locate the Forward Switch on HY-200TX-SA**
   - Find the switch that controls forward movement on the transmitter
   - Note the two connection points of this switch

2. **Connect Arduino D2 to Forward Switch**
   - Remove or bypass the original forward switch
   - Connect Arduino Digital Pin 2 to one side of the forward switch input
   - Connect the other side to ground (if needed) or leave as specified by your transmitter

3. **Connect Arduino D3 to Backward Switch**
   - Locate the backward switch on the transmitter
   - Remove or bypass the original backward switch
   - Connect Arduino Digital Pin 3 to one side of the backward switch input
   - Connect the other side to ground (if needed) or leave as specified by your transmitter

## Signal Logic
- **Arduino D2 HIGH** = Forward switch pressed = Car moves forward
- **Arduino D2 LOW** = Forward switch released
- **Arduino D3 HIGH** = Backward switch pressed = Car moves backward
- **Arduino D3 LOW** = Backward switch released
- **Both pins LOW** = Both switches released = Car stops

## Testing the Setup

### 1. Upload Arduino Code
Upload the `arduino_controller.ino` code to your Arduino Uno.

### 2. Test Switch Simulation
Open the Serial Monitor in Arduino IDE and send these commands:
- `FORWARD` or `F` - Should activate forward movement
- `BACKWARD` or `B` - Should activate backward movement
- `STOP` or `S` - Should stop all movement

### 3. Verify Car Movement
Make sure your remote control car is on and within range. The car should respond to the Arduino commands.

## Safety Notes
- Never connect both forward and backward pins HIGH simultaneously
- The Arduino code includes safety delays to prevent conflicts
- Always test with the car on a safe surface first
- Ensure proper power supply to avoid damage to components

## Troubleshooting

### Car Not Responding
1. Check power connections to HY-200TX-SA
2. Verify the switch input points are correctly identified
3. Test with original remote to ensure car is working
4. Check Arduino code upload and serial communication

### Arduino Not Receiving Commands
1. Verify USB connection between computer and Arduino
2. Check COM port in Python code matches Arduino port
3. Ensure baud rate is set to 9600 in both Arduino and Python code

### Intermittent Operation
1. Check all wire connections are secure
2. Ensure stable power supply
3. Verify distance between transmitter and car receiver
