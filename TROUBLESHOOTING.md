# Troubleshooting Arduino Test Issues

## Problem: Arduino not responding to commands

### Possible Causes & Solutions:

### 1. **Arduino Code Not Uploaded**
- **Check**: Is the correct sketch uploaded to the Arduino?
- **Solution**: 
  1. Open Arduino IDE
  2. Open `arduino_simple_test.ino` (start with this simple version)
  3. Select Board: "Arduino Uno"
  4. Select Port: "COM4"
  5. Click Upload
  6. Wait for "Done uploading" message

### 2. **Wrong COM Port**
- **Check**: Run `python find_arduino.py` to verify correct port
- **Solution**: Update the COM port in your test scripts if different

### 3. **Serial Monitor Interference**
- **Problem**: Arduino IDE Serial Monitor blocks other programs
- **Solution**: Close Arduino IDE Serial Monitor before running Python scripts

### 4. **Baud Rate Mismatch**
- **Check**: Arduino code uses 9600 baud, Python script uses 9600 baud
- **Solution**: Ensure both match

### 5. **Arduino Reset on Connection**
- **Problem**: Arduino resets when Python connects
- **Solution**: Add longer delay (3+ seconds) after opening serial connection

### 6. **Buffer Issues**
- **Problem**: Old data in serial buffer
- **Solution**: Clear buffer before sending commands

## Testing Steps:

### Step 1: Basic Connection Test
```bash
python simple_arduino_test.py
```

### Step 2: Upload Simple Arduino Code
1. Upload `arduino_simple_test.ino`
2. Test with Arduino IDE Serial Monitor first
3. Type commands: F, B, S, H, TEST

### Step 3: Test with Python
```bash
python test_simple_arduino.py
```

### Step 4: Manual Serial Test
```bash
python test_arduino_remote.py
```

## Quick Arduino IDE Test:

1. Upload `arduino_simple_test.ino`
2. Open Serial Monitor (9600 baud)
3. You should see: "Arduino Simple Test Ready"
4. Type `H` and press Enter
5. Should show help commands
6. Type `F` - should see "Forward command" and "Forward complete"

## Hardware Check:

1. **Power LED**: Arduino power LED should be on
2. **Pin 13 LED**: Should blink 3 times on startup
3. **USB Connection**: Try different USB cable/port
4. **Driver**: Ensure CH340 driver is installed for your Arduino

## Common Error Messages:

- **"Could not open port"**: Wrong COM port or port in use
- **"No response"**: Arduino code not uploaded or wrong baud rate
- **"Permission denied"**: Close other programs using the port
- **"Device not found"**: Check USB connection and drivers

## If Nothing Works:

1. Try a completely fresh Arduino sketch:
   ```cpp
   void setup() {
     Serial.begin(9600);
     Serial.println("Hello from Arduino!");
   }
   
   void loop() {
     if (Serial.available()) {
       String msg = Serial.readString();
       Serial.print("You sent: ");
       Serial.println(msg);
     }
   }
   ```

2. Test with Arduino IDE Serial Monitor first
3. Then test with Python scripts
