from pathlib import Path
import time



KUCUK = "abcçdefgğhıijklmnoöprsştuüvyz"
BUYUK = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"

tablo = {}
for i in range(len(KUCUK)):
  tablo[KUCUK[i]] = KUCUK[-1 - i]
  tablo[BUYUK[i]] = BUYUK[-1 - i]
  
  
def atbash(metin):
  sonuc = ""
  for harf in metin:
    if harf in tablo:
      sonuc += tablo[harf]
    else:
      sonuc += harf
  return sonuc


base_dir = Path(__file__).resolve().parent

# 1) Dosyadan okuma
while True:
  dosya_adi = input("Şifrelenecek dosyanın adı: ").strip()
  try:
    with open(base_dir / dosya_adi, "r",encoding="utf-8") as file:
      orijinal = file.read()
    break
  except FileNotFoundError:
    print(f"Hata: '{dosya_adi} bulunamadı.\n")
  except UnicodeDecodeError:
    print(f"Hata: '{dosya_adi}' UTF-8 formatında değil.\n")
    
# 2) Şifreleme
baslangic = time.perf_counter()
sifreli = atbash(orijinal)
sifreleme_suresi = time.perf_counter() - baslangic

with open(base_dir / "sifreli_metin.txt", "w", encoding="utf-8") as file:
  file.write(sifreli)

# 3) Şifre çözme (şifreli dosyadan okuyarak)
with open(base_dir / "sifreli_metin.txt", "r",encoding="utf-8") as file:
  okunan_sifreli = file.read()
  
baslangic = time.perf_counter()
cozulmus = atbash(okunan_sifreli)
cozme_suresi = time.perf_counter() - baslangic

with open(base_dir / "cozulmus_metin.txt", "w",encoding="utf-8") as file:
  file.write(cozulmus)
  
# 4) Kontrol
dogru_mu = orijinal == cozulmus

print("Şifreli metin:\n", sifreli)
print("\nÇözülmüş metin:\n", cozulmus)
print("\nOrijinal metinle aynı mı?", dogru_mu)


rapor = f"""===== ATBASH İŞLEM RAPORU =====

[1] İşlem türü : Şifreleme
    Giriş dosyası : {dosya_adi}
    Çıkış dosyası : sifreli_metin.txt
    Süre (saniye) : {sifreleme_suresi:.8f}

[2] İşlem türü : Şifre çözme
    Giriş dosyası : sifreli_metin.txt
    Çıkış dosyası : cozulmus_metin.txt
    Süre (saniye) : {cozme_suresi:.8f}

Karakter sayısı             : {len(orijinal)}
Çözülen metin orijinalle aynı: {"Evet" if dogru_mu else "Hayır"}
"""

with open(base_dir / "rapor.txt", "w", encoding="utf-8") as file:
    file.write(rapor)

print("\nRapor 'rapor.txt' dosyasına kaydedildi.")