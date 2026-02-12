import pandas as pd
import os
from modulo_01_configuracao import DIRETORIO_RESULTADOS
from modulo_02_ferramentas import configurar_logger

def tabela_resultados_numericos():
    logger = configurar_logger()
    logger.info("Gerando Tabela Final de Resultados Numéricos...")
    
    # Vamos criar um resumo executivo
    # Ticker | Preço Atual | Previsão 14d (ARIMA) | Previsão 14d (Monte Carlo) | Volatilidade | Tendência
    
    caminho_mc = os.path.join(DIRETORIO_RESULTADOS, 'previsao_monte_carlo.csv')
    caminho_vol = os.path.join(DIRETORIO_RESULTADOS, 'volatilidade_ativos.csv')
    caminho_medio = os.path.join(DIRETORIO_RESULTADOS, 'previsao_medio_prazo_14d_todos.csv')
    
    if not (os.path.exists(caminho_mc) and os.path.exists(caminho_vol) and os.path.exists(caminho_medio)):
        logger.error("Arquivos bases não encontrados.")
        return

    df_mc = pd.read_csv(caminho_mc).set_index('Ticker')
    df_vol = pd.read_csv(caminho_vol).set_index('Ticker')
    df_medio = pd.read_csv(caminho_medio)
    
    resumo = []
    
    for ticker in df_mc.index:
        dados_mc = df_mc.loc[ticker]
        dados_vol = df_vol.loc[ticker] if ticker in df_vol.index else None
        
        # Pegar último valor da previsão ARIMA (14º dia)
        prev_arima_final = None
        if ticker in df_medio['Ticker'].values:
            subset = df_medio[df_medio['Ticker'] == ticker]
            if not subset.empty:
                prev_arima_final = subset['Previsao'].iloc[-1]
        
        item = {
            'Ativo': ticker,
            'Preço Atual': dados_mc['Preco_Atual'],
            'Volatilidade (Anual)': f"{dados_vol['Volatilidade_Historica_Anual']:.2%}" if dados_vol is not None else 'N/A',
            'Previsão 14d (ARIMA)': f"{prev_arima_final:.2f}" if prev_arima_final else 'N/A',
            'Previsão 14d (Monte Carlo Mean)': f"{dados_mc['MC_Media_14d']:.2f}",
            'Cenário Otimista (90%)': f"{dados_mc['Cenario_Otimista']:.2f}",
            'Cenário Pessimista (10%)': f"{dados_mc['Cenario_Pessimista']:.2f}",
            'Upside/Downside (MC)': f"{(dados_mc['MC_Media_14d'] / dados_mc['Preco_Atual'] - 1):.2%}"
        }
        resumo.append(item)
        
    df_resumo = pd.DataFrame(resumo)
    arquivo_saida = os.path.join(DIRETORIO_RESULTADOS, 'tabela_final_executiva.csv')
    df_resumo.to_csv(arquivo_saida, index=False)
    
    logger.info(f"Tabela Executiva Salva em {arquivo_saida}")
    print("\n--- Tabela Final de Resultados ---")
    print(df_resumo.to_string())

if __name__ == "__main__":
    tabela_resultados_numericos()
