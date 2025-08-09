import cv2
import numpy as np
import serial
import time
import threading
from collections import deque
import config

class MovingDustbin:
    def __init__(self, arduino_port=None, baud_rate=None):
        """
        Initialize the Moving Dustbin system
        
        Args:
            arduino_port (str): COM port for Arduino connection (defaults to config)
            baud_rate (int): Baud rate for serial communication (defaults to config)
        """
        self.arduino = None
        self.arduino_port = arduino_port or config.ARDUINO_PORT
        self.baud_rate = baud_rate or config.ARDUINO_BAUD_RATE
        
        # Camera setup
        self.cap = cv2.VideoCapture(config.CAMERA_INDEX)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.FRAME_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)
        
        # Motion detection parameters
        self.background_subtractor = cv2.createBackgroundSubtractorMOG2(detectShadows=True)
        self.min_contour_area = config.MIN_CONTOUR_AREA
        self.max_contour_area = 10000 # Maximum area to filter out large movements
        
        # Detection zones for dustbin movement
        self.frame_width = config.FRAME_WIDTH
        self.frame_height = config.FRAME_HEIGHT
        self.center_x = self.frame_width // 2
        self.detection_threshold = config.MOVEMENT_THRESHOLD
        
        # Object tracking for thrown items
        self.object_positions = deque(maxlen=15)  # Track last 15 positions
        self.last_command_time = 0
        self.command_cooldown = 1.5  # Seconds between commands
        self.movement_duration = config.SIGNAL_DURATION
        
        # Detection state
        self.object_detected = False
        self.object_center = None
        
        # Initialize Arduino connection
        self.connect_arduino()
        
    def connect_arduino(self):
        """Establish connection with Arduino"""
        try:
            self.arduino = serial.Serial(self.arduino_port, self.baud_rate, timeout=1)
            time.sleep(2)  # Wait for Arduino to initialize
            print(f"Connected to Arduino on {self.arduino_port}")
        except serial.SerialException as e:
            print(f"Failed to connect to Arduino: {e}")
            print("Continuing without Arduino connection...")
    
    def send_command(self, command):
        """
        Send command to Arduino
        
        Args:
            command (str): Command to send ('FORWARD', 'BACKWARD', 'STOP')
        """
        current_time = time.time()
        if current_time - self.last_command_time < self.command_cooldown:
            return
            
        if self.arduino and self.arduino.is_open:
            try:
                self.arduino.write(f"{command}\n".encode())
                print(f"Sent command to Arduino: {command}")
                self.last_command_time = current_time
            except serial.SerialException as e:
                print(f"Error sending command: {e}")
        else:
            print(f"Arduino not connected. Would send: {command}")
    
    def detect_thrown_object(self, contours):
        """
        Detect and track thrown objects to determine dustbin movement
        
        Args:
            contours: Detected contours from motion detection
            
        Returns:
            str: Direction command ('FORWARD', 'BACKWARD', 'STOP')
        """
        if not contours:
            self.object_detected = False
            self.object_center = None
            return 'STOP'
        
        # Filter contours by area to find potential thrown objects
        valid_contours = []
        for contour in contours:
            area = cv2.contourArea(contour)
            if self.min_contour_area < area < self.max_contour_area:
                valid_contours.append(contour)
        
        if not valid_contours:
            self.object_detected = False
            return 'STOP'
        
        # Find the largest valid contour (most likely the thrown object)
        largest_contour = max(valid_contours, key=cv2.contourArea)
        
        # Get the center of the object
        M = cv2.moments(largest_contour)
        if M["m00"] != 0:
            cx = int(M["m10"] / M["m00"])
            cy = int(M["m01"] / M["m00"])
            
            self.object_detected = True
            self.object_center = (cx, cy)
            
            # Add position to tracking history
            self.object_positions.append((cx, cy, time.time()))
            
            # Determine movement direction based on object position
            # The dustbin should move to position itself under the falling object
            offset_from_center = cx - self.center_x
            
            if abs(offset_from_center) < self.detection_threshold:
                return 'STOP'  # Object is already aligned with dustbin
            elif offset_from_center < -self.detection_threshold:
                return 'BACKWARD'  # Object is to the left, move dustbin left (backward)
            elif offset_from_center > self.detection_threshold:
                return 'FORWARD'   # Object is to the right, move dustbin right (forward)
        
        return 'STOP'
    
    def process_frame(self, frame):
        """
        Process a single frame for object detection
        
        Args:
            frame: Input frame from camera
            
        Returns:
            tuple: (processed_frame, command)
        """
        # Apply background subtraction
        fg_mask = self.background_subtractor.apply(frame)
        
        # Remove noise and improve detection
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        fg_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_CLOSE, kernel)
        fg_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_OPEN, kernel)
        
        # Find contours
        contours, _ = cv2.findContours(fg_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Draw detection zones and center line
        # Center line (where dustbin should aim to catch objects)
        cv2.line(frame, (self.center_x, 0), (self.center_x, self.frame_height), (0, 255, 0), 2)
        
        # Detection threshold zones
        left_boundary = self.center_x - self.detection_threshold
        right_boundary = self.center_x + self.detection_threshold
        cv2.line(frame, (left_boundary, 0), (left_boundary, self.frame_height), (255, 255, 0), 1)
        cv2.line(frame, (right_boundary, 0), (right_boundary, self.frame_height), (255, 255, 0), 1)
        
        # Draw center zone rectangle
        cv2.rectangle(frame, (left_boundary, 0), (right_boundary, self.frame_height), (0, 255, 0), 1)
        
        # Detect thrown objects and get movement command
        command = self.detect_thrown_object(contours)
        
        # Draw valid contours and object center
        valid_contours = []
        for contour in contours:
            area = cv2.contourArea(contour)
            if self.min_contour_area < area < self.max_contour_area:
                valid_contours.append(contour)
                cv2.drawContours(frame, [contour], -1, (0, 255, 255), 2)
                
                # Draw bounding box
                x, y, w, h = cv2.boundingRect(contour)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        
        # Draw object center if detected
        if self.object_detected and self.object_center:
            cv2.circle(frame, self.object_center, 5, (0, 0, 255), -1)
            cv2.putText(frame, f"Object: ({self.object_center[0]}, {self.object_center[1]})", 
                       (self.object_center[0] + 10, self.object_center[1] - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
        
        # Draw status information
        status_text = f"Command: {command} | Objects: {len(valid_contours)}"
        cv2.putText(frame, status_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Draw detection zone label
        cv2.putText(frame, "DUSTBIN TARGET ZONE", (left_boundary, self.frame_height - 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        
        # Draw object tracking path
        if len(self.object_positions) > 1:
            for i in range(1, len(self.object_positions)):
                if len(self.object_positions[i-1]) >= 2 and len(self.object_positions[i]) >= 2:
                    pt1 = (self.object_positions[i-1][0], self.object_positions[i-1][1])
                    pt2 = (self.object_positions[i][0], self.object_positions[i][1])
                    cv2.line(frame, pt1, pt2, (255, 0, 255), 2)
        
        return frame, command
    
    def run(self):
        """Main loop for the moving dustbin system"""
        print("Starting Moving Dustbin System...")
        print("Press 'q' to quit, 's' to stop the car")
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                print("Failed to read from camera")
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Process frame
            processed_frame, command = self.process_frame(frame)
            
            # Send command to Arduino
            if command != 'STOP':
                self.send_command(command)
            
            # Display frame
            cv2.imshow('Moving Dustbin - Object Detection', processed_frame)
            
            # Handle keyboard input
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('s'):
                self.send_command('STOP')
            elif key == ord('f'):
                self.send_command('FORWARD')
            elif key == ord('b'):
                self.send_command('BACKWARD')
        
        self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        print("Cleaning up...")
        if self.arduino and self.arduino.is_open:
            self.send_command('STOP')
            self.arduino.close()
        self.cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    # Create and run the moving dustbin system
    # Adjust the COM port as needed (COM3, COM4, etc.)
    dustbin = MovingDustbin(arduino_port='COM3')
    try:
        dustbin.run()
    except KeyboardInterrupt:
        print("\nSystem interrupted by user")
        dustbin.cleanup()
