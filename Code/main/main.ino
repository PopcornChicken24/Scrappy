#include <Wire.h>
#include <Servo.h>
#include <LiquidCrystal.h>

// LCD
LiquidCrystal lcd(2, 3, 4, 5, 6, 7);

// Servos
Servo servo1;
Servo servo2;

// I2C
String detectedItem = "";
bool newItem = false;

// Timing
unsigned long lastMoveTime = 0;
const unsigned long cooldown = 5000;

// Receive I2C data
void receiveEvent(int bytes) {
  detectedItem = "";

  while (Wire.available()) {
    char c = Wire.read();
    detectedItem += c;
  }

  newItem = true;
}

void setup() {
  servo1.attach(9);
  servo2.attach(10);

  // Starting position (opposite)
  servo1.write(0);
  servo2.write(90);

  lcd.begin(16, 2);

  lcd.setCursor(0, 0);
  lcd.print("Trash Sorter");

  lcd.setCursor(0, 1);
  lcd.print("Waiting...");

  Wire.begin(8);
  Wire.onReceive(receiveEvent);

  Serial.begin(9600);
}

void loop() {

  // 5 second cooldown
  if (millis() - lastMoveTime < cooldown) {
    return;
  }

  if (newItem) {

    lcd.clear();
    lcd.setCursor(0, 0);
    lcd.print("Detected:");

    lcd.setCursor(0, 1);
    lcd.print(detectedItem);

    // SODA CAN
    if (detectedItem == "Soda Can") {

      servo1.write(90);
      servo2.write(0);
    }

    // WATER BOTTLE
    else if (detectedItem == "Water Bottle") {

      servo1.write(0);
      servo2.write(90);
    }

    // OTHER
    else {

      servo1.write(45);
      servo2.write(45);
    }

    delay(2000);

    // Return to idle position
    servo1.write(0);
    servo2.write(90);

    lcd.clear();
    lcd.setCursor(0, 0);
    lcd.print("Waiting...");

    newItem = false;
    lastMoveTime = millis();
  }
}