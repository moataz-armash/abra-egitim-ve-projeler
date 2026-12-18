import sys
import zmq
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QTableWidget, QTableWidgetItem, QMessageBox,QLineEdit, QSpinBox
)


class KutuphaneIstemci(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kütüphane Yönetim Sistemi")
        self.resize(700,450)

        # ZeroMQ bağlantısı
        self.context = zmq.Context()
        self.baglanti_kur()

        # Arayüz
        layout = QVBoxLayout()

        arama_satiri = QHBoxLayout()
        self.arama_input = QLineEdit()
        self.arama_input.setPlaceholderText("Kitap adı veya yazar adı girin...")
        arama_satiri.addWidget(self.arama_input)
        self.ara_btn = QPushButton("Ara")
        self.ara_btn.clicked.connect(self.ara)
        arama_satiri.addWidget(self.ara_btn)
        layout.addLayout(arama_satiri)

        self.tablo = QTableWidget()
        self.tablo.setColumnCount(5)
        self.tablo.setHorizontalHeaderLabels(["Kitap Adı", "Yazar", "ISBN", "Toplam", "Mevcut"])
        layout.addWidget(self.tablo)

        ekle_satiri = QHBoxLayout()
        self.ad_input = QLineEdit()
        self.ad_input.setPlaceholderText("Kitap Adı")
        ekle_satiri.addWidget(self.ad_input)

        self.yazar_input = QLineEdit()
        self.yazar_input.setPlaceholderText("Yazar")
        ekle_satiri.addWidget(self.yazar_input)

        self.isbn_input = QLineEdit()
        self.isbn_input.setPlaceholderText("ISBN")
        ekle_satiri.addWidget(self.isbn_input)

        self.adet_input = QSpinBox()
        self.adet_input.setMinimum(1)
        self.adet_input.setMaximum(1000)
        ekle_satiri.addWidget(self.adet_input)
        
        self.ekle_btn = QPushButton("Kitap Ekle")
        self.ekle_btn.clicked.connect(self.ekle)
        ekle_satiri.addWidget(self.ekle_btn)
        layout.addLayout(ekle_satiri)

        odunc_satiri = QHBoxLayout()

        self.odunc_isbn_input = QLineEdit()
        self.odunc_isbn_input.setPlaceholderText("ISBN")
        odunc_satiri.addWidget(self.odunc_isbn_input)

        self.kullanici_input = QLineEdit()
        self.kullanici_input.setPlaceholderText("Kullanıcı Adı")
        odunc_satiri.addWidget(self.kullanici_input)

        self.odunc_al_btn = QPushButton("Ödünç Al")
        self.odunc_al_btn.clicked.connect(self.odunc_al)
        odunc_satiri.addWidget(self.odunc_al_btn)

        self.iade_et_btn = QPushButton("İade Et")
        self.iade_et_btn.clicked.connect(self.iade_et)
        odunc_satiri.addWidget(self.iade_et_btn)
        layout.addLayout(odunc_satiri)

        self.listele_btn = QPushButton("Kitapları Listele")
        self.listele_btn.clicked.connect(self.listele)
        layout.addWidget(self.listele_btn)

        self.setLayout(layout)
    
    def baglanti_kur(self):
        self.socket = self.context.socket(zmq.REQ)
        self.socket.setsockopt(zmq.RCVTIMEO, 3000)   # 3 saniye bekle
        self.socket.setsockopt(zmq.LINGER, 0)        # kapatırken bekleme
        self.socket.connect("tcp://localhost:5555")
        
    def istek_gonder(self,istek):
        try:
            self.socket.send_json(istek)
            return self.socket.recv_json()
        except zmq.Again:
            self.socket.close()
            self.baglanti_kur()
            return {"basarili": False, "mesaj": "Sunucuya ulaşılamadı. Sunucunun çalıştığından emin olun."}
    
    def tabloyu_doldur(self,kitaplar):
        self.tablo.setRowCount(len(kitaplar))
        for satir, kitap in enumerate(kitaplar):
            self.tablo.setItem(satir, 0, QTableWidgetItem(kitap["kitap_adi"]))
            self.tablo.setItem(satir, 1, QTableWidgetItem(kitap["yazar"]))
            self.tablo.setItem(satir, 2, QTableWidgetItem(kitap["ISBN"]))
            self.tablo.setItem(satir, 3, QTableWidgetItem(str(kitap["toplam_kopya"])))
            self.tablo.setItem(satir, 4, QTableWidgetItem(str(kitap["mevcut_kopya"])))
    
    def listele(self):
        cevap = self.istek_gonder({"islem": "listele"})
        if cevap["basarili"]:
            self.tabloyu_doldur(cevap["veri"])
        else:
            QMessageBox.warning(self, "Hata", cevap["mesaj"])

    def ara(self):
        kelime = self.arama_input.text().strip()
        if not kelime:
            QMessageBox.warning(self, "Hata", "Lütfen arama kelimesi girin.")
            return
        
        cevap = self.istek_gonder({"islem": "ara", "kelime": kelime})
        if cevap["basarili"]:
            self.tabloyu_doldur(cevap["veri"])
        else:
            QMessageBox.warning(self, "Hata", cevap["mesaj"])

    def ekle(self):
        kitap_adi = self.ad_input.text().strip()
        yazar = self.yazar_input.text().strip()
        isbn = self.isbn_input.text().strip()
        adet = self.adet_input.value()

        if not kitap_adi or not yazar or not isbn:
            QMessageBox.warning(self, "Hata", "Lütfen tüm alanları doldurun.")
            return
        
        cevap = self.istek_gonder({
            "islem": "ekle",
            "kitap_adi": kitap_adi,
            "yazar": yazar,
            "ISBN": isbn,
            "adet": adet
        })

        if cevap["basarili"]:
            QMessageBox.information(self, "Başarılı", cevap["mesaj"])
            self.ad_input.clear()
            self.yazar_input.clear()
            self.isbn_input.clear()
            self.adet_input.setValue(1)
            self.listele()  # Kitapları tekrar listele
        else:
            QMessageBox.warning(self, "Hata", cevap["mesaj"])

    def odunc_islemi(self, islem):
        isbn = self.odunc_isbn_input.text().strip()
        kullanici = self.kullanici_input.text().strip()

        if not isbn or not kullanici:
            QMessageBox.warning(self, "Hata", "ISBN ve kullanıcı adı boş olamaz.")
            return

        cevap = self.istek_gonder({"islem": islem, "ISBN": isbn, "kullanici": kullanici})

        if cevap["basarili"]:
            QMessageBox.information(self, "Başarılı", cevap["mesaj"])
            self.odunc_isbn_input.clear()
            self.listele()
        else:
            QMessageBox.warning(self, "Hata", cevap["mesaj"])

    def odunc_al(self):
        self.odunc_islemi("odunc_al")

    def iade_et(self):
        self.odunc_islemi("iade_et")
app = QApplication(sys.argv)
pencere = KutuphaneIstemci()
pencere.show()
sys.exit(app.exec_())