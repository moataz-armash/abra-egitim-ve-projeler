# Proje 2 - ZeroMQ ve PyQt5 Tabanlı Kütüphane Yönetim Sistemi

İstemci-sunucu mimarisine dayalı kütüphane yönetim sistemi. PyQt5 arayüzü
üzerinden kitap listeleme, arama, ekleme, ödünç alma ve iade işlemleri yapılır.
İstemci istekleri JSON formatında ZeroMQ ile sunucuya iletir; sunucu
`ornek.json` dosyasını günceller ve sonucu JSON olarak geri gönderir.

## Kurulum
    python3 -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Çalıştırma
İki ayrı terminalde:

    python server.py      # 1. terminal - sunucu (REP, port 5555)
    python gui.py         # 2. terminal - istemci arayüzü (REQ)

Linux'ta "xcb" eklenti hatası alınırsa:

    QT_QPA_PLATFORM=wayland python gui.py

## Mimari
- **Sunucu (server.py):** ZeroMQ REP soketi ile 5555 portunu dinler,
  gelen isteğin `islem` alanına göre işlemi yapar ve `ornek.json` dosyasını günceller.
- **İstemci (gui.py):** PyQt5 arayüzü. ZeroMQ REQ soketi ile isteği gönderir,
  cevabı tabloda veya mesaj kutusunda gösterir.
- Flask veya başka bir web sunucusu kullanılmaz.

## Mesaj formatı

| İşlem | İstek |
|---|---|
| Listeleme | `{"islem": "listele"}` |
| Arama | `{"islem": "ara", "kelime": "..."}` |
| Ekleme | `{"islem": "ekle", "kitap_adi": "...", "yazar": "...", "ISBN": "...", "adet": 3}` |
| Ödünç alma | `{"islem": "odunc_al", "ISBN": "...", "kullanici": "..."}` |
| İade | `{"islem": "iade_et", "ISBN": "...", "kullanici": "..."}` |

Cevap: `{"basarili": true/false, "mesaj": "...", "veri": [...]}`

## Veri dosyası (ornek.json)
- `kitaplar`: kitap adı, yazar, ISBN, toplam kopya, mevcut kopya
- `oduncler`: ödünç alınan kitabın ISBN'i ve kullanıcı adı

## Hata yönetimi
- Aynı ISBN ile ikinci kitap eklenemez, adet en az 1 olmalıdır.
- Mevcut kopya yoksa veya kullanıcı kitabı zaten aldıysa ödünç verilmez.
- Ödünç kaydı yoksa iade kabul edilmez.
- Eksik alan içeren isteklerde sunucu çökmez, hata mesajı döner.
- Sunucu kapalıysa istemci 3 saniye sonra uyarı verir, arayüz donmaz.