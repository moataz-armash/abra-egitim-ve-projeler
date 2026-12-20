#include <Wire.h>
#include "LiquidCrystal_I2C.h"

LiquidCrystal_I2C lcd(0x27, 20, 4);

const int POT_PIN = A0;
const int YESIL   = 9;   // PWM
const int SARI    = 4;   // D8 simülasyonda çalışmadı, D4'e taşındı
const int KIRMIZI = 7;
const int BUZZER  = 6;   // PWM

// Gerilimler 100 ile çarpılmış tam sayı (1260 = 12.60 V)
const int MAKS_CV = 1260;   // 3S LiPo dolu
const int MIN_CV  = 900;    // 3S LiPo boş

void gerilimYaz(int cv) {
  // 1137 -> "11.37"
  lcd.print(cv / 100);
  lcd.print('.');
  if (cv % 100 < 10) lcd.print('0');
  lcd.print(cv % 100);
}

void setup() {
  //Serial.begin(115200);
  pinMode(YESIL, OUTPUT);
  pinMode(SARI, OUTPUT);
  pinMode(KIRMIZI, OUTPUT);
  pinMode(BUZZER, OUTPUT);

  lcd.init();
  lcd.backlight();
  lcd.setCursor(0, 0);
  lcd.print("IHA Batarya Izleme");
}

void loop() {
  // 1) Sensör okuma (ADC)
  int adc = analogRead(POT_PIN);

  // 2) Gerilim (x100) ve yüzde - sadece tam sayı
  int cv = MIN_CV + (long)adc * (MAKS_CV - MIN_CV) / 1023;
  int yuzde = (long)(cv - MIN_CV) * 100 / (MAKS_CV - MIN_CV);
  yuzde = constrain(yuzde, 0, 100);

  // 3) Tüm çıkışları kapat
  analogWrite(YESIL, 0);
  digitalWrite(SARI, LOW);
  digitalWrite(KIRMIZI, LOW);
  analogWrite(BUZZER, 0);

  // 4) Duruma göre çıkış kontrolü
  const char* durum;
  if (yuzde > 50) {
    durum = "NORMAL";
    analogWrite(YESIL, map(yuzde, 50, 100, 30, 255));   // PWM parlaklık
  } else if (yuzde >= 20) {
    durum = "DUSUK ";
    digitalWrite(SARI, HIGH);
  } else {
    durum = "KRITIK";
    digitalWrite(KIRMIZI, HIGH);
    analogWrite(BUZZER, 127);                            // PWM ile ses
  }

  // 5) LCD (I2C)
  lcd.setCursor(0, 1);
  lcd.print("Gerilim: ");
  gerilimYaz(cv);
  lcd.print(" V   ");

  lcd.setCursor(0, 2);
  lcd.print("Batarya: %");
  lcd.print(yuzde);
  lcd.print("   ");

  lcd.setCursor(0, 3);
  lcd.print("Durum  : ");
  lcd.print(durum);

  // 6) Seri port (UART)
  //Serial.print("ADC=");     Serial.print(adc);
 // Serial.print(" cV=");     Serial.print(cv);
  //Serial.print(" %=");      Serial.print(yuzde);
  //Serial.print(" Durum=");  Serial.println(durum);

  delay(200);
}