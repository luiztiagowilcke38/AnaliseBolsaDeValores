import pandas as pd
import numpy as np
import os
from modulo_01_configuracao import ARQUIVO_DADOS_BRUTOS, ARQUIVO_DADOS_TRATADOS
from modulo_02_ferramentas import configurar_logger

def tratar_dados():
    """Limpa os dados e calcula os retornos logarítmicos."""
    logger = configurar_logger()
    
    if not os.path.exists(ARQUIVO_DADOS_BRUTOS):
        logger.error(f"Arquivo de dados brutos não encontrado: {ARQUIVO_DADOS_BRUTOS}")
        return

    logger.info("Lendo dados brutos...")
    df = pd.read_csv(ARQUIVO_DADOS_BRUTOS)
    
    # Conversão da coluna Date para datetime
    df['Date'] = pd.to_datetime(df['Date'])
    
    # Ordenar por Ticker e Data
    df.sort_values(by=['Ticker', 'Date'], inplace=True)
    
    # Verificação de Nulos
    nulos_antes = df.isnull().sum().sum()
    if nulos_antes > 0:
        logger.warning(f"Encontrados {nulos_antes} valores nulos. Realizando preenchimento (ffill).")
        df.ffill(inplace=True) # Forward fill
        df.dropna(inplace=True) # Remove remanescentes no início
    
    # Cálculo de Retorno Simples e Logarítmico
    # O cálculo deve ser feito agrupado por ticker
    df['Retorno_Simples'] = df.groupby('Ticker')['Adj Close'].pct_change()
    df['Retorno_Log'] = np.log(df['Adj Close'] / df.groupby('Ticker')['Adj Close'].shift(1))
    
    # Remover as primeiras linhas que ficam NaN após o cálculo do retorno
    df.dropna(subset=['Retorno_Log'], inplace=True)
    
    # Salvar dados tratados
    df.to_csv(ARQUIVO_DADOS_TRATADOS, index=False)
    logger.info(f"Dados tratados salvos em: {ARQUIVO_DADOS_TRATADOS}")
    logger.info(f"Total de registros: {len(df)}")
    print(df.head())

if __name__ == "__main__":
    tratar_dados()
