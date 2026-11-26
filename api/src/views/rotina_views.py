"""Esquemas Pydantic (entrada/saída) usados para validação das rotas da API."""
from pydantic import BaseModel, Field, ConfigDict, model_validator
from datetime import datetime
from typing import Optional, Literal

# Valores aceitos para o campo de recorrência
Recorrencia = Literal["unico", "diario", "semanal", "mensal"]

class CategoriaCreate(BaseModel):
    """Dados aceitos ao criar ou atualizar uma categoria."""
    nome: str = Field(..., min_length=1, max_length=80)
    cor: Optional[str] = Field(default="#6366f1")
    icone: Optional[str] = Field(default="calendar")

class CategoriaResponse(BaseModel):
    """Representação de uma categoria retornada pela API."""
    model_config = ConfigDict(from_attributes=True)

    id: int
    nome: str
    cor: str
    icone: str
    data_criacao: datetime

class EventoCreate(BaseModel):
    """Dados aceitos ao criar um evento/rotina."""
    titulo: str = Field(..., min_length=1, max_length=200)
    descricao: Optional[str] = Field(default=None, max_length=1000)
    categoria_id: int
    data_inicio: datetime
    data_fim: Optional[datetime] = None
    convidados: Optional[str] = None
    cor_personalizada: Optional[str] = None
    lembrete_minutos: Optional[int] = Field(default=0, ge=0)
    alarme_sonoro: Optional[str] = None
    recorrencia: Optional[Recorrencia] = Field(default="unico")

    @model_validator(mode="after")
    def validar_intervalo(self):
        """Garante que a data de fim não é anterior à data de início."""
        if self.data_fim and self.data_fim < self.data_inicio:
            raise ValueError("data_fim deve ser posterior ou igual a data_inicio")
        return self

class EventoUpdate(BaseModel):
    """Dados aceitos ao atualizar um evento (todos opcionais)."""
    titulo: Optional[str] = Field(default=None, max_length=200)
    descricao: Optional[str] = Field(default=None, max_length=1000)
    categoria_id: Optional[int] = None
    data_inicio: Optional[datetime] = None
    data_fim: Optional[datetime] = None
    convidados: Optional[str] = None
    cor_personalizada: Optional[str] = None
    lembrete_minutos: Optional[int] = Field(default=None, ge=0)
    alarme_sonoro: Optional[str] = None
    recorrencia: Optional[Recorrencia] = None

class EventoResponse(BaseModel):
    """Representação de um evento retornada pela API."""
    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str
    descricao: Optional[str]
    categoria_id: int
    categoria_nome: Optional[str] = None
    categoria_cor: Optional[str] = None
    data_inicio: datetime
    data_fim: Optional[datetime] = None
    convidados: Optional[str]
    cor_personalizada: Optional[str]
    lembrete_minutos: int
    alarme_sonoro: Optional[str]
    recorrencia: str
    data_criacao: datetime
