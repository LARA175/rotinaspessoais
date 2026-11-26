"""Ponto de entrada da aplicação: cria tabelas, categorias padrão e sobe o servidor."""
import os
import sys
from pathlib import Path

caminho_api = Path(__file__).resolve().parent
sys.path.insert(0, str(caminho_api))

from dotenv import load_dotenv
load_dotenv(dotenv_path=caminho_api / '.env')

from src.config.database import engine, Base, SessionLocal
from src.config.seed import semear_categorias
from src.models.rotina_model import Categoria, Evento  # noqa: F401 (registra os modelos)

if __name__ == "__main__":
    # Cria todas as tabelas definidas nos modelos (caso ainda não existam)
    Base.metadata.create_all(bind=engine)

    # Insere as categorias padrão na primeira execução
    db = SessionLocal()
    try:
        semear_categorias(db)
    finally:
        db.close()

    import uvicorn
    # Lê a porta a partir da variável de ambiente PORTA
    porta = int(os.getenv("PORTA", 3000))
    print(f"Servidor Python (FastAPI + Uvicorn) rodando na porta {porta}")
    uvicorn.run("src.app:app", host="0.0.0.0", port=porta, reload=True)
