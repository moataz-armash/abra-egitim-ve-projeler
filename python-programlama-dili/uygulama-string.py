# metin = "python programlama dili"
# print(metin[6:] + " " + str(len(metin[6:])))
# ad= "moataz"
# soyad = "mohamed"
# yas = 14

# msjFormat = f"my name is {ad} {soyad}, and I'm {yas} years old."
# msjFstring = "my name is {0} {1}, and I'm {0} years old.".format(ad,soyad, yas)
# print(msjFstring)
# print(msjFormat)

title = "Python ile Progamlama Dersleri"


print(len(title))
print(title[:6])
print(title[:5] + title[len(title)-5:])
print(title[::-1])

ad = input("ad")
soyad = input("soyad")
birinciNotu = int(input("Birinci Notu"))
ikinciNotu = int(input("ikinci Notu"))
sonuc = f"{ad} {soyad} isimli öğrencinin 1.notu {birinciNotu}, 2.notu {ikinciNotu} ve not ortalaması {int((birinciNotu + ikinciNotu )/ 2)} olarak hesaplanmıştır"
print(sonuc)