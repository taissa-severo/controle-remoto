class ControleRemoto:
    def __init__(self, tv):
        self.tv = tv

    def ligar(self):
        self.tv.ligar()

    def desligar(self):
        self.tv.desligar()

    def aumentaVolume(self):
        self.tv.aumentaVolume(10)

    def diminuiVolume(self):
        self.tv.diminuiVolume(10)

    def mute(self):
        self.tv.mute()

    def sintonizaCanal(self, canal):
        self.tv.sintonizaCanal(canal)

    def trocaCanal(self, canal):
        self.tv.trocaCanal(canal)