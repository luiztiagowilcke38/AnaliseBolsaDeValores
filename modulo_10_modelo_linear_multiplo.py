import pandas as pd
import statsmodels.api as sm
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_RESULTADOS, NOMES_TICKERS
from modulo_02_ferramentas import configurar_logger

def regressao_linear_multipla_lags():
    logger = configurar_logger()
    logger.info("Executando Regressão Linear Múltipla com Lags...")
    
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    resultados = []
    
    for ticker in df['Ticker'].unique():
        dados = df[df['Ticker'] == ticker].copy()
        
        # Criar Lags (Preço de ontem, anteontem, etc.)
        for lag in range(1, 6):
            dados[f'Lag_{lag}'] = dados['Adj Close'].shift(lag)
            
        dados.dropna(inplace=True)
        
        X = dados[[f'Lag_{i}' for i in range(1, 6)]]
        X = sm.add_constant(X)
        y = dados['Adj Close']
        
        try:
            modelo = sm.OLS(y, X).fit()
            
            resumo = {
                'Ticker': ticker,
                'R2': modelo.rsquared,
                'AIC': modelo.aic,
                'Coef_Lag1': modelo.params['Lag_1'],
                'PVal_Lag1': modelo.pvalues['Lag_1']
            }
            resultados.append(resumo)
            
        except Exception as e:
            logger.error(f"Erro na regressão múltipla para {ticker}: {e}")
            
    df_res = pd.DataFrame(resultados)
    arquivo_csv = os.path.join(DIRETORIO_RESULTADOS, 'regressao_multipla_lags.csv')
    df_res.to_csv(arquivo_csv, index=False)
    logger.info(f"Resultados da regressão múltipla salvos em {arquivo_csv}")
    print(df_res)

if __name__ == "__main__":
    regressao_linear_multipla_lags()
