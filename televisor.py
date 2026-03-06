class Televisor:
    def __init__(self, fab, modelo):
        self.fabricante = fab
        self.modelo = modelo
        self.canal_atual = None
        self.lista_de_canais = []
        self.volume = 20
        self.ligada = False

    def ligar(self):
        self.ligada = True
        print("TV ligada")

    def desligar(self):
        self.ligada = False
        print("TV desligada")

    def aumentaVolume(self, valor):
        if self.ligada:
            self.volume = min(100, self.volume + valor)
            print(f"Volume atual: {self.volume}")
        else:
            print("Ligue a TV para ajustar o volume")

    def diminuiVolume(self, valor):
        if self.ligada:
            self.volume = max(0, self.volume - valor)
            print(f"Volume atual: {self.volume}")
        else:
            print("Ligue a TV para ajustar o volume")

    def mute(self):
        if self.ligada:
            self.volume = 0
            print("Volume mutado")
        else:
            print("Ligue a TV para mutar")

    def sintonizaCanal(self, canal):
        if not self.ligada:
            print("Ligue a TV antes de sintonizar canais")
            return
        if canal not in self.lista_de_canais:
            self.lista_de_canais.append(canal)
            print(f"Canal {canal} adicionado")
        else:
            print(f"Canal {canal} já está sintonizado")

    def trocaCanal(self, canal):
        if not self.ligada:
            print("Ligue a TV antes de trocar de canal")
            return
        if canal not in self.lista_de_canais:
            print(f"Canal {canal} não estava sintonizado. Sintonizando agora...")
            self.sintonizaCanal(canal)
        self.canal_atual = canal
        print(f"Canal atual: {self.canal_atual}")

    def mostrarStatus(self):
        print("\n----- STATUS DA TV -----")
        print("Fabricante:", self.fabricante)
        print("Modelo:", self.modelo)
        print("Ligada:", self.ligada)
        print("Canal atual:", self.canal_atual)
        print("Volume:", self.volume)
        print("Canais disponíveis:", self.lista_de_canais)
        print("------------------------\n")

    def __str__(self):
        return f"TV {self.fabricante} {self.modelo} | Canal: {self.canal_atual} | Volume: {self.volume}"