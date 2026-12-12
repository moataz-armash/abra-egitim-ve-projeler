# Proje 1 - Kümelerle Temel İşlemler

JSON dosyasındaki iki sayı listesini kümeye dönüştürür; birleşim, kesişim
ve fark (A − B, B − A) işlemlerini yapar, her işlemin süresini ölçer ve
sonuçları `output.json` dosyasına kaydeder.

## Çalıştırma
    cd proje-1-kumeler
    python main.py

Program dosya adını sorar, örneğin: `input.json`

## Girdi formatı
    {
      "liste1": [1, 2, 3],
      "liste2": [2, 3, 4]
    }

## Çıktı formatı
Her işlem için sonuç (sıralı liste) ve süre (saniye) kaydedilir:

    {
      "union": {
        "operation_result": [1, 2, 3, 4],
        "operation_time": 2.4e-06
      },
      ...
    }

## Süre ölçümü
Her işlem `time.perf_counter()` ile ayrı ayrı ölçülür. Ölçüm aralığında
yalnızca küme işlemi yer alır.

## Hata yönetimi ve test dosyaları

| Dosya | Durum | Yakalanan hata |
|---|---|---|
| `yok.json` (mevcut değil) | Dosya bulunamadı | FileNotFoundError |
| `test1_eksik_anahtar.json` | "liste2" anahtarı yok | KeyError |
| `test2_ic_ice_liste.json` | Liste içinde liste | TypeError |
| `test3_bozuk_json.json` | Geçersiz JSON sözdizimi | JSONDecodeError |
| `test4_metin_degeri.json` | Sayı yerine metin | TypeError |