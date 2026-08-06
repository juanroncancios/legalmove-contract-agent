import base64
import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

def encode_image_to_base64(image_path: str) -> str:
    """Convierte una imagen local JPEG/PNG a formato Base64."""
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"No se encontró la imagen en la ruta: {image_path}")
    
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def parse_contract_image(image_path: str) -> str:
    """
    Lee una imagen escaneada de un contrato/enmienda utilizando GPT-4o Vision
    y extrae el texto completo respetando jerarquías y estructura original.
    """
    base64_image = encode_image_to_base64(image_path)
    
    # Determinamos el tipo de imagen
    extension = image_path.lower().split('.')[-1]
    media_type = "image/png" if extension == "png" else "image/jpeg"

    llm = ChatOpenAI(model="gpt-4o", temperature=0)

    system_prompt = (
        "Eres un experto en extracción OCR de alta precisión especializado en documentos legales. "
        "Tu tarea es transcribir el texto completo de la imagen del contrato o enmienda proporcionada. "
        "Mantén la estructura exacta, los números de cláusula, títulos, valores monetarios y formato original. "
        "No resumas ni omitas ningún fragmento de texto."
    )

    message = HumanMessage(
        content=[
            {"type": "text", "text": "Por favor transcribe el texto completo de esta imagen de contrato:"},
            {
                "type": "image_url",
                "image_url": {"url": f"data:{media_type};base64,{base64_image}"}
            }
        ]
    )

    response = llm.invoke([SystemMessage(content=system_prompt), message])
    return response.content