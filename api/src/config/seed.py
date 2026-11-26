"""Categorias padrão e semeadura do banco (fonte única de verdade)."""
from sqlalchemy.orm import Session
from ..models.rotina_model import Categoria

# Categorias criadas na primeira execução do sistema.
CATEGORIAS_PADRAO = [
    {"nome": "Estudos", "cor": "#5f7f52", "icone": "livro"},
    {"nome": "Serviços Domésticos", "cor": "#b08945", "icone": "casa"},
    {"nome": "Trabalho", "cor": "#47633c", "icone": "maleta"},
]


def semear_categorias(db: Session) -> None:
    """Insere as categorias padrão que ainda não existirem no banco."""
    for dados in CATEGORIAS_PADRAO:
        existe = db.query(Categoria).filter(Categoria.nome == dados["nome"]).first()
        if not existe:
            db.add(Categoria(**dados))
    db.commit()
