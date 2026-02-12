import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_IMAGENS, DIRETORIO_RESULTADOS
from modulo_02_ferramentas import configurar_logger

def modelo_heston():
    logger = configurar_logger()
    logger.info("Simulando Modelo de Heston (SDE com Volatilidade Estocástica)...")
    
    # Parâmetros típicos (difícil calibrar sem Options, usando valores razoáveis de mercado)
    # dS = mu*S*dt + sqrt(v)*S*dW1
    # dv = kappa*(theta - v)*dt + xi*sqrt(v)*dW2
    # corr(dW1, dW2) = rho
    
    mu = 0.15 # Tendência anual
    kappa = 2.0 # Velocidade de reversão da variância
    theta = 0.04 # Variância de longo prazo (sigma^2 = 0.2^2 = 0.04)
    xi = 0.3 # Volatilidade da volatilidade
    rho = -0.7 # Correlação negativa (efeito alavancagem)
    
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    S0 = df[df['Ticker'] == '^BVSP']['Adj Close'].iloc[-1]
    v0 = theta # Começa na média
    
    T = 14 / 252
    N = 14
    dt = T / N
    M = 500 # Simulações
    
    S = np.zeros((M, N + 1))
    v = np.zeros((M, N + 1))
    S[:, 0] = S0
    v[:, 0] = v0
    
    for t in range(1, N + 1):
        # Gerar Brownianos correlacionados
        Z1 = np.random.normal(0, 1, M)
        Z2 = np.random.normal(0, 1, M)
        # Correlacionar Z2 com Z1
        Z2 = rho * Z1 + np.sqrt(1 - rho**2) * Z2
        
        # Processo da Variância (Truncado em 0 para não ficar negativo)
        # Full Truncation scheme or Reflection
        # dv = kappa*(theta - v)*dt + xi*sqrt(v)*dW2
        vol_term = np.sqrt(np.maximum(v[:, t-1], 0))
        dv = kappa * (theta - v[:, t-1]) * dt + xi * vol_term * np.sqrt(dt) * Z2
        v[:, t] = np.maximum(v[:, t-1] + dv, 0) # Garantir não negativo
        
        # Processo do Preço
        # dS = mu*S*dt + sqrt(v)*S*dW1
        dS = mu * S[:, t-1] * dt + np.sqrt(np.maximum(v[:, t-1], 0)) * S[:, t-1] * np.sqrt(dt) * Z1
        S[:, t] = S[:, t-1] + dS
        
    # Gráfico
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 10))
    
    ax1.plot(S.T, color='blue', alpha=0.1)
    ax1.plot(S.T.mean(axis=1), color='red', linewidth=2, label='Preço Médio')
    ax1.set_title('Modelo Heston: Preços')
    ax1.grid(True)
    
    ax2.plot(np.sqrt(v.T), color='orange', alpha=0.1) # Plotar volatilidade (raiz de v)
    ax2.plot(np.sqrt(v.T).mean(axis=1), color='black', linewidth=2, label='Volatilidade Média')
    ax2.set_title('Modelo Heston: Volatilidade Estocástica')
    ax2.grid(True)
    
    arquivo_img = os.path.join(DIRETORIO_IMAGENS, 'simulacao_heston_ibov.png')
    plt.savefig(arquivo_img)
    plt.close()
    
    logger.info(f"Heston IBOV Média Final: {S[:, -1].mean():.2f}")

if __name__ == "__main__":
    modelo_heston()
