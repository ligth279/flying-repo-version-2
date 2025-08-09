# Configuration for Moving Dustbin System

# Arduino Communication Settings
ARDUINO_PORT = "COM4"  # Arduino Uno connected to COM4
ARDUINO_BAUD_RATE = 9600
ARDUINO_TIMEOUT = 1

# Camera Settings
CAMERA_INDEX = 0  # Default camera (usually 0 for built-in webcam)
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Object Detection Settings
MIN_CONTOUR_AREA = 500  # Minimum area for object detection
DETECTION_THRESHOLD = 30  # Sensitivity for motion detection
MOVEMENT_THRESHOLD = 50  # How far object must be from center to trigger movement

# Movement Settings
SIGNAL_DURATION = 0.5  # How long to send movement command (seconds)
STOP_DELAY = 2.0  # How long to wait before stopping after object detected

# Visual Settings
SHOW_DEBUG_WINDOWS = True  # Show additional debug windows
DISPLAY_ZONES = True  # Show detection zones on screen
