#include <Wire.h>
#include <Servo.h>
#include "LiquidCrystal_I2C.h"

LiquidCrystal_I2C lcd(0x27, 20, 4);
Servo servo;
//HardwareSerial uart(D0, D1);   // RX = D0, TX = D1 -> Logic Analyzer D0

const int POT_PIN   = A0;
const int SERVO_PIN = D9;

int sonAci = -1;

void setup() {
 Serial.setRx(D0);
  Serial.setTx(D1);                    // TX -> Logic Analyzer D0
  Serial.begin(9600);                  // 9600 baud, 8N1
  Serial.println("Program basladi");   // sadece bir kez

  servo.attach(SERVO_PIN);

  lcd.init();
  lcd.backlight();
  lcd.setCursor(0, 0);
  lcd.print("Servo Kontrol");
}

void loop() {
  int adc = analogRead(POT_PIN);        // 0 - 1023
  int aci = map(adc, 0, 1023, 0, 180);  // 0 - 180 derece

  servo.write(aci);

  if (aci != sonAci) {                  // sadece değişince ekranı güncelle
    lcd.setCursor(0, 1);
    lcd.print("Aci: ");
    lcd.print(aci);
    lcd.print((char)223);               // derece işareti
    lcd.print("   ");
    sonAci = aci;
  }

  delay(20);
}