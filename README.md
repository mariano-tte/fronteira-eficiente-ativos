# Fronteira eficiente de Markowitz com índices de mercado

Construção da fronteira de carteiras com dois índices: S&P 500 e Nasdaq.

## Pergunta

Qual combinação entre S&P 500 e Nasdaq oferece a melhor relação retorno/risco?

## Dados

Séries do S&P 500 e do Nasdaq incluídas no pacote `arch`, alinhadas nas datas em comum. Não requer download.

## Metodologia

- Retornos logarítmicos diários, anualizados (média × 252; covariância × 252).
- Carteiras com pesos de 0% a 100% no S&P 500, em passos de 1%.
- Carteira de variância mínima e carteira de máximo Sharpe (sem taxa livre de risco).

## Resultados

- A carteira de máximo Sharpe ficou com 0% no S&P 500, ou seja, 100% no Nasdaq, no período analisado.
- Tabela completa da fronteira em `saidas/fronteira.csv`.

## Limitações

- Apenas dois ativos, que são índices, não carteiras negociáveis.
- Sem restrições de venda a descoberto, custos de transação ou taxa livre de risco.
- A média histórica de retornos é um estimador ruidoso; resultados de máximo Sharpe são muito sensíveis a ela.

## Estrutura

- `analise.py`: script completo.
- `saidas/fronteira.csv`: retorno, volatilidade e Sharpe para cada peso.

## Como reproduzir

```bash
pip install -r requirements.txt
python analise.py
```
