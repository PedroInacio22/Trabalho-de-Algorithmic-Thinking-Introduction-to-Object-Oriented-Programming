class Imovel:
    def __init__(self, tipo, quartos=1):
        self.tipo = tipo
        self.quartos = quartos
        self.valor_base = self.definir_valor_base()
        self.valor_adicional_quarto = self.definir_adicional_quarto()
    
    def definir_valor_base(self):
        if self.tipo == "apartamento":
            return 700
        elif self.tipo == "casa":
            return 900
        elif self.tipo == "estudio":
            return 1200
        else:
            raise ValueError("Tipo de imóvel inválido")
    
    def definir_adicional_quarto(self):
        if self.tipo == "apartamento":
            return 200
        elif self.tipo == "casa":
            return 250
        else:
            return 0
