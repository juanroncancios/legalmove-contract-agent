from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from src.models import ContractChangeOutput

class ExtractionAgent:
    """
    Agente 2: Auditor Legal especializado en la identificación precisa de modificaciones,
    adiciones y eliminaciones usando el mapa contextual como guía.
    Output estructurado con Pydantic.
    """
    def __init__(self, model_name: str = "gpt-4o"):
        self.llm = ChatOpenAI(model=model_name, temperature=0).with_structured_output(ContractChangeOutput)
        
        self.prompt = ChatPromptTemplate.from_messages([
            ("system",
             "Eres un Auditor Legal especializado en Compliance y Análisis de Riesgos. "
             "Utilizando el mapa contextual estructurado y los textos originales del contrato y la enmienda, "
             "debes extraer con precisión milimétrica todas las diferencias aplicadas.\n\n"
             "Reglas de extracción:\n"
             "1. Identifica qué cláusulas cambiaron, cuáles son totalmente nuevas y cuáles fueron eliminadas.\n"
             "2. Clasifica los temas legales/comerciales involucrados.\n"
             "3. Redacta un resumen detallado y preciso que indique los valores originales versus los nuevos valores "
             "(ej. 'Plazo: extendido de 12 a 24 meses', 'Pago: incrementado de USD 12.000 a USD 15.000').\n\n"
             "Debes devolver estrictamente el esquema JSON requerido."),
            ("human",
             "MAPA CONTEXTUAL DE ESTRUCTURA:\n{context_map}\n\n"
             "CONTRATO ORIGINAL:\n{original_text}\n\n"
             "ENMIENDA / ADENDA:\n{amendment_text}\n\n"
             "Extrae las modificaciones:")
        ])
        self.chain = self.prompt | self.llm

    def run(self, context_map: str, original_text: str, amendment_text: str) -> ContractChangeOutput:
        return self.chain.invoke({
            "context_map": context_map,
            "original_text": original_text,
            "amendment_text": amendment_text
        })