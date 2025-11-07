# Orçamento de Aluguel - R.M Imobiliária

## Descrição

Este projeto é uma aplicação em Python que gera orçamentos de aluguel mensal para a imobiliária R.M. Ele permite calcular o valor do aluguel de apartamentos, casas e estúdios, considerando:

* Valor base do imóvel
* Quartos adicionais
* Vagas de garagem ou estacionamento
* Desconto para apartamentos sem crianças
* Parcelamento do contrato (até 5 vezes)

Além disso, a aplicação gera um arquivo CSV com 12 meses de parcelas, facilitando o envio ao cliente.

## Funcionalidades

* Calcular aluguel mensal de diferentes tipos de imóveis
* Aplicar adicionais por quartos e vagas
* Aplicar desconto de 5% para apartamentos sem crianças
* Gerar parcelas do contrato (até 5x)
* Exportar orçamento completo em arquivo CSV

## Estrutura do Projeto

```
OrcamentoAluguel/
│
├── main.py            # Arquivo principal que roda a aplicação
├── imovel.py          # Classes de imóveis
├── orcamento.py       # Lógica do cálculo de orçamento
├── utils.py           # Funções auxiliares (gerar CSV)
├── README.md          # Este arquivo
└── orcamento.csv      # Arquivo gerado com as 12 parcelas do orçamento
```

## Tecnologias Utilizadas

* Python 3
* Biblioteca padrão `csv` para gerar arquivos CSV

## Como Executar

1. Clone o repositório:

git clone https://github.com/PedroInacio22/Trabalho-de-Algorithmic-Thinking-Introduction-to-Object-Oriented-Programming.git

2. Navegue até a pasta do projeto:

cd OrcamentoAluguel

3. Execute o programa:

python main.py

4. Siga as instruções no console para informar:

   * Tipo de imóvel
   * Número de quartos (se aplicável)
   * Garagem ou vagas de estacionamento
   * Se o apartamento será para pessoas sem crianças

5. O programa exibirá o aluguel mensal, as parcelas do contrato e gerará o arquivo `orcamento.csv`.

## Observações

* O projeto é modular e fácil de expandir, permitindo adicionar novos tipos de imóveis ou promoções.

## Autor

* Nome do Aluno: Pedro Inacio Matos da Silva
* RA: 139835 
* Curso: Analise e Desenvolvimento de Sistemas 
* Data: 07/11/2025
