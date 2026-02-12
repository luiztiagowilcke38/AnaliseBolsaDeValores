import pandas as pd
import numpy as np
import statsmodels.api as sm
import matplotlib.pyplot as plt
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_RESULTADOS, DIRETORIO_IMAGENS, NOMES_TICKERS
from modulo_02_ferramentas import configurar_logger

def regressao_linear_tempo():
    logger = configurar_logger()
    logger.info("Executando Regressão Linear Simples (Preço vs Tempo)...")
    
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    df['Date'] = pd.to_datetime(df['Date'])
    
    resultados_regressao = []
    
    for ticker in df['Ticker'].unique():
        dados = df[df['Ticker'] == ticker].copy()
        nome = NOMES_TICKERS.get(ticker, ticker)
        
        # Criar variável X como número de dias desde o início
        data_min = dados['Date'].min()
        dados['Dias'] = (dados['Date'] - data_min).dt.days
        
        X = sm.add_constant(dados['Dias'])
        y = dados['Adj Close']
        
        modelo = sm.OLS(y, X).fit()
        
        resultados_regressao.append({
            'Ticker': ticker,
            'Intercepto': modelo.params['const'],
            'Inclinacao (Coef)': modelo.params['Dias'],
            'R-quadrado': modelo.rsquared,
            'P-valor': modelo.pvalues['Dias']
        })
        
        # Gráfico
        plt.figure(figsize=(10, 6))
        plt.scatter(dados['Date'], y, color='blue', alpha=0.5, label='Real')
        plt.plot(dados['Date'], modelo.predict(X), color='red', linewidth=2, label='Tendência Linear')
        plt.title(f'Regressão Linear: Tendência de {nome}')
        plt.legend()
        plt.grid(True)
        
        arquivo_img = os.path.join(DIRETORIO_IMAGENS, f'regressao_linear_{ticker}.png')
        plt.savefig(arquivo_img)
        plt.close()
    
    df_res = pd.DataFrame(resultados_regressao)
    arquivo_csv = os.path.join(DIRETORIO_RESULTADOS, 'regressao_linear_simples.csv')
    df_res.to_csv(arquivo_csv, index=False)
    logger.info(f"Resultados da regressão salvos em {arquivo_csv}")
    print(df_res)

if __name__ == "__main__":
    regressao_linear_tempo()
