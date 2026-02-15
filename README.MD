# 📊 Quantitative Stock Analysis System

Sistema em Python para análise estatística de ativos financeiros, cálculo de métricas de risco e visualização de desempenho utilizando dados históricos de mercado.

Atualmente configurado para análise da ação AAPL (Apple Inc.), podendo ser facilmente adaptado para qualquer ativo disponível via yFinance.

---

## 🚀 Funcionalidades

- Download automático de dados históricos via API (yFinance)
- Cálculo de retornos diários e acumulados
- Análise estatística do preço de fechamento
- Cálculo de volatilidade
- Sharpe Ratio anualizado
- Identificação de maior ganho e maior perda diária
- Visualização gráfica profissional (preço, volume e retornos)

---

## 🛠 Tecnologias Utilizadas

- Python
- Pandas
- NumPy
- Matplotlib
- yFinance

---

## 📈 Métricas Calculadas

- Retorno médio diário
- Volatilidade (desvio padrão)
- Retorno total do período
- Sharpe Ratio (anualizado)
- Estatísticas descritivas
- Análise de retornos diários

---

## 📊 Visualizações

O sistema gera automaticamente:

1. Evolução do preço ao longo do tempo
2. Volume de negociação
3. Retornos diários (%)


## 📊 Example Output

![Quant Analysis Output](images/analysis_output.png)


---

## 🎯 Objetivo

Este projeto foi desenvolvido com foco em análise quantitativa básica de ativos financeiros, servindo como base para futuros desenvolvimentos como:

- Backtesting de estratégias
- Modelos preditivos
- Comparação com benchmark (ex: S&P500)
- Análise de drawdown

---

## ▶ Como Executar

```bash
pip install -r requirements.txt
python financial_analysis.py

> Obs: O ativo atualmente analisado é AAPL, podendo ser alterado diretamente no código.

