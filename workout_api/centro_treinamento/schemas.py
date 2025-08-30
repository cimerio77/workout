from typing import Annotated

from pydantic import Field

from workout_api.contrib.schemas import BaseSchema


class CentroTreinamento(BaseSchema):
    nome: Annotated[str, Field(description="Nome do centro de treinamento", max_length=20)]
    endereco: Annotated[str, Field(description='Endereco do CT', max_length=30)]
    proprietario: Annotated[str, Field(description='Nome do Proprietario', max_length=30)]