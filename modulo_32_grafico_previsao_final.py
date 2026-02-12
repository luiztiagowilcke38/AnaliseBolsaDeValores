import pandas as pd
import matplotlib.pyplot as plt
import os
from modulo_01_configuracao import DIRETORIO_RESULTADOS, DIRETORIO_IMAGENS
from modulo_02_ferramentas import configurar_logger

def grafico_previsao_final():
    logger = configurar_logger()
    logger.info("Gerando Gráfico de Previsão Final Comparando Modelos (IBOV)...")
    
    # Carregar resultados salvos
    caminho_arima = os.path.join(DIRETORIO_RESULTADOS, 'previsao_arima_ibov.csv')
    caminho_hw = os.path.join(DIRETORIO_RESULTADOS, 'previsao_holt_winters_ibov.csv')
    
    if os.path.exists(caminho_arima) and os.path.exists(caminho_hw):
        df_arima = pd.read_csv(caminho_arima)
        df_hw = pd.read_csv(caminho_hw)
        
        plt.figure(figsize=(14, 7))
        
        # Dados Reais
        plt.plot(pd.to_datetime(df_arima['Data']), df_arima['Real'], label='Real', color='black', linewidth=2, marker='o')
        
        # Previsão ARIMA
        plt.plot(pd.to_datetime(df_arima['Data']), df_arima['Previsao'], label='ARIMA', color='red', linestyle='--')
        
        # Previsão Holt-Winters
        plt.plot(pd.to_datetime(df_hw['Data']), df_hw['Previsao'], label='Holt-Winters', color='blue', linestyle='--')
        
        plt.title('Comparativo de Previsões - IBOVESPA (Próximas 2 Semanas)')
        plt.legend()
        plt.grid(True)
        
        arquivo_img = os.path.join(DIRETORIO_IMAGENS, 'grafico_previsao_final_comparativo.png')
        plt.savefig(arquivo_img)
        plt.close()
        logger.info(f"Gráfico salvo: {arquivo_img}")
    else:
        logger.warning("Arquivos de previsão não encontrados para gerar gráfico final.")

if __name__ == "__main__":
    grafico_previsao_final()
