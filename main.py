from imovel import Imovel
from orcamento import Orcamento
from utils import gerar_csv

def menu():
    print("Bem-vindo à R.M Imobiliária - Orçamento de Aluguel")
    tipo = input("Escolha o tipo de imóvel (apartamento/casa/estudio): ").lower()
    quartos = 1
    if tipo in ["apartamento", "casa"]:
        quartos = int(input("Número de quartos (1 ou 2): "))
    garagem = False
    vagas_estudio = 0
    if tipo in ["apartamento", "casa"]:
        garagem = input("Deseja vaga de garagem? (s/n): ").lower() == 's'
    elif tipo == "estudio":
        vagas_estudio = int(input("Número de vagas de estacionamento (mínimo 2): "))
    sem_criancas = False
    if tipo == "apartamento":
        sem_criancas = input("O apartamento será para pessoas sem crianças? (s/n): ").lower() == 's'

    imovel = Imovel(tipo, quartos)
    orcamento = Orcamento(imovel, garagem, vagas_estudio, sem_criancas)

    aluguel = orcamento.calcular_aluguel()
    parcelas = orcamento.gerar_parcelas_contrato()

    print("\n===== ORÇAMENTO =====")
    print(f"Aluguel mensal: R$ {aluguel:.2f}")
    print(f"Parcelas do contrato (até 5x): {parcelas}")
    
    gerar_csv(aluguel, parcelas)
    print("Arquivo 'orcamento.csv' gerado com sucesso!")

if __name__ == "__main__":
    menu()
