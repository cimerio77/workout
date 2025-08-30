from datetime import datetime

from sqlalchemy import String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column

from workout_api.categorias.models import CategoriaModel
from workout_api.centro_treinamento.models import CentroTreinamentoModel
from workout_api.contrib.models import BaseModel


class AtletaModel(BaseModel):
    table_name = "atletas"
    pk_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(50), nullable=False)
    cpf: Mapped[str] = mapped_column(String(11), nullable=False)
    idade: Mapped[int] = mapped_column(nullable=False)
    peso: Mapped[float] = mapped_column(nullable=False)
    altura: Mapped[float] = mapped_column(nullable=False)
    sexo: Mapped[str] = mapped_column(String(1), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False)
    categoria: Mapped[CategoriaModel] = relationship(back_populates="atletas")
    categoria_id: Mapped[int] = mapped_column(ForeignKey("categorias.id"))
    centro_treinamento: Mapped[CentroTreinamentoModel] = relationship(back_populates="atletas")
    centro_treinamento_id: Mapped[int] = mapped_column(ForeignKey("centros_treinamento.id"))