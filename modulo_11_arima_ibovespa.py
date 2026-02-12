import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
import matplotlib.pyplot as plt
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_RESULTADOS, DIRETORIO_IMAGENS
from modulo_02_ferramentas import configurar_logger

def modelar_arima_ibov():
    logger = configurar_logger()
    logger.info("Executando Modelo ARIMA para IBOVESPA (^BVSP)...")
    
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    df['Date'] = pd.to_datetime(df['Date'])
    
    # Filtrar apenas IBOV
    dados_ibov = df[df['Ticker'] == '^BVSP'].copy()
    dados_ibov.set_index('Date', inplace=True)
    dados_ibov = dados_ibov.asfreq('B').ffill()
    
    # Série de Preços
    series_precos = dados_ibov['Adj Close']
    
    # Divisão Treino/Teste (últimos 14 dias para teste)
    tamanho_teste = 14
    treino = series_precos[:-tamanho_teste]
    teste = series_precos[-tamanho_teste:]
    
    # Grid Search simples para p,d,q (ou fixar valores comuns como 1,1,1 ou 5,1,0)
    # Vamos usar (5,1,0) como base razoável para ações diárias
    order = (5, 1, 0)
    
    try:
        modelo = ARIMA(treino, order=order)
        modelo_fit = modelo.fit()
        
        logger.info(modelo_fit.summary())
        
        # Previsão
        forecast_result = modelo_fit.get_forecast(steps=tamanho_teste)
        forecast = forecast_result.predicted_mean
        conf_int = forecast_result.conf_int(alpha=0.05)
        
        # Avaliação
        erro_medio = np.mean(np.abs(forecast - teste))
        mape = np.mean(np.abs((teste - forecast) / teste)) * 100
        
        logger.info(f"Erro Médio Absoluto (MAE): {erro_medio:.2f}")
        logger.info(f"MAPE: {mape:.2f}%")
        
        # Gráfico
        plt.figure(figsize=(12, 6))
        plt.plot(treino.index[-60:], treino[-60:], label='Treino (Últimos 60 dias)')
        plt.plot(teste.index, teste, label='Real', color='green')
        plt.plot(teste.index, forecast, label='Previsão ARIMA', color='red')
        plt.fill_between(teste.index, conf_int.iloc[:, 0], conf_int.iloc[:, 1], color='pink', alpha=0.3)
        plt.title(f'Previsão ARIMA {order} - IBOVESPA')
        plt.legend()
        plt.grid(True)
        
        arquivo_img = os.path.join(DIRETORIO_IMAGENS, 'previsao_arima_ibov.png')
        plt.savefig(arquivo_img)
        plt.close()
        
        # Salvar resultados numéricos
        resultado_df = pd.DataFrame({
            'Data': teste.index,
            'Real': teste.values,
            'Previsao': forecast.values,
            'Limite_Inferior': conf_int.iloc[:, 0].values,
            'Limite_Superior': conf_int.iloc[:, 1].values
        })
        arquivo_csv = os.path.join(DIRETORIO_RESULTADOS, 'previsao_arima_ibov.csv')
        resultado_df.to_csv(arquivo_csv, index=False)
        
    except Exception as e:
        logger.error(f"Erro no ARIMA IBOV: {e}")

if __name__ == "__main__":
    modelar_arima_ibov()
