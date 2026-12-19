# Proje 3 - Metin Analizi, Kelime Arama ve Değiştirme

Bir metni dosyadan okur veya kullanıcıdan alır; metni analiz eder, bir kelimeyi
arar, kullanıcı onay verirse kelimeyi değiştirir ve tüm sonuçları
`operation_report.txt` dosyasına yazar.

## Çalıştırma
    python main.py

1. Metin kaynağı seçilir (1: dosya, 2: elle giriş). Örnek dosya: `ornek_metin.txt`
2. Analiz sonuçları ekrana yazılır.
3. Aranacak kelime girilir.
4. Eşleşme varsa değiştirme için onay istenir (e/h).
5. Güncel metin `guncel_metin.txt`, rapor `operation_report.txt` dosyasına kaydedilir.

## Kullanılan kurallar

**Kelime:** Metin boşluk ve satır sonlarından bölünür. Her parçanın başındaki ve
sonundaki noktalama işaretleri (`string.punctuation`) silinir ve küçük harfe
çevrilir. Yalnızca noktalama işaretinden oluşan parçalar kelime sayılmaz.
Örnek: `"Python,"` → `python`

**Cümle:** `.`, `!` veya `?` ile biten her bölüm bir cümle sayılır. Boş bölümler
sayılmaz.

**Ortalama kelime uzunluğu:** Temizlenmiş kelimelerin harf sayıları toplamı /
kelime sayısı.

**Arama:** Büyük-küçük harf duyarsızdır ve yalnızca tam kelime eşleşmeleri sayılır.
"bir" araması "birlikte" kelimesini saymaz.

**Değiştirme:** `re.subn` ile `\b` kelime sınırları kullanılarak yalnızca tam
kelimeler değiştirilir. Büyük-küçük harf duyarsızdır; kelimenin yanındaki
noktalama işaretleri korunur.

## Süre ölçümü
Analiz, arama ve değiştirme işlemleri `time.perf_counter()` ile ayrı ayrı ölçülür.
Kullanıcı girişi (input) ölçüme dahil edilmez.

## Örnek sonuç (ornek_metin.txt)
| Ölçüm | Değer |
|---|---|
| Toplam kelime | 43 |
| En sık kelime | python (4 kez) |
| Cümle sayısı | 6 |
| Ortalama kelime uzunluğu | 5.67 |

## Hata yönetimi
- Dosya bulunamazsa veya UTF-8 değilse uyarı verilir ve tekrar sorulur.
- Geçersiz seçimde tekrar sorulur.
- Boş metinde program anlaşılır bir mesajla sonlanır.
- Eşleşme yoksa değiştirme adımı atlanır, rapor yine oluşturulur.