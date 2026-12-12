markalar = ["Toyata","Bmw","Renault","Mercedes"]

sonuc = len(markalar)

print(markalar[0])
print(markalar[-1])

markalar[2] = "Togg"
print(markalar[2])
print("Togg" in markalar)
print(markalar[:2])
sonuc = markalar + ["Ford","Citroin"]
print(sonuc)
del markalar[-1] 
print(markalar)
ogrenci1 = ["Yiğit", "Bilgi",2010,[70,80,90] ]
ogrenci2 = ["Ada", "Bilgi",2011, [70,70,80]]
ogrenci3 = ["Çınar", "Turan",2017, [60,60,90]]

ogrenciler = [ogrenci1, ogrenci2, ogrenci3]
print(ogrenciler)

yasYigit = 2026 - ogrenci1[2]
yasAda = 2026 - ogrenci2[2]
yasCinar = 2026 - ogrenci3[2]
print(yasYigit, yasAda, yasCinar)

ortYigit = (ogrenci1[3][0] + ogrenci1[3][1] + ogrenci1[3][2]) / len(ogrenci1[3])
ortAda = (ogrenci2[3][0] + ogrenci2[3][1] + ogrenci2[3][2]) / len(ogrenci2[3])
ortCinar = (ogrenci3[3][0] + ogrenci3[3][1] + ogrenci3[3][2]) / len(ogrenci3[3])
print(ortYigit, ortAda, ortCinar)
