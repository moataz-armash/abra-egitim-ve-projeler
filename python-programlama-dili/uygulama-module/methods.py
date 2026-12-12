import db



def urunEkle(urunAdi, urunFiyati):
  db.urunler.append({
    "id": len(db.urunler)+1,
    "urunAdi": urunAdi,
    "fiyat": urunFiyati
  })

def urunGuncelle(id, urunAdi, urunFiyati):
  try: 
    db.urunler[id] = {
    "id": id,
    "urunAdi": urunAdi,
    "fiyat": urunFiyati
    }
  except IndexError as e:
    print(e)
  
def urunleriGetir():
  return db.urunler