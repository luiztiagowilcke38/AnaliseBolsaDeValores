import pandas as pd
from statsmodels.tsa.stattools import adfuller, kpss
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_RESULTADOS, NOMES_TICKERS
from modulo_02_ferramentas import configurar_logger

def teste_adf(series, nome):
    """Realiza o teste Augmented Dickey-Fuller."""
    result = adfuller(series.dropna())
    return {
        'Teste': 'ADF',
        'Ticker': nome,
        'Estatística': result[0],
        'P-valor': result[1],
        'Lags': result[2],
        'Observações': result[3],
        'Crítico 1%': result[4]['1%'],
        'Crítico 5%': result[4]['5%'],
        'Estacionária': 'Sim' if result[1] < 0.05 else 'Não'
    }

def teste_kpss(series, nome):
    """Realiza o teste KPSS."""
    # Suppress warnings for kpss
    import warnings
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore")
        result = kpss(series.dropna(), regression='c', nlags="auto")
    
    return {
        'Teste': 'KPSS',
        'Ticker': nome,
        'Estatística': result[0],
        'P-valor': result[1],
        'Lags': result[2],
        'Observações': 'N/A',
        'Crítico 1%': result[3]['1%'],
        'Crítico 5%': result[3]['5%'],
        'Estacionária': 'Não' if result[1] < 0.05 else 'Sim' # H0 do KPSS é estacionariedade
    }

def analisar_estacionariedade():
    logger = configurar_logger()
    logger.info("Iniciando testes de estacionariedade...")
    
    if not os.path.exists(ARQUIVO_DADOS_TRATADOS):
        logger.error("Dados tratados não encontrados.")
        return

    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    resultados = []
    
    for ticker in df['Ticker'].unique():
        series = df[df['Ticker'] == ticker]['Adj Close']
        nome = NOMES_TICKERS.get(ticker, ticker)
        
        # Teste na série de Preços
        resultados.append(teste_adf(series, f"{nome} (Preço)"))
        
        # Teste na série de Retornos (que deve ser estacionária)
        series_ret = df[df['Ticker'] == ticker]['Retorno_Log']
        resultados.append(teste_adf(series_ret, f"{nome} (Retorno)"))
        
    df_resultados = pd.DataFrame(resultados)
    arquivo_saida = os.path.join(DIRETORIO_RESULTADOS, 'testes_estacionariedade.csv')
    df_resultados.to_csv(arquivo_saida, index=False)
    
    logger.info(f"Resultados salvos em {arquivo_saida}")
    print(df_resultados[['Ticker', 'Teste', 'P-valor', 'Estacionária']])

if __name__ == "__main__":
    analisar_estacionariedade()
