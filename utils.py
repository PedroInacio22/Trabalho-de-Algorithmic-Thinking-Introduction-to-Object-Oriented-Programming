import csv

def gerar_csv(aluguel, parcelas, nome_arquivo="orcamento.csv"):
    with open(nome_arquivo, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Mês", "Valor Parcela Contrato", "Aluguel Mensal"])
        for mes in range(1, 13):
            writer.writerow([mes, round(parcelas[mes % len(parcelas)], 2), round(aluguel, 2)])
