import sys
import os
import json
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

from langfuse import Langfuse
from langfuse import observe
from src.image_parser import parse_contract_image
from src.agents.contextualization_agent import ContextualizationAgent
from src.agents.extraction_agent import ExtractionAgent

# Inicializamos Langfuse
langfuse = Langfuse()

@observe(name="parse_original_contract")
def step_parse_original(image_path: str) -> str:
    return parse_contract_image(image_path)

@observe(name="parse_amendment_contract")
def step_parse_amendment(image_path: str) -> str:
    return parse_contract_image(image_path)

@observe(name="contextualization_agent")
def step_contextualization(original_text: str, amendment_text: str) -> str:
    agent = ContextualizationAgent()
    return agent.run(original_text, amendment_text)

@observe(name="extraction_agent")
def step_extraction(context_map: str, original_text: str, amendment_text: str):
    agent = ExtractionAgent()
    result = agent.run(context_map, original_text, amendment_text)
    return result

@observe(name="contract-analysis")
def main_pipeline(original_image_path: str, amendment_image_path: str):
    """
    Pipeline principal orquestado con spans de Langfuse para observabilidad completa.
    """
    print("🔍 Iniciando análisis de contrato con visión y multi-agente...")
    
    # 1. Parsing Multimodal de Imagen Original
    print("  📸 Parseando contrato original con GPT-4o Vision...")
    original_text = step_parse_original(original_image_path)
    
    # 2. Parsing Multimodal de Adenda
    print("  📸 Parseando enmienda/adenda con GPT-4o Vision...")
    amendment_text = step_parse_amendment(amendment_image_path)
    
    # 3. Agente 1: Contextualización
    print("  🧠 Agente 1: Mapeando estructura y correspondencia legal...")
    context_map = step_contextualization(original_text, amendment_text)
    
    # 4. Agente 2: Extracción con Validación Pydantic
    print("  ⚖️ Agente 2: Extrayendo cambios y validando esquema JSON...")
    structured_output = step_extraction(context_map, original_text, amendment_text)
    
    # Resultado estructurado
    output_json = structured_output.model_dump()
    return output_json

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("\n❌ Uso incorrecto.")
        print("Uso esperado: python main.py <path_contrato_original> <path_enmienda>")
        print("Ejemplo: python main.py data/test_contracts/documento_1__original.jpg data/test_contracts/documento_1__enmienda.jpg\n")
        sys.exit(1)
        
    orig_path = sys.argv[1]
    amend_path = sys.argv[2]
    
    final_result = main_pipeline(orig_path, amend_path)
    
    print("\n================ RESULTADO FINAL (JSON VALIDADO) ================")
    print(json.dumps(final_result, indent=2, ensure_ascii=False))
    print("=================================================================\n")
    
    # Forzar el envío de trazas a Langfuse antes de terminar
    langfuse.flush()