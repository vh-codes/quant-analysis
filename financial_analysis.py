import yfinance as yf
import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np

#parâmetros 
ticker= "AAPL"
data_inicial="2025-12-01"
data_final="2026-01-31"

#download dos dados
dados=yf.download(tickers= ticker, start=data_inicial,end=data_final)

#remoção do nível de ticker nas colunas para uma análise mais limpa
if isinstance(dados.columns, pd.MultiIndex):
 dados.columns = dados.columns.droplevel(1)


#visualizar primeiras observações 
print("first 5 trading days:\n")

print(dados.head())

print("\nlast 5 trading days:\n")

print(dados.tail())

#Resumo dos dados 
print(f"\nTotal trading days: {len(dados)} Days ")

# ===== ANÁLISE QUANTITATIVA BÁSICA =====

#1. Estatísticas Descritivas

# Cria separador visual
print("\n" + "="*50)

# Título da seção
print("ESTATÍSTICAS DO PREÇO DE FECHAMENTO")

# Outro separador
print("="*50)

# Calcula e mostra 8 estatísticas da coluna 'Close'
print(dados['Close'].describe().round(2))

#2. Calcular Retornos

dados['Retorno_Diario'] = dados['Close'].pct_change()
dados['Retornos_Acumulado'] = (1 + dados['Retorno_Diario']).cumprod() - 1

dados['Retorno_Diario'] *= 100


print("\n" + "="*50)
print("ANÁLISE DE RETORNOS")
print("="*50)

print(f"Retorno médio diário: {dados['Retorno_Diario'].mean():.4f}%")
print(f"Volatilidade (desvio padrão): {dados['Retorno_Diario'].std():.4f}%")
print(f"Retorno total do período: {dados['Retornos_Acumulado'].iloc[-1]*100:.2f}%")

print(f"Maior ganho diário:{dados['Retorno_Diario'].max():.4f}%")
print(f"Maior perda diária:{dados['Retorno_Diario'].min():.4f}%")

#3. Métricas de Risco

retorno_decimal = dados['Close'].pct_change()
sharpe_ratio = (retorno_decimal.mean() / retorno_decimal.std()) * np.sqrt(252)
print(f"\nSharpe Ratio(anualizado):{sharpe_ratio:.4f}")

# 4. Visualizações
fig, axes = plt.subplots(3, 1, figsize=(14, 12))

# Gráfico 1: Preço de Fechamento
axes[0].plot(dados.index, dados['Close'], linewidth=2, color='blue')
axes[0].set_title(f'Preço de Fechamento - {ticker}', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Preço (USD)', fontsize=12)
axes[0].grid(True, alpha=0.3)

# Grafico 2 : Volume 
axes[1].bar(dados.index, dados['Volume'], color='gray',  alpha=0.6)
axes[1].set_title('Volume de Negociação', fontsize=14, fontweight='bold')
axes[1].set_ylabel('Volume', fontsize=12)
axes[1].grid(True, alpha=0.3)

# Gráfico 3: Retornos Diários 
colors = ['green' if x > 0 else 'red' for x in dados['Retorno_Diario']]
axes[2].bar(dados.index, dados['Retorno_Diario'], color=colors, alpha=0.7)
axes[2].set_title('Retorno Diários(%)',fontsize=14, fontweight='bold')
axes[2].set_xlabel('Data', fontsize=12)
axes[2].set_ylabel('Retorno(%)', fontsize=12)
axes[2].grid(True, alpha=0.3)
axes[2].axhline(y=0, color='black', linestyle='-', linewidth=0.8)


plt.tight_layout()
plt.show()
