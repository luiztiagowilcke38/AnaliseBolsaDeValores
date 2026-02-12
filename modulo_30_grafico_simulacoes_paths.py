import pandas as pd
import matplotlib.pyplot as plt
import os
from modulo_01_configuracao import DIRETORIO_RESULTADOS, DIRETORIO_IMAGENS
from modulo_02_ferramentas import configurar_logger

def grafico_trajetorias():
    logger = configurar_logger()
    logger.info("Gerando Gráfico das Trajetórias Simuladas (Euler-Maruyama)...")
    
    caminho_traj = os.path.join(DIRETORIO_RESULTADOS, 'trajetorias_euler_maruyama.csv')
    if not os.path.exists(caminho_traj):
        logger.error("Arquivo de trajetórias não encontrado.")
        return
        
    df_traj = pd.read_csv(caminho_traj)
    
    plt.figure(figsize=(12, 6))
    
    # Plotar os primeiros 100 caminhos
    for col in df_traj.columns[:100]:
        plt.plot(df_traj[col], color='blue', alpha=0.1)
        
    # Média
    plt.plot(df_traj.mean(axis=1), color='red', linewidth=3, label='Média')
    
    plt.title('Simulação de Caminhos (Euler-Maruyama) - IBOV')
    plt.xlabel('Dias')
    plt.ylabel('Preço')
    plt.legend()
    plt.grid(True)
    
    arquivo_img = os.path.join(DIRETORIO_IMAGENS, 'grafico_simulacoes_paths_ibov.png')
    plt.savefig(arquivo_img)
    plt.close()
    logger.info(f"Gráfico salvo: {arquivo_img}")

if __name__ == "__main__":
    grafico_trajetorias()
