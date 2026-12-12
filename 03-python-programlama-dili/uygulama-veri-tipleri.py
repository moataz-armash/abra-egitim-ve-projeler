pi = 3.14
r = float(input("Yarı Çapı: "))

alan = pi * (r ** 2)
cevre = 2 * pi * r
print("alan: " + str(alan))
print("cevre: " + str(cevre))

print("--------- uygulama 2 ---------")
km = float(input("kaç km: "))
mil = round((km / 1.609344), 2)
print("mil cinsinden: " + str(mil))