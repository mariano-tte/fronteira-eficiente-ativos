"""Fronteira eficiente (Markowitz) com índices de mercado disponíveis offline.

Ativos: S&P 500 e Nasdaq (retornos diários em comum). Pacote arch, sem download.
Com dois ativos, a fronteira é uma curva simples; o script também calcula a
carteira de variância mínima e a de máximo Sharpe (sem taxa livre de risco).
"""
from pathlib import Path
import numpy as np
import pandas as pd
from arch.data import sp500, nasdaq

p = pd.concat({"SP500": sp500.load()["Adj Close"], "NASDAQ": nasdaq.load()["Adj Close"]}, axis=1).dropna()
r = np.log(p).diff().dropna()
media = r.mean() * 252
cov = r.cov() * 252

pesos = np.linspace(0, 1, 101)                    # peso no S&P 500
ret = pesos * media["SP500"] + (1 - pesos) * media["NASDAQ"]
vol = np.sqrt(pesos**2 * cov.iloc[0, 0] + (1 - pesos)**2 * cov.iloc[1, 1]
              + 2 * pesos * (1 - pesos) * cov.iloc[0, 1])
fronteira = pd.DataFrame({"peso_sp500": pesos, "retorno_anual": ret, "volatilidade_anual": vol})
fronteira["sharpe"] = fronteira["retorno_anual"] / fronteira["volatilidade_anual"]

minvar = fronteira.loc[fronteira["volatilidade_anual"].idxmin()]
maxsharpe = fronteira.loc[fronteira["sharpe"].idxmax()]
print("Variância mínima:\n", minvar.round(4).to_string())
print("Máximo Sharpe:\n", maxsharpe.round(4).to_string())

Path("saidas").mkdir(exist_ok=True)
fronteira.to_csv("saidas/fronteira.csv", index=False)
