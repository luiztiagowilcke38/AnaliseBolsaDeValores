import pandas as pd
import os
from modulo_01_configuracao import DIRETORIO_RESULTADOS
from modulo_02_ferramentas import configurar_logger

def previsao_medio_prazo():
    logger = configurar_logger()
    logger.info("Gerando Previsão de Médio Prazo (Duas Semanas - 14 Dias)...")
    
    # Carregar previsões
    tickers_map = {
        '^BVSP': 'previsao_arima_ibov.csv',
        'VALE3.SA': 'previsao_arima_vale.csv',
        'PETR4.SA': 'previsao_arima_petrobras.csv',
        'ITUB4.SA': 'previsao_arima_itau.csv'
    }
    
    resultados_globais = []
    
    for ticker, arquivo in tickers_map.items():
        caminho = os.path.join(DIRETORIO_RESULTADOS, arquivo)
        if os.path.exists(caminho):
            df = pd.read_csv(caminho)
            df['Ticker'] = ticker
            resultados_globais.append(df)
        else:
            logger.warning(f"Previsão não encontrada para {ticker}")
            
    if resultados_globais:
        df_final = pd.concat(resultados_globais)
        
        arquivo_saida = os.path.join(DIRETORIO_RESULTADOS, 'previsao_medio_prazo_14d_todos.csv')
        df_final.to_csv(arquivo_saida, index=False)
        logger.info(f"Consolidado salvo em {arquivo_saida}")
        print(df_final.head(10))

if __name__ == "__main__":
    previsao_medio_prazo()
