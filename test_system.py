
import cv2
import serial
import time
import sys

def test_camera():
    """Test if the camera is working properly"""
    print("Testing camera...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open camera")
        return False
    
    print("Camera opened successfully. Press 'q' to close test window.")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame")
            break
        
        frame = cv2.flip(frame, 1)
        cv2.putText(frame, "Camera Test - Press 'q' to quit", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.imshow('Camera Test', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    print("Camera test completed.")
    return True

def test_arduino_connection(port='COM3', baud_rate=9600):
    """Test Arduino connection and communication"""
    print(f"Testing Arduino connection on {port}...")
    
    try:
        arduino = serial.Serial(port, baud_rate, timeout=2)
        time.sleep(2)  # Wait for Arduino to initialize
        
        print("Arduino connected successfully!")
        
        # Send test commands
        test_commands = ['FORWARD', 'STOP', 'BACKWARD', 'STOP']
        
        for command in test_commands:
            print(f"Sending: {command}")
            arduino.write(f"{command}\n".encode())
            time.sleep(1)
            
            # Read response if available
            if arduino.in_waiting > 0:
                response = arduino.readline().decode().strip()
                print(f"Arduino response: {response}")
        
        arduino.close()
        print("Arduino test completed successfully.")
        return True
        
    except serial.SerialException as e:
        print(f"Arduino connection failed: {e}")
        print("Make sure:")
        print("1. Arduino is connected to the correct COM port")
        print("2. Arduino IDE is not using the serial monitor")
        print("3. The correct Arduino code is uploaded")
        return False

def test_motion_detection():
    """Test motion detection without Arduino"""
    print("Testing motion detection...")
    print("Move objects in front of the camera to test detection.")
    print("Press 'q' to quit test.")
    
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open camera")
        return False
    
    # Initialize background subtractor
    bg_subtractor = cv2.createBackgroundSubtractorMOG2(detectShadows=True)
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        frame = cv2.flip(frame, 1)
        
        # Apply background subtraction
        fg_mask = bg_subtractor.apply(frame)
        
        # Find contours
        contours, _ = cv2.findContours(fg_mask, cv2.CV_RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Filter by area
        valid_contours = [c for c in contours if cv2.contourArea(c) > 1000]
        
        # Draw contours
        if valid_contours:
            cv2.drawContours(frame, valid_contours, -1, (0, 255, 0), 2)
            cv2.putText(frame, f"Objects detected: {len(valid_contours)}", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Draw detection zones
        center_x = frame.shape[1] // 2
        cv2.line(frame, (center_x - 50, 0), (center_x - 50, frame.shape[0]), (255, 0, 0), 2)
        cv2.line(frame, (center_x + 50, 0), (center_x + 50, frame.shape[0]), (255, 0, 0), 2)
        
        cv2.imshow('Motion Detection Test', frame)
        cv2.imshow('Foreground Mask', fg_mask)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    print("Motion detection test completed.")
    return True

def main():
    """Run all tests"""
    print("Moving Dustbin System Test Suite")
    print("=" * 40)
    
    tests = [
        ("Camera", test_camera),
        ("Motion Detection", test_motion_detection),
        ("Arduino Connection", lambda: test_arduino_connection('COM3'))
    ]
    
    for test_name, test_func in tests:
        print(f"\n--- {test_name} Test ---")
        input(f"Press Enter to start {test_name} test...")
        
        try:
            result = test_func()
            status = "PASSED" if result else "FAILED"
            print(f"{test_name} test: {status}")
        except Exception as e:
            print(f"{test_name} test FAILED with error: {e}")
        
        print("-" * 30)
    
    print("\nAll tests completed!")
    print("\nNext steps:")
    print("1. If camera test failed, check camera connection")
    print("2. If Arduino test failed, check COM port and upload Arduino code")
    print("3. If motion detection works, you're ready to run the main system")
    print("4. Run: python moving_dustbin.py")

if __name__ == "__main__":
    main()
