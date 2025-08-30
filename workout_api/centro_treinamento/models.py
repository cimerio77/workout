from datetime import datetime

from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy.testing.schema import mapped_column

from workout_api.atleta.models import AtletaModel
from workout_api.atleta.schemas import Atleta
from workout_api.contrib.models import BaseModel


class CentroTreinamentoModel(BaseModel):
    table_name = "centros_treinamento"
    pk_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(50), nullable=False)
    endereco: Mapped[str] = mapped_column(String(60), nullable=False)
    proprietario: Mapped[str] = mapped_column(String(30), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False)
    atleta: Mapped[AtletaModel] = relationship(back_populates="centro_treinamento")