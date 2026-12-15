class Rycerz:
    def __init__(self, name):
        self.name = name
        self.hp = 10 # zdrowie
        self.max_hp = 10 # maksymalne zdrowie
        self.mp = 100 # mana
        self.max_mp = 100 # maksymalna mana
        self.alive = True

    def ded(self):
        self.alive = False
        print(f"Rycerz {self.name}: I am ded")

    def hurt(self, damage):
        if not self.alive: return
        print(f"Rycerz {self.name} przyjął {damage} obrażeń!")
        self.hp -= damage

        if self.hp <= 0:
            self.ded()

rycerz1 = Rycerz("Gerwazy")
rycerz1.hurt(3)
rycerz1.hurt(3)
rycerz1.hurt(3)
rycerz1.hurt(3)

rycerz2 = Rycerz("Ryszard")
rycerz2.hurt(10)

# Proszę napisać metodę heal(health), która sprawdza, czy rycerz żyje, a jeśli tak,
# leczy go o podaną ilość zdrowia. Jeżeli zdrowie rycerza po uzdrowieniu przekracza
# maksymalne, należy zredukować jego zdrowie do maksymalnego.