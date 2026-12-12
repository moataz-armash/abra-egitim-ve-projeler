def faktoriyel(x):
  x = int(x)
  
  if(x < 0):
    raise ValueError("Negatif değer")
  
  sonuc = 1
  
  for i in range(1, x + 1):
    sonuc *= i
    
  return sonuc

for i in [3,6,7,"3a", -1, -7,9]:
  try: 
    x = faktoriyel(i)
  except ValueError as e: 
    print(e)
    continue
  else: 
    print(x)
    

def parolaKontrol(parola):
    turkce_karakterler = "ğüşıöç"
   
    for i in parola: 
      if i in turkce_karakterler:
        raise TypeError("Parola türkçe karakter içeremez")
      
    print("geçerli parola")

parola = input("parola giriniz")

try: 
  parolaKontrol(parola)
except TypeError as e:
  print(e)