# Moving Dustbin - Smart Trash Can with Object Detection

An intelligent moving dustbin that uses computer vision to detect thrown objects and automatically moves to catch them using a remote-controlled car platform.

## System Overview

The system consists of three main components:

1. **Computer Vision Module**: Uses OpenCV to detect objects thrown in front of a camera
2. **Arduino Controller**: Receives commands from the computer and controls the remote car
3. **Remote Car Platform**: The physical moving platform that carries the dustbin

## Hardware Requirements

### Computer Side
- Computer with webcam (or USB camera)
- Python 3.7+ installed
- USB cable to connect to Arduino

### Electronics
- Arduino Uno
- HY-200TX-SA transmitter module
- Remote control car
- Jumper wires
- Breadboard (optional)

### Connections
```
HY-200TX-SA -> Arduino Uno
VCC         -> 5V
GND         -> GND
DATA        -> Digital Pin 2
```

## Software Setup

### 1. Install Python Dependencies
```bash
pip install opencv-python numpy pyserial imutils
```

### 2. Upload Arduino Code
1. Open `arduino_controller.ino` in Arduino IDE
2. Connect Arduino Uno to your computer
3. Select the correct board and COM port
4. Upload the code

### 3. Configure Settings
Edit `config.ini` to match your setup:
- Adjust COM port for Arduino
- Modify camera settings if needed
- Update remote control codes (see Remote Control Setup section)

## Remote Control Setup

The HY-200TX-SA transmitter needs to be programmed with your remote car's codes. You have two options:

### Option 1: Code Capture (Recommended)
1. Use an IR receiver or oscilloscope to capture your remote's signals
2. Update the codes in `arduino_controller.ino`:
   ```cpp
   const unsigned long FORWARD_CODE = 0x123456;   // Your forward code
   const unsigned long BACKWARD_CODE = 0x789ABC;  // Your backward code
   const unsigned long STOP_CODE = 0xDEF012;      // Your stop code
   ```

### Option 2: Learning Mode
Some HY-200TX-SA modules support learning mode. Check your module's documentation for specific instructions.

## Usage

### 1. Test the System
Run the test suite to verify everything is working:
```bash
python test_system.py
```

This will test:
- Camera functionality
- Motion detection
- Arduino communication

### 2. Run the Main System
```bash
python moving_dustbin.py
```

### Controls
- **Q**: Quit the application
- **S**: Send stop command to car
- **F**: Send forward command (manual)
- **B**: Send backward command (manual)

## How It Works

1. **Object Detection**: The camera continuously monitors for moving objects
2. **Direction Analysis**: When an object is detected, the system determines which direction it's moving
3. **Command Generation**: Based on object position, commands are sent to move the dustbin:
   - Object on left → Move backward
   - Object on right → Move forward
   - Object in center → Stop
4. **Arduino Communication**: Commands are sent via serial to the Arduino
5. **Remote Control**: Arduino transmits the appropriate signal to move the car

## Detection Zones

The camera view is divided into zones:
- **Green lines**: Detection boundaries (left/right zones)
- **Blue line**: Center reference line
- **Yellow contours**: Detected moving objects
- **Purple line**: Object movement tracking

## Troubleshooting

### Camera Issues
- Make sure no other applications are using the camera
- Try different camera indices (0, 1, 2) in the code
- Check camera permissions

### Arduino Connection Issues
- Verify the correct COM port in Device Manager
- Close Arduino IDE Serial Monitor before running Python script
- Check if Arduino code is uploaded correctly

### Detection Issues
- Adjust lighting conditions for better detection
- Modify `min_contour_area` in the code for sensitivity
- Ensure good contrast between objects and background

### Remote Control Issues
- Verify HY-200TX-SA connections
- Check if remote control codes are correct
- Test with a simple LED circuit first

## Customization

### Detection Sensitivity
Modify these parameters in `moving_dustbin.py`:
```python
self.min_contour_area = 1000  # Minimum object size
self.detection_sensitivity = 50  # Zone width
self.command_cooldown = 2.0  # Time between commands
```

### Camera Settings
Adjust in the `__init__` method:
```python
self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
```

## Safety Notes

- Test in a safe, open area
- Ensure the remote car has adequate stopping mechanisms
- Monitor the system during operation
- Have manual override capabilities ready

## Future Enhancements

- Add machine learning for better object classification
- Implement trajectory prediction
- Add multiple camera support
- Create a mobile app for remote monitoring
- Add voice feedback system

## License

This project is open source. Feel free to modify and improve!
