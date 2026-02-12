# Projeto de Previsão da Bolsa de Valores (B3) 📈

**Autor:** Luiz Tiago Wilcke  


## Descrição
 Um sistema completo para análise e previsão de ativos da Bolsa de Valores Brasileira (B3), utilizando métodos estatísticos avançados, séries temporais e **Equações Diferenciais Estocásticas (SDEs)**. O objetivo é prever o comportamento de preços para as próximas duas semanas (14 dias).

O projeto é modular, composto por **32 scripts Python**, cobrindo desde a coleta de dados automática até a geração de relatórios gráficos e numéricos.

## Metodologia e Modelos Matemáticos

O projeto utiliza uma abordagem híbrida combinando:

1.  **Análise de Séries Temporais Clássica**:
    *   **ARIMA (AutoRegressive Integrated Moving Average)**:
        $$ \phi(B)(1-B)^d y_t = \theta(B)\epsilon_t $$
    *   **Suavização Exponencial (Holt-Winters)**: Para capturar tendências e sazonalidades.

2.  **Modelos Estocásticos (Cálculo de Itô)**:
    *   **Movimento Browniano Geométrico (GBM)**:
        O modelo padrão para preços de ativos, assumindo log-normalidade.
        $$ dS_t = \mu S_t dt + \sigma S_t dW_t $$
        Solução analítica utilizada nas simulações:
        $$ S_t = S_0 \exp\left( (\mu - \frac{1}{2}\sigma^2)t + \sigma W_t \right) $$

    *   **Modelo de Ornstein-Uhlenbeck (Reversão à Média)**:
        Utilizado para modelar processos que tendem a voltar a uma média de longo prazo.
        $$ dx_t = \theta (\mu - x_t) dt + \sigma dW_t $$

    *   **Modelo de Heston (Volatilidade Estocástica)**:
        Considera que a volatilidade não é constante, mas segue seu próprio processo estocástico correlacionado com o preço.
        $$ dS_t = \mu S_t dt + \sqrt{v_t} S_t dW_t^S $$
        $$ dv_t = \kappa (\theta - v_t) dt + \xi \sqrt{v_t} dW_t^v $$
        Com correlação $d\langle W^S, W^v \rangle_t = \rho dt$.

3.  **Simulação de Monte Carlo**:
    Geração de 10.000 cenários futuros para estimar intervalos de confiança e Value at Risk (VaR).

## Estrutura do Projeto

Os 32 módulos estão organizados em:
*   **01-05**: Coleta, configuração e tratamento de dados.
*   **06-10**: Análise exploratória e modelos lineares.
*   **11-15**: Modelos ARIMA e ETS.
*   **16-20**: Volatilidade e Modelos Estocásticos (SDEs).
*   **21-23**: Consolidação de previsões e tabelas.
*   **24-31**: Visualização avançada (12 tipos de gráficos).
*   **32**: Orquestrador principal.

## Resultados Gerados

O sistema gera automaticamente na pasta `resultados/` e `imagens/`:
*   **Previsões de Curto e Médio Prazo** (CSV).
*   **12 Gráficos de Análise**: Candlestick, Tendência, Volatilidade, Trajetórias Estocásticas, Distribuição de Retornos, etc.
*   **Tabela Executiva** com Upside/Downside estimado via Monte Carlo.

## Como Executar

1.  Instale as dependências:
    ```bash
    pip install pandas numpy matplotlib seaborn statsmodels scipy yfinance
    ```
2.  Execute o orquestrador principal:
    ```bash
    python modulo_32_main_orchestrator.py
    ```

---
*Desenvolvido por Luiz Tiago Wilcke.*
