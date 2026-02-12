import pandas as pd
import numpy as np
import os
from modulo_01_configuracao import DIRETORIO_RESULTADOS
from modulo_02_ferramentas import configurar_logger

def simulacao_monte_carlo():
    logger = configurar_logger()
    logger.info("Executando Simulação de Monte Carlo Massiva (10.000 cenários)...")
    
    caminho_vol = os.path.join(DIRETORIO_RESULTADOS, 'volatilidade_ativos.csv')
    df_vol = pd.read_csv(caminho_vol)
    
    # Carregar último preço (poderíamos otimizar lendo arquivo de tratadas apenas das últimas linhas)
    from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS
    df_precos = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    
    resultados_mc = []
    
    for ticker in df_vol['Ticker'].unique():
        params = df_vol[df_vol['Ticker'] == ticker].iloc[0]
        mu = params['Retorno_Medio_Anual']
        sigma = params['Volatilidade_Historica_Anual']
        S0 = df_precos[df_precos['Ticker'] == ticker]['Adj Close'].iloc[-1]
        
        # Simulação Vetorizada direta para o passo final (T=14 dias)
        # S_T = S_0 * exp((mu - 0.5*sigma^2)*T + sigma*sqrt(T)*Z)
        T = 14 / 252
        num_simulacoes = 10000
        
        Z = np.random.normal(0, 1, num_simulacoes)
        ST = S0 * np.exp((mu - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)
        
        media = ST.mean()
        mediana = np.median(ST)
        p05 = np.percentile(ST, 5) # VaR 95% implícito
        p95 = np.percentile(ST, 95)
        
        resultados_mc.append({
            'Ticker': ticker,
            'Preco_Atual': S0,
            'MC_Media_14d': media,
            'MC_Mediana_14d': mediana,
            'MC_P5_Inferior': p05,
            'MC_P95_Superior': p95,
            'Cenario_Otimista': np.percentile(ST, 90),
            'Cenario_Pessimista': np.percentile(ST, 10)
        })
        
    df_res = pd.DataFrame(resultados_mc)
    arquivo_csv = os.path.join(DIRETORIO_RESULTADOS, 'previsao_monte_carlo.csv')
    df_res.to_csv(arquivo_csv, index=False)
    
    logger.info(f"Resultados Monte Carlo salvos em {arquivo_csv}")
    print(df_res)

if __name__ == "__main__":
    simulacao_monte_carlo()
