import pandas as pd
import numpy as np
from statsmodels.tsa.holtwinters import ExponentialSmoothing
import matplotlib.pyplot as plt
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_RESULTADOS, DIRETORIO_IMAGENS
from modulo_02_ferramentas import configurar_logger

def modelar_suavizacao_exponencial():
    logger = configurar_logger()
    logger.info("Executando Suavização Exponencial (Holt-Winters) para IBOVESPA...")
    
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    df['Date'] = pd.to_datetime(df['Date'])
    
    dados = df[df['Ticker'] == '^BVSP'].copy()
    dados.set_index('Date', inplace=True)
    dados = dados.asfreq('B').ffill()
    
    series_precos = dados['Adj Close']
    
    tamanho_teste = 14
    treino = series_precos[:-tamanho_teste]
    teste = series_precos[-tamanho_teste:]
    
    try:
        # Modelo Multiplicativo para sazonalidade (se houver tendência de crescimento percentual)
        # Seasonal periods = 5 (semana)
        modelo = ExponentialSmoothing(treino, trend='add', seasonal='add', seasonal_periods=5)
        modelo_fit = modelo.fit()
        
        forecast = modelo_fit.forecast(steps=tamanho_teste)
        
        mape = np.mean(np.abs((teste - forecast) / teste)) * 100
        logger.info(f"MAPE Holt-Winters: {mape:.2f}%")
        
        plt.figure(figsize=(12, 6))
        plt.plot(treino.index[-60:], treino[-60:], label='Treino')
        plt.plot(teste.index, teste, label='Real', color='green')
        plt.plot(teste.index, forecast, label='Previsão Holt-Winters', color='purple')
        plt.title('Previsão Suavização Exponencial (Holt-Winters) - IBOVESPA')
        plt.legend()
        plt.grid(True)
        
        arquivo_img = os.path.join(DIRETORIO_IMAGENS, 'previsao_holt_winters_ibov.png')
        plt.savefig(arquivo_img)
        plt.close()
        
        resultado_df = pd.DataFrame({
            'Data': teste.index,
            'Real': teste.values,
            'Previsao': forecast.values
        })
        arquivo_csv = os.path.join(DIRETORIO_RESULTADOS, 'previsao_holt_winters_ibov.csv')
        resultado_df.to_csv(arquivo_csv, index=False)
        
    except Exception as e:
        logger.error(f"Erro no Holt-Winters: {e}")

if __name__ == "__main__":
    modelar_suavizacao_exponencial()
