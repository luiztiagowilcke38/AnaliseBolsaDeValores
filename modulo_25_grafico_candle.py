import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_IMAGENS, NOMES_TICKERS
from modulo_02_ferramentas import configurar_logger

def grafico_candle():
    logger = configurar_logger()
    logger.info("Gerando Gráfico de Candlestick (Simplificado com Matplotlib)...")
    
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    df['Date'] = pd.to_datetime(df['Date'])
    
    # Vamos fazer para o IBOV e VALE nos últimos 60 dias
    for ticker in ['^BVSP', 'VALE3.SA']:
        dados = df[df['Ticker'] == ticker].copy()
        dados = dados.iloc[-60:] # Últimos 60 dias
        
        fig, ax = plt.subplots(figsize=(14, 7))
        
        # Como não temos bibliotecas específicas de candle instaladas garantidas (mplfinance)
        # Vamos fazer um plot customizado com barras
        
        # Largura da barra
        width = .6
        width2 = .1
        
        up = dados[dados.Close >= dados.Open]
        down = dados[dados.Close < dados.Open]
        
        col1 = 'green'
        col2 = 'red'
        
        # Plotar linhas (High-Low)
        ax.bar(up.Date, up.High - up.Low, width2, bottom=up.Low, color=col1)
        ax.bar(up.Date, up.Close - up.Open, width, bottom=up.Open, color=col1)
        
        ax.bar(down.Date, down.High - down.Low, width2, bottom=down.Low, color=col2)
        ax.bar(down.Date, down.Open - down.Close, width, bottom=down.Close, color=col2)
        
        ax.xaxis_date()
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        plt.xticks(rotation=45)
        
        nome = NOMES_TICKERS.get(ticker, ticker)
        plt.title(f'Gráfico de Candlestick - {nome} (Últimos 60 dias)')
        plt.grid(True, alpha=0.3)
        
        arquivo_img = os.path.join(DIRETORIO_IMAGENS, f'grafico_candle_{ticker}.png')
        plt.savefig(arquivo_img)
        plt.close()
        logger.info(f"Gráfico salvo: {arquivo_img}")

if __name__ == "__main__":
    grafico_candle()
