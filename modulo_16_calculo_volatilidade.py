import pandas as pd
import numpy as np
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_RESULTADOS
from modulo_02_ferramentas import configurar_logger

def calcular_volatilidade():
    logger = configurar_logger()
    logger.info("Calculando Volatilidade Histórica e EWMA...")
    
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    
    resultados = []
    
    for ticker in df['Ticker'].unique():
        dados = df[df['Ticker'] == ticker].copy()
        retornos = dados['Retorno_Log']
        
        # Volatilidade Histórica (anualizada)
        # 252 dias úteis
        vol_historica = retornos.std() * np.sqrt(252)
        
        # Volatilidade EWMA (Exponentially Weighted Moving Average)
        # Lambda comum para diário = 0.94 (RiskMetrics)
        lambda_param = 0.94
        var_ewma = retornos.ewm(alpha=(1 - lambda_param)).var()
        vol_ewma_atual = np.sqrt(var_ewma.iloc[-1]) * np.sqrt(252)
        
        resultados.append({
            'Ticker': ticker,
            'Volatilidade_Historica_Anual': vol_historica,
            'Volatilidade_EWMA_Atual': vol_ewma_atual,
            'Retorno_Medio_Diario': retornos.mean(),
            'Retorno_Medio_Anual': retornos.mean() * 252
        })
        
    df_res = pd.DataFrame(resultados)
    arquivo_csv = os.path.join(DIRETORIO_RESULTADOS, 'volatilidade_ativos.csv')
    df_res.to_csv(arquivo_csv, index=False)
    
    logger.info(f"Volatilidades salvas em {arquivo_csv}")
    print(df_res)

if __name__ == "__main__":
    calcular_volatilidade()
