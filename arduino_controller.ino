/*
  Moving Dustbin Arduino Controller
  
  This code receives commands from the computer via serial communication
  and controls a remote car using the HY-200TX-SA transmitter module.
  
  Hardware Connections:
  - Arduino 5V -> HY-200TX-SA V+ (power)
  - Arduino GND -> HY-200TX-SA V- (ground)
  - Arduino D2 -> HY-200TX-SA Forward switch input point (replaces forward switch)
  - Arduino D3 -> HY-200TX-SA Backward switch input point (replaces backward switch)
  
  The Arduino digital pins D2 and D3 replace the physical switches on the remote control.
  When a pin goes HIGH, it simulates pressing the corresponding switch.
  
  Commands:
  - "FORWARD" - Move the car forward
  - "BACKWARD" - Move the car backward
  - "STOP" - Stop the car
*/

// Pin definitions for HY-200TX-SA transmitter
// Connected to the switch input points on HY-200TX-SA
const int FORWARD_PIN = 2;   // Digital pin 2 replaces forward switch
const int BACKWARD_PIN = 3;  // Digital pin 3 replaces backward switch
const int LED_PIN = 13;      // Built-in LED for status indication

// Timing parameters
const int SIGNAL_DURATION = 100;  // Duration to hold the signal (milliseconds)
const int REPEAT_DELAY = 50;      // Delay between repeated signals

String inputString = "";
boolean stringComplete = false;

void setup() {
  // Initialize serial communication
  Serial.begin(9600);
  
  // Set pins as outputs for controlling HY-200TX-SA
  pinMode(FORWARD_PIN, OUTPUT);
  pinMode(BACKWARD_PIN, OUTPUT);
  pinMode(LED_PIN, OUTPUT);
  
  // Initialize pins to LOW (no signal) - switches not pressed
  digitalWrite(FORWARD_PIN, LOW);
  digitalWrite(BACKWARD_PIN, LOW);
  digitalWrite(LED_PIN, LOW);
  
  Serial.println("Arduino Dustbin Controller Ready");
  Serial.println("HY-200TX-SA connected via D2(Forward) and D3(Backward)");
  Serial.println("Commands: FORWARD, BACKWARD, STOP");
  Serial.println("Waiting for commands...");
  
  // Reserve string buffer
  inputString.reserve(200);
}

void loop() {
  // Check for incoming serial data
  if (stringComplete) {
    processCommand(inputString);
    
    // Clear the string
    inputString = "";
    stringComplete = false;
  }
  
  // Small delay to prevent overwhelming the system
  delay(10);
}

void serialEvent() {
  while (Serial.available()) {
    char inChar = (char)Serial.read();
    
    if (inChar == '\n') {
      stringComplete = true;
    } else {
      inputString += inChar;
    }
  }
}

void processCommand(String command) {
  command.trim(); // Remove whitespace
  command.toUpperCase(); // Convert to uppercase for consistency
  
  Serial.print("Received command: ");
  Serial.println(command);
  
  if (command == "FORWARD" || command == "F") {
    activateForward();
    blinkLED(1);
    Serial.println("Moving forward");
  }
  else if (command == "BACKWARD" || command == "B") {
    activateBackward();
    blinkLED(2);
    Serial.println("Moving backward");
  }
  else if (command == "STOP" || command == "S") {
    stopMovement();
    blinkLED(3);
    Serial.println("Stopping");
  }
  else {
    Serial.println("Unknown command. Use: FORWARD, BACKWARD, or STOP");
  }
}

// Function to activate forward movement by simulating forward switch press
void activateForward() {
  // First ensure backward is not active
  digitalWrite(BACKWARD_PIN, LOW);
  delay(10); // Small delay for safety
  
  // Activate forward pin (simulate pressing forward switch)
  digitalWrite(FORWARD_PIN, HIGH);
  delay(SIGNAL_DURATION);
  
  Serial.println("Forward signal sent to HY-200TX-SA");
}

// Function to activate backward movement by simulating backward switch press
void activateBackward() {
  // First ensure forward is not active
  digitalWrite(FORWARD_PIN, LOW);
  delay(10); // Small delay for safety
  
  // Activate backward pin (simulate pressing backward switch)
  digitalWrite(BACKWARD_PIN, HIGH);
  delay(SIGNAL_DURATION);
  
  Serial.println("Backward signal sent to HY-200TX-SA");
}

// Function to stop movement by releasing both switches
void stopMovement() {
  // Release both switches (set both pins to LOW)
  digitalWrite(FORWARD_PIN, LOW);
  digitalWrite(BACKWARD_PIN, LOW);
  
  Serial.println("Stop signal sent to HY-200TX-SA");
}

// Function to blink the built-in LED for status indication
void blinkLED(int times) {
  for (int i = 0; i < times; i++) {
    digitalWrite(LED_PIN, HIGH);
    delay(100);
    digitalWrite(LED_PIN, LOW);
    delay(100);
  }
}

// Test function to verify the connection
void testSwitches() {
  Serial.println("Testing switch simulation...");
  
  Serial.println("Testing Forward switch...");
  activateForward();
  delay(1000);
  stopMovement();
  delay(500);
  
  Serial.println("Testing Backward switch...");
  activateBackward();
  delay(1000);
  stopMovement();
  delay(500);
  
  Serial.println("Test completed.");
}
