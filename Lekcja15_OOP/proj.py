class Samochod:
    def __init__(self, marka, model, kolor):
        self.marka = marka
        self.model = model
        self.kolor = kolor
        self.uruchomiony = False

    def wypisz(self):
        print(self.marka, self.model, self.kolor)

    def uruchom(self):
        self.uruchomiony = True
        print("WRUM WRUM")

    def wylacz(self):
        self.uruchomiony = False
        print("A mimir")

auto = Samochod("Toyota", "Yaris", "Biały")
auto.wypisz()

auto.uruchom()
auto.wylacz()