from typing import Annotated

from pydantic import BaseModel, Field

from workout_api.contrib.schemas import BaseSchema


class Atleta(BaseSchema):
    nome: Annotated[str, Field(description="Nome do atleta", max_length=50)]
    cpf: Annotated[str, Field(description="CPF do atleta", max_length=11)]
    idade: Annotated[int, Field(description="Idade do atleta")]
    peso: Annotated[float, Field(description="peso do atleta")]
    altura: Annotated[float, Field(description="altura do atleta")]
    sexo: Annotated[str, Field(description="sexo do atleta", max_length=1)]