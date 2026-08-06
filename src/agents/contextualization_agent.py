from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

class ContextualizationAgent:
    """
    Agente 1: Analiza la estructura comparada entre el contrato original y su enmienda,
    creando un mapa contextual que alinea secciones y correspondencias sin extraer cambios detallados.
    """
    def __init__(self, model_name: str = "gpt-4o"):
        self.llm = ChatOpenAI(model=model_name, temperature=0)
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", 
             "Eres un Analista Legal Senior especializado en estructura documental de contratos. "
             "Tu tarea es analizar dos textos: un Contrato Original y su Enmienda/Adenda. "
             "Debes construir un mapa contextual estructural que indique:\n"
             "1. Qué cláusulas/secciones existen en el contrato original.\n"
             "2. Qué cláusulas/secciones se mencionan o incorporan en la enmienda.\n"
             "3. La correspondencia exacta entre las secciones de ambos documentos (ej. 'Cláusula 2 del original se corresponde con la Cláusula 2 de la enmienda', o 'Cláusula 7 es nueva en la enmienda').\n"
             "4. El propósito general de cada sección.\n\n"
             "NOTA: Tu objetivo NO es detallar las diferencias específicas ni redactar resúmenes de cambio, "
             "sino entregar un MAPA DE ESTRUCTURA Y CORRESPONDENCIA claro para que el auditor pueda hacer la extracción."),
            ("human", 
             "CONTRATO ORIGINAL:\n{original_text}\n\n"
             "ENMIENDA / ADENDA:\n{amendment_text}\n\n"
             "Genera el mapa estructural comparado:")
        ])
        self.chain = self.prompt | self.llm

    def run(self, original_text: str, amendment_text: str) -> str:
        response = self.chain.invoke({
            "original_text": original_text,
            "amendment_text": amendment_text
        })
        return response.content