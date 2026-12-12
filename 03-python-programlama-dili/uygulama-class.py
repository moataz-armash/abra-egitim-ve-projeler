class BankaHesabi: 
  pass

  def __init__(self, hesapSahibi, bakiye=0.0):
    self.hesapSahibi = hesapSahibi
    self.bakiye = bakiye
     
  def paraYatir(self,yatirilecekPara):
    self.bakiye +=yatirilecekPara
   
  
  def paraCek(self,cekecekPara):
    self.bakiye -= cekecekPara
  
  
  def getBakiye(self):
    return self.bakiye
hesap = BankaHesabi("Moataz Armash")
print(hesap.paraYatir(1000))
print(hesap.getBakiye())
hesap.paraCek(500)
print(hesap.getBakiye())