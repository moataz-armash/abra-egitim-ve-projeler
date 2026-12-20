# Gömülü Sistem Projesi - İHA Batarya İzleme Sistemi

Simülasyon bağlantısı: https://wokwi.com/projects/483956773139697665

STM32 Nucleo-C031C6 üzerinde, bir İHA'nın 3S LiPo bataryasının gerilimini izleyen
ve duruma göre uyarı veren gömülü sistem. Batarya gerilimi potansiyometre ile
simüle edilmiştir.

## Kullanılan bileşenler
| Bileşen | Görevi |
|---|---|
| STM32 Nucleo-C031C6 | Mikrodenetleyici |
| Potansiyometre | Batarya gerilimi sensörü (analog giriş) |
| 20x4 I2C LCD | Gerilim, yüzde ve durum gösterimi |
| Yeşil / Sarı / Kırmızı LED + 1kΩ direnç | Durum göstergesi |
| Buzzer | Kritik seviye sesli uyarı |

## Bağlantı şeması
| Bileşen | Pin | Nucleo pini |
|---|---|---|
| Potansiyometre | VCC / SIG / GND | 3V3 / A0 / GND |
| Yeşil LED (direnç ile) | A / C | D9 (PWM) / GND |
| Sarı LED (direnç ile) | A / C | D4 / GND |
| Kırmızı LED (direnç ile) | A / C | D7 / GND |
| Buzzer | 2 / 1 | D6 (PWM) / GND |
| LCD | SDA / SCL | D14 (SDA) / D15 (SCL) |

![Devre](devre.png)

## Çalışma mantığı
1. **ADC:** `analogRead(A0)` potansiyometreden 0–1023 arası değer okur.
2. Bu değer 9.00 V – 12.60 V aralığına (3S LiPo boş–dolu) dönüştürülür ve yüzde hesaplanır.
3. Duruma göre çıkışlar kontrol edilir:

| Yüzde | Durum | Çıkış |
|---|---|---|
| > %50 | NORMAL | Yeşil LED, parlaklığı yüzdeye göre **PWM** ile ayarlanır |
| %20 – %50 | DUSUK | Sarı LED (dijital çıkış) |
| < %20 | KRITIK | Kırmızı LED + buzzer (**PWM** ile ses) |

4. **I2C:** Gerilim, yüzde ve durum LCD ekranda gösterilir.
5. Döngü her 200 ms'de tekrarlanır.

## Test sonuçları
| Pot konumu | Gerilim | Yüzde | Durum | Gözlem |
|---|---|---|---|---|
| En sonda | 12.60 V | %100 | NORMAL | Yeşil LED tam parlak |
| Ortanın üstü | ~11.3 V | ~%65 | NORMAL | Yeşil LED daha sönük |
| Ortanın altı | ~10.5 V | ~%40 | DUSUK | Sarı LED |
| En başta | 9.00 V | %0 | KRITIK | Kırmızı LED + buzzer |

(Ekran görüntüleri: test1.png – test4.png)

## Karşılaşılan sorunlar ve çözümleri
- **Sarı LED yanmadı:** LED ve bağlantılar yeniden kurulduğu hâlde çalışmadı. LED D4'e
  taşınınca çalıştı; sorunun D8 pininde olduğu tespit edildi.
- **Flash taşması:** STM32C031C6'nın 32 KB flash belleği yetmedi.
  - `float` yerine 100 ile çarpılmış tam sayı kullanıldı (1137 = 11.37 V), ondalık nokta
    sadece ekrana yazarken eklendi.
  - `String` yerine `const char*`, `tone()` yerine PWM (`analogWrite`) kullanıldı.
  - Seri port (UART) çıktısı test kodunda çalıştırıldı, ancak son sürümde bellek
    yetmediği için kapatıldı.