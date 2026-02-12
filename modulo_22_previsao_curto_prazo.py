import pandas as pd
import numpy as np
import os
from modulo_01_configuracao import DIRETORIO_RESULTADOS
from modulo_02_ferramentas import configurar_logger

def previsao_curto_prazo():
    logger = configurar_logger()
    logger.info("Gerando Previsão de Curto Prazo (5 Dias)...")
    
    # Carregar previsões de diferentes modelos
    try:
        df_arima = pd.read_csv(os.path.join(DIRETORIO_RESULTADOS, 'previsao_arima_ibov.csv'))
        df_hw = pd.read_csv(os.path.join(DIRETORIO_RESULTADOS, 'previsao_holt_winters_ibov.csv'))
        df_mc = pd.read_csv(os.path.join(DIRETORIO_RESULTADOS, 'previsao_monte_carlo.csv'))
    except FileNotFoundError:
        logger.error("Arquivos de resultados necessários não encontrados.")
        return

    # Focar nos primeiros 5 dias
    df_curto = pd.DataFrame()
    df_curto['Data'] = df_arima['Data'].iloc[:5]
    df_curto['ARIMA'] = df_arima['Previsao'].iloc[:5]
    df_curto['Holt_Winters'] = df_hw['Previsao'].iloc[:5]
    
    # Monte Carlo é um valor único (média final), então não temos a série temporal diária salva no CSV resumo
    # Mas podemos usar a média das duas séries temporais como "Ensemble"
    df_curto['Media_Ensemble'] = (df_curto['ARIMA'] + df_curto['Holt_Winters']) / 2
    
    arquivo_saida = os.path.join(DIRETORIO_RESULTADOS, 'previsao_curto_prazo_5d.csv')
    df_curto.to_csv(arquivo_saida, index=False)
    
    logger.info(f"Previsão de Curto Prazo salva em {arquivo_saida}")
    print(df_curto)

if __name__ == "__main__":
    previsao_curto_prazo()
