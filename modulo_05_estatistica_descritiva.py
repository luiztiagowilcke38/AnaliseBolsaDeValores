import pandas as pd
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_RESULTADOS, NOMES_TICKERS
from modulo_02_ferramentas import configurar_logger

def gerar_estatistica_descritiva():
    """Gera estatísticas descritivas dos retornos."""
    logger = configurar_logger()
    
    if not os.path.exists(ARQUIVO_DADOS_TRATADOS):
        logger.error(f"Arquivo de dados tratados não encontrado: {ARQUIVO_DADOS_TRATADOS}")
        return

    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    
    logger.info("Calculando estatísticas descritivas...")
    
    estatisticas = []
    
    tickers_unicos = df['Ticker'].unique()
    
    for ticker in tickers_unicos:
        df_ticker = df[df['Ticker'] == ticker]
        retornos = df_ticker['Retorno_Log']
        
        desc = retornos.describe()
        skewness = retornos.skew()
        kurtosis = retornos.kurtosis()
        
        stats = {
            'Ticker': ticker,
            'Nome': NOMES_TICKERS.get(ticker, ticker),
            'Contagem': desc['count'],
            'Média': desc['mean'],
            'Desvio Padrão': desc['std'],
            'Mínimo': desc['min'],
            '25%': desc['25%'],
            '50% (Mediana)': desc['50%'],
            '75%': desc['75%'],
            'Máximo': desc['max'],
            'Assimetria (Skewness)': skewness,
            'Curtose (Kurtosis)': kurtosis
        }
        estatisticas.append(stats)
    
    df_stats = pd.DataFrame(estatisticas)
    
    arquivo_saida = os.path.join(DIRETORIO_RESULTADOS, 'estatistica_descritiva_retornos.csv')
    df_stats.to_csv(arquivo_saida, index=False)
    
    logger.info(f"Estatísticas salvas em {arquivo_saida}")
    
    # Exibir formatado no console
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', 1000)
    print("\n--- Resumo Estatístico dos Retornos Logarítmicos ---")
    print(df_stats[['Ticker', 'Média', 'Desvio Padrão', 'Assimetria (Skewness)', 'Curtose (Kurtosis)']])

if __name__ == "__main__":
    gerar_estatistica_descritiva()
