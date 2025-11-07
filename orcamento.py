from imovel import Imovel

class Orcamento:
    VALOR_CONTRATO = 2000
    PARCELAS_CONTRATO = 5
    
    def __init__(self, imovel: Imovel, garagem=False, vagas_estudio=0, sem_criancas=False):
        self.imovel = imovel
        self.garagem = garagem
        self.vagas_estudio = vagas_estudio
        self.sem_criancas = sem_criancas

    def calcular_aluguel(self):
        aluguel = self.imovel.valor_base

        # Acrescenta valor se tiver 2 quartos
        if self.imovel.quartos == 2:
            aluguel += self.imovel.valor_adicional_quarto

        # Acrescenta garagem
        if self.garagem:
            if self.imovel.tipo in ["apartamento", "casa"]:
                aluguel += 300

        # Estudio vagas extras
        if self.imovel.tipo == "estudio" and self.vagas_estudio > 2:
            aluguel += 250 + (self.vagas_estudio - 2) * 60
        elif self.imovel.tipo == "estudio" and self.vagas_estudio == 2:
            aluguel += 250

        # Desconto apartamento sem crianças
        if self.imovel.tipo == "apartamento" and self.sem_criancas:
            aluguel *= 0.95  # 5% de desconto

        return aluguel

    def gerar_parcelas_contrato(self):
        return [self.VALOR_CONTRATO / self.PARCELAS_CONTRATO] * self.PARCELAS_CONTRATO
