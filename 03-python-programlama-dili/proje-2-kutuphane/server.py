import zmq 
import json 
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
VERI_DOSYASI = BASE_DIR / "ornek.json"

def veri_oku():
    with open(VERI_DOSYASI, "r", encoding="utf-8") as file:
        data = json.load(file)
        return data

def veri_kaydet(veri):
    with open(VERI_DOSYASI, "w", encoding="utf-8") as file:
        json.dump(veri, file, indent=4, ensure_ascii=False)



context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:5555")
print("Sunucu 5555 portunda dinliyor...")

while True:
    istek = socket.recv_json()
    print("Gelen istek:",istek)
    
    try:

        veri = veri_oku()

        if istek["islem"] == "listele":
            cevap = {"basarili": True, "mesaj": "Kitaplar listelendi", "veri": veri["kitaplar"]}

        elif istek["islem"] == "ara":
            kelime = istek["kelime"].lower()
            sonuclar = []

            for kitap in veri["kitaplar"]:
                if kelime in  kitap["kitap_adi"].lower() or kelime in kitap["yazar"].lower():
                    sonuclar.append(kitap)
            
            cevap = {"basarili": True, "mesaj": f"{len(sonuclar)} kitap bulundu", "veri": sonuclar}
        
        elif istek["islem"] == "ekle":
            isbn_var_mi = False
            for kitap in veri["kitaplar"]:
                if kitap["ISBN"] == istek["ISBN"]:
                    isbn_var_mi = True
            
            if isbn_var_mi:
                cevap = {"basarili": False, "mesaj": "Bu ISBN ile kayıtlı bir kitap zaten var"}
            elif istek["adet"] < 1:
                cevap = {"basarili": False, "mesaj": "Adet en az 1 olmalıdır"}
            else:
                yeni_kitap = {
                    "kitap_adi": istek["kitap_adi"],
                    "yazar": istek["yazar"],
                    "ISBN": istek["ISBN"],
                    "toplam_kopya": istek["adet"],
                    "mevcut_kopya": istek["adet"]
                }
                veri["kitaplar"].append(yeni_kitap)
                veri_kaydet(veri)
                cevap = {"basarili": True, "mesaj": "Kitap eklendi"}

        elif istek["islem"] == "odunc_al":
            bulunan_kitap = None
            for kitap in veri["kitaplar"]:
                if kitap["ISBN"] == istek["ISBN"]:
                    bulunan_kitap = kitap
                    break
            
            zaten_odunc = False
            for odunc in veri["oduncler"]:
                if odunc["ISBN"] == istek["ISBN"] and odunc["kullanici"] == istek["kullanici"]:
                    zaten_odunc = True
            
            if bulunan_kitap is None:
                cevap = {"basarili": False, "mesaj": "Kitap bulunamadı"}
            elif bulunan_kitap["mevcut_kopya"] == 0:
                cevap = {"basarili": False, "mesaj": "Mevcut kopya yok"}
            elif zaten_odunc:
                cevap = {"basarili": False, "mesaj": "Bu kitabı zaten ödünç aldınız"}
            else: 
                bulunan_kitap["mevcut_kopya"] -=1
                veri["oduncler"].append({"ISBN":istek["ISBN"], "kullanici": istek["kullanici"]})
                veri_kaydet(veri)
                cevap = {"basarili": True, "mesaj": "Kitap ödünç alındı"}
        
        elif istek["islem"] == "iade_et":
            bulunan_odunc = None
            for odunc in veri["oduncler"]:
                if odunc["ISBN"] == istek["ISBN"] and odunc["kullanici"] == istek["kullanici"]:
                    bulunan_odunc = odunc
                    break
            
            if bulunan_odunc is None:
                cevap = {"basarili": False, "mesaj": "Bu kitap için ödünç kaydı bulunamadı"}
            else:
                veri["oduncler"].remove(bulunan_odunc)

                for kitap in veri["kitaplar"]:
                    if istek["ISBN"] == kitap["ISBN"]:
                        kitap["mevcut_kopya"] +=1
                        break
                veri_kaydet(veri)
                cevap = {"basarili": True, "mesaj": "iade işleminiz başarıyla tamamlandı"}
        else:
            cevap = {"basarili": False, "mesaj": "Bilinmeyen işlem" }

    except KeyError as e:
        cevap = {"basarili": False, "mesaj": f"İstekte eksik alan var: {e}"}
    except Exception as e:
        cevap = {"basarili": False, "mesaj": f"Sunucu hatası: {e}"}

    socket.send_json(cevap)