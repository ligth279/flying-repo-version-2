/*
  Simple Arduino Test for HY-200TX-SA
  Basic test to verify serial communication and pin control
*/

// Pin definitions
const int FORWARD_PIN = 2;
const int BACKWARD_PIN = 3;
const int LED_PIN = 13;

void setup() {
  // Initialize serial
  Serial.begin(9600);
  
  // Set pins as outputs
  pinMode(FORWARD_PIN, OUTPUT);
  pinMode(BACKWARD_PIN, OUTPUT);
  pinMode(LED_PIN, OUTPUT);
  
  // Initialize pins to LOW
  digitalWrite(FORWARD_PIN, LOW);
  digitalWrite(BACKWARD_PIN, LOW);
  digitalWrite(LED_PIN, LOW);
  
  // Send startup message
  Serial.println("Arduino Simple Test Ready");
  Serial.println("Commands: F=Forward, B=Backward, S=Stop, H=Help");
  
  // Blink LED to show ready
  for(int i = 0; i < 3; i++) {
    digitalWrite(LED_PIN, HIGH);
    delay(200);
    digitalWrite(LED_PIN, LOW);
    delay(200);
  }
  
  Serial.println("Ready for commands...");
}

void loop() {
  // Check for serial input
  if (Serial.available() > 0) {
    String command = Serial.readStringUntil('\n');
    command.trim();
    command.toUpperCase();
    
    Serial.print("Received: ");
    Serial.println(command);
    
    if (command == "F" || command == "FORWARD") {
      Serial.println("Forward command");
      digitalWrite(BACKWARD_PIN, LOW);
      digitalWrite(FORWARD_PIN, HIGH);
      digitalWrite(LED_PIN, HIGH);
      delay(500);
      digitalWrite(FORWARD_PIN, LOW);
      digitalWrite(LED_PIN, LOW);
      Serial.println("Forward complete");
    }
    else if (command == "B" || command == "BACKWARD") {
      Serial.println("Backward command");
      digitalWrite(FORWARD_PIN, LOW);
      digitalWrite(BACKWARD_PIN, HIGH);
      digitalWrite(LED_PIN, HIGH);
      delay(500);
      digitalWrite(BACKWARD_PIN, LOW);
      digitalWrite(LED_PIN, LOW);
      Serial.println("Backward complete");
    }
    else if (command == "S" || command == "STOP") {
      Serial.println("Stop command");
      digitalWrite(FORWARD_PIN, LOW);
      digitalWrite(BACKWARD_PIN, LOW);
      digitalWrite(LED_PIN, LOW);
      Serial.println("Stopped");
    }
    else if (command == "H" || command == "HELP") {
      Serial.println("Available commands:");
      Serial.println("F or FORWARD - Move forward");
      Serial.println("B or BACKWARD - Move backward");
      Serial.println("S or STOP - Stop movement");
      Serial.println("H or HELP - Show this help");
    }
    else if (command == "TEST") {
      Serial.println("Running test sequence...");
      
      Serial.println("Testing Forward...");
      digitalWrite(FORWARD_PIN, HIGH);
      digitalWrite(LED_PIN, HIGH);
      delay(1000);
      digitalWrite(FORWARD_PIN, LOW);
      digitalWrite(LED_PIN, LOW);
      delay(500);
      
      Serial.println("Testing Backward...");
      digitalWrite(BACKWARD_PIN, HIGH);
      digitalWrite(LED_PIN, HIGH);
      delay(1000);
      digitalWrite(BACKWARD_PIN, LOW);
      digitalWrite(LED_PIN, LOW);
      delay(500);
      
      Serial.println("Test sequence complete");
    }
    else {
      Serial.println("Unknown command. Send H for help.");
    }
    
    Serial.println("Ready for next command...");
  }
  
  delay(50);  // Small delay
}
