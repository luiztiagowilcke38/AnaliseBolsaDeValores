import os
import sys
import subprocess
import time

def run_module(module_name):
    print(f"\n[{time.strftime('%H:%M:%S')}] Executando {module_name}...")
    try:
        subprocess.check_call([sys.executable, module_name])
        print(f"[{time.strftime('%H:%M:%S')}] {module_name} concluído com sucesso.")
    except subprocess.CalledProcessError as e:
        print(f"[{time.strftime('%H:%M:%S')}] ERRO ao executar {module_name}: {e}")
    except Exception as e:
        print(f"Erro inesperado: {e}")

def main():
    print("--- INICIANDO ORQUESTRADOR DO PROJETO DE PREVISÃO DA BOLSA ---")
    
    modules = [
        "modulo_01_configuracao.py",
        "modulo_02_ferramentas.py",
        "modulo_03_coleta_dados.py",
        "modulo_04_tratamento_dados.py",
        "modulo_05_estatistica_descritiva.py",
        "modulo_06_teste_estacionariedade.py",
        "modulo_07_autocorrelacao.py",
        "modulo_08_decomposicao_sazonal.py",
        "modulo_09_modelo_linear_simples.py",
        "modulo_10_modelo_linear_multiplo.py",
        "modulo_11_arima_ibovespa.py",
        "modulo_12_arima_vale.py",
        "modulo_13_arima_petrobras.py",
        "modulo_14_arima_itau.py",
        "modulo_15_suavizacao_exponencial.py",
        "modulo_16_calculo_volatilidade.py",
        "modulo_17_movimento_browniano_geometrico.py",
        "modulo_18_discretizacao_euler_maruyama.py",
        "modulo_19_simulacao_monte_carlo.py",
        "modulo_20_modelo_ornstein_uhlenbeck.py",
        "modulo_21_modelo_heston.py",
        "modulo_22_previsao_curto_prazo.py",
        "modulo_23_previsao_medio_prazo.py",
        "modulo_24_tabela_resultados_numericos.py",
        "modulo_25_grafico_candle.py",
        "modulo_26_grafico_linha_tendencia.py",
        "modulo_27_grafico_retornos.py",
        "modulo_28_grafico_volatilidade.py",
        "modulo_29_grafico_comparativo.py",
        "modulo_30_grafico_simulacoes_paths.py",
        "modulo_31_grafico_distribuicao_retornos.py",
        "modulo_32_grafico_previsao_final.py"
    ]
    
    for module in modules:
        if os.path.exists(module):
            run_module(module)
        else:
            print(f"AVISO: Módulo {module} não encontrado.")
            
    print("\n--- ORQUESTRAÇÃO CONCLUÍDA ---")
    print("Verifique a pasta 'resultados' e 'imagens' para os outputs.")

if __name__ == "__main__":
    main()
