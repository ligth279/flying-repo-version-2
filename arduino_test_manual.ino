/*
  Arduino IR Remote Control Test
  
  This test code allows manual control of the HY-200TX-SA transmitter
  using serial input commands. Perfect for testing the hardware setup.
  
  Hardware Connections:
  - Arduino 5V -> HY-200TX-SA V+ (power)
  - Arduino GND -> HY-200TX-SA V- (ground)  
  - Arduino D2 -> HY-200TX-SA Forward switch input point
  - Arduino D3 -> HY-200TX-SA Backward switch input point
  
  Commands:
  - Type 'F' or 'FORWARD' to move forward
  - Type 'B' or 'BACKWARD' to move backward
  - Type 'S' or 'STOP' to stop
  - Type 'T' or 'TEST' to run automatic test sequence
  - Type 'H' or 'HELP' to show commands
*/

// Pin definitions
const int FORWARD_PIN = 2;   // Digital pin 2 -> Forward switch on HY-200TX-SA
const int BACKWARD_PIN = 3;  // Digital pin 3 -> Backward switch on HY-200TX-SA
const int LED_PIN = 13;      // Built-in LED for status indication

// Timing settings
const int SIGNAL_DURATION = 200;  // How long to hold the signal (milliseconds)
const int TEST_DELAY = 1000;      // Delay between test commands

// Continuous mode variables
boolean continuousForward = false;
boolean continuousBackward = false;
unsigned long lastContinuousTime = 0;
const int CONTINUOUS_INTERVAL = 500;  // Send signal every 500ms in continuous mode

String inputString = "";
boolean stringComplete = false;

void setup() {
  // Initialize serial communication
  Serial.begin(9600);
  while (!Serial) {
    ; // Wait for serial port to connect (needed for Leonardo only)
  }
  
  // Set pins as outputs
  pinMode(FORWARD_PIN, OUTPUT);
  pinMode(BACKWARD_PIN, OUTPUT);
  pinMode(LED_PIN, OUTPUT);
  
  // Initialize all pins to LOW (switches not pressed)
  digitalWrite(FORWARD_PIN, LOW);
  digitalWrite(BACKWARD_PIN, LOW);
  digitalWrite(LED_PIN, LOW);
  
  // Print startup message
  Serial.println("========================================");
  Serial.println("Arduino IR Remote Control Test");
  Serial.println("========================================");
  Serial.println("Hardware Setup:");
  Serial.println("- D2 connected to Forward switch input");
  Serial.println("- D3 connected to Backward switch input");
  Serial.println("- 5V and GND connected to HY-200TX-SA");
  Serial.println("");
  Serial.println("Commands:");
  Serial.println("- F or FORWARD  : Move forward");
  Serial.println("- B or BACKWARD : Move backward");
  Serial.println("- S or STOP     : Stop movement");
  Serial.println("- CF or CONTINUOUS_FORWARD : Move forward endlessly");
  Serial.println("- CB or CONTINUOUS_BACKWARD : Move backward endlessly");
  Serial.println("- T or TEST     : Run test sequence");
  Serial.println("- H or HELP     : Show this help");
  Serial.println("========================================");
  Serial.println("Ready for commands...");
  
  // Reserve string buffer
  inputString.reserve(200);
  
  // Blink LED to show ready
  for(int i = 0; i < 3; i++) {
    digitalWrite(LED_PIN, HIGH);
    delay(200);
    digitalWrite(LED_PIN, LOW);
    delay(200);
  }
}

void loop() {
  // Check for completed command
  if (stringComplete) {
    processCommand(inputString);
    
    // Clear the string for next command
    inputString = "";
    stringComplete = false;
  }
  
  // Handle continuous movement modes
  if (continuousForward || continuousBackward) {
    unsigned long currentTime = millis();
    
    if (currentTime - lastContinuousTime >= CONTINUOUS_INTERVAL) {
      if (continuousForward) {
        digitalWrite(BACKWARD_PIN, LOW);  // Safety: turn off backward
        digitalWrite(FORWARD_PIN, HIGH);
        digitalWrite(LED_PIN, HIGH);
        Serial.println("Continuous forward signal sent...");
      } else if (continuousBackward) {
        digitalWrite(FORWARD_PIN, LOW);   // Safety: turn off forward
        digitalWrite(BACKWARD_PIN, HIGH);
        digitalWrite(LED_PIN, HIGH);
        Serial.println("Continuous backward signal sent...");
      }
      
      lastContinuousTime = currentTime;
    }
  }
  
  // Small delay to prevent overwhelming the system
  delay(10);
}

// Serial event handler - called automatically when data arrives
void serialEvent() {
  while (Serial.available()) {
    char inChar = (char)Serial.read();
    
    if (inChar == '\n' || inChar == '\r') {
      stringComplete = true;
    } else {
      inputString += inChar;
    }
  }
}

void processCommand(String command) {
  // Clean up the command
  command.trim();
  command.toUpperCase();
  
  Serial.print("Command received: ");
  Serial.println(command);
  
  // Process the command
  if (command == "F" || command == "FORWARD") {
    sendForward();
  }
  else if (command == "B" || command == "BACKWARD") {
    sendBackward();
  }
  else if (command == "CF" || command == "CONTINUOUS_FORWARD") {
    startContinuousForward();
  }
  else if (command == "CB" || command == "CONTINUOUS_BACKWARD") {
    startContinuousBackward();
  }
  else if (command == "S" || command == "STOP") {
    sendStop();
  }
  else if (command == "T" || command == "TEST") {
    runTestSequence();
  }
  else if (command == "H" || command == "HELP") {
    showHelp();
  }
  else if (command == "") {
    // Empty command, do nothing
  }
  else {
    Serial.println("Unknown command! Type 'H' for help.");
  }
  
  Serial.println("Ready for next command...");
}

