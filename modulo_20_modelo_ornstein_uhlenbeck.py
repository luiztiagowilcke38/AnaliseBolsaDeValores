import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_IMAGENS
from modulo_02_ferramentas import configurar_logger

def modelo_ornstein_uhlenbeck():
    logger = configurar_logger()
    logger.info("Simulando Processo de Ornstein-Uhlenbeck (Reversão à Média)...")
    
    # Usaremos IBOV como exemplo
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    ticker = '^BVSP'
    dados = df[df['Ticker'] == ticker]['Adj Close'].values
    
    if len(dados) == 0:
        logger.error("Dados do IBOV não encontrados.")
        return
        
    # Calibração simples (estimativa)
    # dx = theta * (mu - x) * dt + sigma * dW
    # Regressão de x_{t+1} contra x_t para encontrar parâmetros
    
    x_t = dados[:-1]
    x_t1 = dados[1:]
    
    # x_{t+1} = alpha + beta*x_t + epsilon
    # mu_ou = alpha / (1 - beta)
    # theta = -ln(beta) / dt
    
    from scipy.stats import linregress
    slope, intercept, _, _, _ = linregress(x_t, x_t1)
    
    dt = 1/252
    theta = -np.log(slope) / dt
    mu_ou = intercept / (1 - slope)
    epsilon = x_t1 - (intercept + slope * x_t)
    sigma_ou = np.std(epsilon) / np.sqrt((1 - np.exp(-2*theta*dt)) / (2*theta)) # Aproximação
    
    logger.info(f"Parâmetros OU calibrados para {ticker}: Theta={theta:.4f}, Mu={mu_ou:.2f}, Sigma={sigma_ou:.4f}")
    
    # Simulação para 14 dias
    N = 14
    M = 100
    S0 = dados[-1]
    
    S = np.zeros((M, N + 1))
    S[:, 0] = S0
    
    for t in range(1, N + 1):
        Z = np.random.normal(0, 1, M)
        exp_minus_theta = np.exp(-theta * dt)
        
        # Solução exata discretizada
        # X_{t+1} = X_t * e^{-theta*dt} + mu * (1 - e^{-theta*dt}) + sigma * sqrt((1 - e^{-2theta*dt}) / 2theta) * Z
        
        term_drift = S[:, t-1] * exp_minus_theta + mu_ou * (1 - exp_minus_theta)
        term_diffusion = sigma_ou * np.sqrt((1 - np.exp(-2*theta*dt)) / (2*theta)) * Z
        
        S[:, t] = term_drift + term_diffusion
        
    plt.figure(figsize=(10, 6))
    plt.plot(S.T, color='green', alpha=0.1)
    plt.plot(S.T.mean(axis=1), color='black', linewidth=3, label='Média OU')
    plt.axhline(y=mu_ou, color='orange', linestyle='--', label='Média de Longo Prazo')
    plt.title(f'Ornstein-Uhlenbeck: {ticker}')
    plt.legend()
    plt.grid(True)
    
    arquivo_img = os.path.join(DIRETORIO_IMAGENS, 'simulacao_ornstein_uhlenbeck.png')
    plt.savefig(arquivo_img)
    plt.close()

if __name__ == "__main__":
    modelo_ornstein_uhlenbeck()
