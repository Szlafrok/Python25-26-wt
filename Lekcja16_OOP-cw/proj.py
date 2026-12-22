from random import randint
from zbroja import Zbroja  ###########


class Gracz:
    def __init__(self, imie, zycie):
        self.imie = imie

        self.zycie = zycie
        self.max_zycie = zycie

        self.zbroja = None ############

    def pasek_zdrowia(self):
        print(f"{self.imie}: {self.zycie} / {self.max_zycie}") 

    def staty(self): ############
        print(f"Statystyki gracza {self.imie}:")
        print(f"- Maksymalne życie: {self.max_zycie}")
        if self.zbroja == None:
            print("- Punkty zbroi: brak zbroi")
        else:
            print(f"- Punkty zbroi: {self.zbroja.ochrona}")

    def atakuj(self, cel):
        obrazenia = randint(7, 10)
        cel.zycie -= obrazenia
        print(f"{self.imie} atakuje {cel.imie} i zadaje {obrazenia} obrażeń!")

g1 = Gracz("Staś", 100)
g2 = Gracz("Grześ", 100)

g1.pasek_zdrowia()
g2.pasek_zdrowia()

zbroja = Zbroja("Diamentowy hełm", 6)
g1.zbroja = zbroja
g1.staty()

g1.atakuj(g2)
g2.pasek_zdrowia()

# Zadanie samodzielne (+++)
# Proszę napisać pętlę, w której gracze będą atakować się wzajemnie,
# dopóki któryś z nich nie spadnie do 0 życia

# (warunek: g1.zycie > 0 and g2.zycie > 0)