class kendaraan:
    def __init__(self, nama, jenis, kecepatan):
        self.nama = nama
        self.jenis = jenis
        self.kecepatan = kecepatan
        
class mobil(kendaraan):
    def __init__ (self, nama, jenis, kecepatan):
        super().__init__(nama, jenis, kecepatan)
    def info(self):
        print("Nama Mobil:", self.nama)
        print("Jenis Mobil:", self.jenis)
        print("Kecepatan Mobil:", self.kecepatan, "km/h")

class motor(kendaraan):
    def __init__ (self, nama, jenis, kecepatan) :
        super().__init__(nama, jenis, kecepatan)
    def info(self):
        print("Nama Motor:", self.nama)
        print("Jenis Motor:", self.jenis)
        print("Kecepatan Motor:", self.kecepatan, "km/h")
        
class sepeda(kendaraan):
    def __init__ (self, nama, jenis, kecepatan):
        super().__init__(nama, jenis, kecepatan)
    def info(self):
        print("Nama Sepeda:", self.nama)
        print("Jenis Sepeda:", self.jenis)
        print("kecepatan Sepeda:", self.kecepatan, "km/h")
        
def tampilkan(obj):
    obj.info()


mobil1 = mobil("Avanza", "MPV", 180)
motor1 = motor("Vario", "Matic", 120)
sepeda1 = sepeda("Polygon", "Gunung", 40)

tampilkan(mobil1)
print()
tampilkan(motor1)
print()     
tampilkan(sepeda1) 
    