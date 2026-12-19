# Proje 4 - Türkçe Karakter Destekli Atbash Şifreleme

Bir metin dosyasını Atbash yöntemiyle şifreler, şifreli dosyayı tekrar çözer ve
her işlemin süresini `rapor.txt` dosyasına kaydeder.

## Çalıştırma
    python main.py

Dosya adı sorulur (örnek: `girdi.txt`). Çıktılar:
- `sifreli_metin.txt` - şifrelenmiş metin
- `cozulmus_metin.txt` - şifreli dosyadan çözülen metin
- `rapor.txt` - işlem türü, giriş/çıkış dosyaları ve süreler

## Atbash eşlemesi
Türk alfabesi (29 harf) ters sırasıyla eşlenir:

    abcçdefgğhıijklmnoöprsştuüvyz
    zyvüutşsrpöonmlkjiıhğgfedçcba

- `a ↔ z`, `b ↔ y`, `ç ↔ ü` ... Ortadaki `l` harfi kendisine eşlenir.
- Büyük ve küçük harfler ayrı tablolarla eşlenir, böylece harf yapısı korunur.
  (`.upper()` kullanılmadı çünkü Python `"i".upper()` için `"I"` döndürür, `"İ"` değil.)
- Alfabede olmayan karakterler (boşluk, noktalama, rakam, q/w/x) değişmez.
- Atbash kendi tersidir: aynı fonksiyon hem şifreler hem çözer.

## Doğrulama
Çözülen metin orijinal metinle karşılaştırılır ve sonuç rapora yazılır.

## Hata yönetimi
Dosya bulunamazsa veya UTF-8 değilse uyarı verilir ve dosya adı tekrar sorulur.