void sendForward() {
  Serial.println(">>> SENDING FORWARD SIGNAL <<<");
  
  // Make sure backward is off first
  digitalWrite(BACKWARD_PIN, LOW);
  delay(10);
  
  // Send forward signal
  digitalWrite(FORWARD_PIN, HIGH);
  digitalWrite(LED_PIN, HIGH);
  
  Serial.print("Forward signal active for ");
  Serial.print(SIGNAL_DURATION);
  Serial.println(" ms");
  
  delay(SIGNAL_DURATION);
  
  // Turn off signal
  digitalWrite(FORWARD_PIN, LOW);
  digitalWrite(LED_PIN, LOW);
  
  Serial.println("Forward signal complete.");
}

void sendBackward() {
  Serial.println(">>> SENDING BACKWARD SIGNAL <<<");
  
  // Make sure forward is off first
  digitalWrite(FORWARD_PIN, LOW);
  delay(10);
  
  // Send backward signal
  digitalWrite(BACKWARD_PIN, HIGH);
  digitalWrite(LED_PIN, HIGH);
  
  Serial.print("Backward signal active for ");
  Serial.print(SIGNAL_DURATION);
  Serial.println(" ms");
  
  delay(SIGNAL_DURATION);
  
  // Turn off signal
  digitalWrite(BACKWARD_PIN, LOW);
  digitalWrite(LED_PIN, LOW);
  
  Serial.println("Backward signal complete.");
}

void sendStop() {
  Serial.println(">>> SENDING STOP SIGNAL <<<");
  
  // Stop continuous modes
  continuousForward = false;
  continuousBackward = false;
  
  // Turn off both signals
  digitalWrite(FORWARD_PIN, LOW);
  digitalWrite(BACKWARD_PIN, LOW);
  digitalWrite(LED_PIN, LOW);
  
  Serial.println("Stop signal sent (both pins LOW).");
  if (!continuousForward && !continuousBackward) {
    Serial.println("Continuous modes disabled.");
  }
}

void startContinuousForward() {
  Serial.println(">>> STARTING CONTINUOUS FORWARD MODE <<<");
  Serial.println("The car will move forward endlessly until you send STOP command");
  
  // Stop any existing continuous mode
  continuousBackward = false;
  
  // Start continuous forward
  continuousForward = true;
  lastContinuousTime = millis();
  
  Serial.println("Continuous forward mode ACTIVE");
  Serial.println("Send 'S' or 'STOP' to stop continuous movement");
}

void startContinuousBackward() {
  Serial.println(">>> STARTING CONTINUOUS BACKWARD MODE <<<");
  Serial.println("The car will move backward endlessly until you send STOP command");
  
  // Stop any existing continuous mode
  continuousForward = false;
  
  // Start continuous backward
  continuousBackward = true;
  lastContinuousTime = millis();
  
  Serial.println("Continuous backward mode ACTIVE");
  Serial.println("Send 'S' or 'STOP' to stop continuous movement");
}

void runTestSequence() {
  Serial.println("========================================");
  Serial.println("STARTING AUTOMATIC TEST SEQUENCE");
  Serial.println("========================================");
  
  Serial.println("Test 1: Forward command");
  sendForward();
  delay(TEST_DELAY);
  
  Serial.println("Test 2: Stop command");
  sendStop();
  delay(TEST_DELAY);
  
  Serial.println("Test 3: Backward command");
  sendBackward();
  delay(TEST_DELAY);
  
  Serial.println("Test 4: Stop command");
  sendStop();
  delay(TEST_DELAY);
  
  Serial.println("Test 5: Forward again");
  sendForward();
  delay(TEST_DELAY);
  
  Serial.println("Test 6: Final stop");
  sendStop();
  
  Serial.println("========================================");
  Serial.println("TEST SEQUENCE COMPLETED");
  Serial.println("========================================");
  
  // Blink LED to show test complete
  for(int i = 0; i < 5; i++) {
    digitalWrite(LED_PIN, HIGH);
    delay(100);
    digitalWrite(LED_PIN, LOW);
    delay(100);
  }
}

void showHelp() {
  Serial.println("========================================");
  Serial.println("AVAILABLE COMMANDS:");
  Serial.println("========================================");
  Serial.println("F or FORWARD  - Send forward signal");
  Serial.println("B or BACKWARD - Send backward signal");
  Serial.println("CF or CONTINUOUS_FORWARD  - Move forward endlessly");
  Serial.println("CB or CONTINUOUS_BACKWARD - Move backward endlessly");
  Serial.println("S or STOP     - Send stop signal / Stop continuous mode");
  Serial.println("T or TEST     - Run automatic test");
  Serial.println("H or HELP     - Show this help");
  Serial.println("========================================");
  Serial.println("Hardware Status:");
  Serial.print("Forward Pin (D2): ");
  Serial.println(digitalRead(FORWARD_PIN) ? "HIGH" : "LOW");
  Serial.print("Backward Pin (D3): ");
  Serial.println(digitalRead(BACKWARD_PIN) ? "HIGH" : "LOW");
  Serial.println("========================================");
}
