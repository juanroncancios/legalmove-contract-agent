from typing import List
from pydantic import BaseModel, Field

class ContractChangeOutput(BaseModel):
    sections_changed: List[str] = Field(
        description="Lista de identificadores o nombres de las secciones/cláusulas modificadas (ej. 'Cláusula 2 - Plazo', 'Cláusula 7 - Protección de Datos')."
    )
    topics_touched: List[str] = Field(
        description="Categorías o temas legales/comerciales afectados por los cambios (ej. 'Duración', 'Precio/Honorarios', 'Soporte', 'Confidencialidad')."
    )
    summary_of_the_change: str = Field(
        description="Descripción detallada, concisa y precisa de los cambios aplicados entre el contrato original y la enmienda."
    )