import os
import logging
from modulo_01_configuracao import DIRETORIO_DADOS, DIRETORIO_IMAGENS, DIRETORIO_RESULTADOS

def configurar_logger():
    """Configura o logger para imprimir no console."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    return logging.getLogger()

def criar_diretorios():
    """Cria os diretórios necessários se não existirem."""
    logger = logging.getLogger()
    for diretorio in [DIRETORIO_DADOS, DIRETORIO_IMAGENS, DIRETORIO_RESULTADOS]:
        if not os.path.exists(diretorio):
            os.makedirs(diretorio)
            logger.info(f"Diretório criado: {diretorio}")
        else:
            logger.info(f"Diretório já existe: {diretorio}")

if __name__ == "__main__":
    configurar_logger()
    criar_diretorios()
