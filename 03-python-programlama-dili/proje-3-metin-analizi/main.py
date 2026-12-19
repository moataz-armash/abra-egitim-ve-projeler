
from pathlib import Path
import string
import time
import re

base_dir = Path(__file__).resolve().parent


while True:
  secim = input("1 - Dosyadan oku \n2 - Metni kendim gireceğim \nSeçiminiz: ").strip()

  if secim == "1":
    dosya_adi = input("Dosya adını giriniz: ").strip()
    try:
      file_path = base_dir / dosya_adi
      with open(file_path, "r", encoding="utf-8") as file:
        metin = file.read()
      break
    except FileNotFoundError:
      print(f"Hata: '{dosya_adi}' bulunamadı. Tekrar deneyin.\n")
    except UnicodeDecodeError:
      print(f"Hata: '{dosya_adi}' UTF-8 formatında değil. Tekrar deneyin.\n")
  elif secim == "2":
    metin = input("Metini giriniz: ")
    break
  else:
    print("Geçersiz seçim, 1 veya 2 giriniz.\n")
    

baslangic = time.perf_counter()
parcalar = metin.split()
kelimeler = []

for parca in parcalar:
  kelime = parca.strip(string.punctuation).lower()
  if kelime:
    kelimeler.append(kelime)

if not kelimeler:
    print("Hata: Metin boş veya hiç kelime içermiyor.")
    exit()

frekans = {}

for kelime in kelimeler:
  if kelime in frekans:
    frekans[kelime] +=1
  else:
    frekans[kelime] = 1
  

en_sik_kelime = max(frekans, key=frekans.get)

gecici = metin.replace("!",".").replace("?",".")
parcalar_cumle = gecici.split(".")

cumle_sayisi = 0
for parca in parcalar_cumle:
  if parca.strip():
    cumle_sayisi +=1

toplam_harf = 0
for kelime in kelimeler:
  toplam_harf += len(kelime)

ortalama_uzunluk = toplam_harf / len(kelimeler)
analiz_suresi = time.perf_counter() - baslangic

print("Toplam kelime:", len(kelimeler))
print("En sık kelime:", en_sik_kelime, frekans[en_sik_kelime])
print("Cümle sayısı:", cumle_sayisi)
print("Ortalama uzunluk:", round(ortalama_uzunluk, 2))
print("analiz suresi: ", analiz_suresi)

aranan = input("\nAranacak kelime: ")
aranan = aranan.strip().strip(string.punctuation).lower()

baslangic = time.perf_counter()
eslesme_sayisi = 0
for kelime in kelimeler:
  if kelime == aranan: 
    eslesme_sayisi +=1
arama_suresi = time.perf_counter() - baslangic

print(f"'{aranan}' kelimesi {eslesme_sayisi} kez geçiyor.")

yeni_kelime = None
degistirilen_sayi = 0
degistirme_suresi = 0

if eslesme_sayisi > 0:
  onay = input("Bu kelimeyi değiştirmek ister misiniz? (e/h): ").strip().lower()
  
  if onay == "e":
    yeni_kelime = input("Yeni kelime: ").strip()
    
    baslangic = time.perf_counter()
    yeni_metin, degistirilen_sayi = re.subn(rf"\b{re.escape(aranan)}\b", yeni_kelime,metin, flags=re.IGNORECASE)
    degistirme_suresi = time.perf_counter() - baslangic
    
    with open(base_dir  / "guncel_metin.txt","w", encoding="utf-8") as file:
      file.write(yeni_metin)
    
    print(f"{degistirilen_sayi} kelime değiştirildi. Yeni metin 'guncel_metin.txt' dosyasına kaydedildi.")

rapor = f"""===== METİN İŞLEM RAPORU =====

--- Metin Analizi ---
Toplam kelime sayısı   : {len(kelimeler)}
En sık kullanılan kelime: {en_sik_kelime} ({frekans[en_sik_kelime]} kez)
Cümle sayısı           : {cumle_sayisi}
Ortalama kelime uzunluğu: {round(ortalama_uzunluk, 2)}

--- Arama ---
Aranan kelime   : {aranan}
Eşleşme sayısı  : {eslesme_sayisi}

--- Değiştirme ---
Yeni kelime              : {yeni_kelime if yeni_kelime else "Değiştirme yapılmadı"}
Değiştirilen kelime sayısı: {degistirilen_sayi}

--- İşlem Süreleri (saniye) ---
Analiz      : {analiz_suresi:.8f}
Arama       : {arama_suresi:.8f}
Değiştirme  : {degistirme_suresi:.8f}
"""

with open(base_dir / "operation_report.txt", "w", encoding="utf-8") as file:
    file.write(rapor)

print("\nRapor 'operation_report.txt' dosyasına kaydedildi.")