import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
import matplotlib.pyplot as plt
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_RESULTADOS, DIRETORIO_IMAGENS
from modulo_02_ferramentas import configurar_logger

def modelar_arima_petrobras():
    logger = configurar_logger()
    logger.info("Executando Modelo ARIMA para Petrobras (PETR4)...")
    
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    df['Date'] = pd.to_datetime(df['Date'])
    
    dados = df[df['Ticker'] == 'PETR4.SA'].copy()
    dados.set_index('Date', inplace=True)
    dados = dados.asfreq('B').ffill()
    
    series_precos = dados['Adj Close']
    
    tamanho_teste = 14
    treino = series_precos[:-tamanho_teste]
    teste = series_precos[-tamanho_teste:]
    
    order = (1, 1, 1) # Modelo mais simples
    
    try:
        modelo = ARIMA(treino, order=order)
        modelo_fit = modelo.fit()
        
        forecast_result = modelo_fit.get_forecast(steps=tamanho_teste)
        forecast = forecast_result.predicted_mean
        conf_int = forecast_result.conf_int()
        
        mape = np.mean(np.abs((teste - forecast) / teste)) * 100
        logger.info(f"MAPE PETR4: {mape:.2f}%")
        
        plt.figure(figsize=(12, 6))
        plt.plot(treino.index[-60:], treino[-60:], label='Treino')
        plt.plot(teste.index, teste, label='Real', color='green')
        plt.plot(teste.index, forecast, label='Previsão ARIMA', color='red')
        plt.fill_between(teste.index, conf_int.iloc[:, 0], conf_int.iloc[:, 1], color='pink', alpha=0.3)
        plt.title(f'Previsão ARIMA {order} - PETR4')
        plt.legend()
        plt.grid(True)
        
        arquivo_img = os.path.join(DIRETORIO_IMAGENS, 'previsao_arima_petrobras.png')
        plt.savefig(arquivo_img)
        plt.close()
        
        resultado_df = pd.DataFrame({
            'Data': teste.index,
            'Real': teste.values,
            'Previsao': forecast.values
        })
        arquivo_csv = os.path.join(DIRETORIO_RESULTADOS, 'previsao_arima_petrobras.csv')
        resultado_df.to_csv(arquivo_csv, index=False)
        
    except Exception as e:
        logger.error(f"Erro no ARIMA PETR4: {e}")

if __name__ == "__main__":
    modelar_arima_petrobras()
