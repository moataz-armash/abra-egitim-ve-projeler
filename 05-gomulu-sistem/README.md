# Gömülü Sistem Projesi - STM32 ile Servo Motor Açı Kontrolü ve UART Analizi

**Simülasyon:** https://wokwi.com/projects/484047397990872065

STM32 NUCLEO-C031C6 kartı ile potansiyometre kullanılarak servo motorun açısı
kontrol edilir. Açı değeri I2C LCD'de derece cinsinden gösterilir. Program başında
UART üzerinden gönderilen "Program basladi" mesajı Logic Analyzer ile kaydedilip
çözümlenmiştir.

## Kullanılan bileşenler
| Bileşen | Görevi |
|---|---|
| STM32 NUCLEO-C031C6 | Mikrodenetleyici |
| Potansiyometre | Analog giriş (açı ayarı) |
| Servo motor | Çıkış, 0–180° |
| 20x4 I2C LCD | Açı değerinin gösterimi |
| Logic Analyzer | UART sinyalinin kaydı (VCD) |

## Pin bağlantıları
| Bileşen | Pin | Nucleo pini |
|---|---|---|
| Potansiyometre | VCC / SIG / GND | 3V3 / A0 / GND |
| Servo | PWM / V+ / GND | D9 / 5V / GND |
| LCD | SDA / SCL / VCC / GND | D14 / D15 / 5V / GND |
| Logic Analyzer | D0 / GND | TX/D1 / GND (ortak toprak) |

![Devre](devre.png)

## Çalışma mantığı
1. **Potansiyometre (ADC):** `analogRead(A0)` 0–3.3 V gerilimi 0–1023 arası sayıya çevirir.
2. **Açı hesabı:** `map(adc, 0, 1023, 0, 180)` ile değer 0–180° aralığına dönüştürülür.
3. **Servo (PWM):** `servo.write(aci)` açıya karşılık gelen PWM sinyalini üretir
   (yaklaşık 1–2 ms darbe genişliği, 20 ms periyot).
4. **LCD (I2C):** Açı yalnızca değiştiğinde ekrana yazılır, böylece ekran titremez.
   Derece işareti için `(char)223` kullanılmıştır.
5. **UART:** `setup()` içinde "Program basladi" mesajı bir kez gönderilir.
   UART TX, D1 pinine yönlendirilmiş ve Logic Analyzer'ın D0 kanalına bağlanmıştır.

![Çalışma](calisma.png)

## UART analizi
- Ayarlar: **9600 baud, 8 veri biti, parite yok, 1 stop biti (8N1)**
- Kayıt: `wokwi-logic.vcd`
- Çözümleme: Online Logic Analyzer, UART decoder, kanal D0

![UART sinyali](uart_sinyal.png)

**UART çerçevesi:**
| Bölüm | Seviye | Açıklama |
|---|---|---|
| Boşta (idle) | 1 (HIGH) | Hat veri yokken yüksek seviyede bekler |
| Start biti | 0 (LOW) | Hattın düşmesi yeni bir karakterin başladığını bildirir |
| 8 veri biti | 0 / 1 | Karakter, en düşük anlamlı bit (LSB) önce gönderilir |
| Stop biti | 1 (HIGH) | Hat tekrar yükselir, karakter biter |

**Örnek - "P" karakteri:** `0x50 = 01010000`, LSB önce gönderildiği için hatta
`0 0 0 0 1 0 1 0` sırasıyla görünür:

    boşta(1) → start(0) → 0 0 0 0 1 0 1 0 → stop(1)

**Zamanlama:**
- 1 bit süresi = 1 / 9600 ≈ 104 µs
- 1 karakter = 10 bit ≈ 1.04 ms
- Mesaj: 15 karakter + `\r\n` = 17 bayt ≈ 17.7 ms

## Karşılaşılan sorunlar
- **Flash belleği yetmedi:** STM32C031C6'nın 32 KB flash belleği, ayrı bir
  `HardwareSerial` nesnesiyle 160 bayt aştı. Kartta zaten bulunan `Serial` nesnesi
  `setRx(D0)` / `setTx(D1)` ile D0/D1 pinlerine yönlendirilerek sorun çözüldü.