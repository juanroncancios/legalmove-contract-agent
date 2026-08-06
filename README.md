# LegalMove: Agente Autónomo de Comparación de Contratos

Sistema Multi-Agente con IA de Visión para la comparación automática entre contratos originales y sus enmiendas/adendas. Desarrollado para escalar la productividad del equipo de Compliance legal.

## 🏗️ Arquitectura del Sistema

```text
[Imágenes JPG/PNG]
│
├── (Contrato Original) ──► GPT-4o Vision ──► Texto Original
└── (Enmienda/Adenda)   ──► GPT-4o Vision ──► Texto Enmienda
│
▼
[Agente 1: Contextualización]
│ (Mapa Contextual Estructural)
▼
[Agente 2: Extracción]
│
▼
[Validación Pydantic]
│
▼
JSON Final Estructurado
Justificación de Decisiones Técnicas
¿Por qué dos agentes en lugar de uno solo?

Separación de Responsabilidades: Un solo prompt monolítico tiende a omitir detalles o confundir cláusulas cuando los documentos son extensos. El Agente 1 actúa como un cartógrafo que alinea y empareja las secciones de ambos textos sin sesgo de extracción. El Agente 2 actúa como un auditor legal enfocado exclusivamente en detectar variaciones sobre el mapa estructurado del Agente 1, eliminando alucinaciones y falsos positivos.

¿Por qué GPT-4o para el Parsing de Visión?

Las imágenes de documentos legales pueden presentar formatos complejos, tipografías variables e interlineados ajustados. GPT-4o Multimodal garantiza un OCR con comprensión contextual de la estructura, jerarquía y numeración de cláusulas.

Validación Pydantic:

Garantiza un contrato estricto de datos con campos tipados (sections_changed, topics_touched, summary_of_the_change), asegurando que la salida sea 100% consumible por APIs y bases de datos sin fallos de parsing en producción.

Trazabilidad con Langfuse:

Permite auditar cada paso (Vision Parsing, Agente 1, Agente 2), medir tiempos de respuesta, consumo de tokens por paso y facilitar el debugging ante posibles fallas.

🚀 Setup e Instalación
Clonar el repositorio:

Bash
git clone [https://github.com/tu-usuario/legalmove-contract-agent.git](https://github.com/tu-usuario/legalmove-contract-agent.git)
cd legalmove-contract-agent
Instalar dependencias:

Bash
pip install -r requirements.txt
Configurar variables de entorno:
Crea un archivo .env basado en .env.example y agrega tus API Keys:

Fragmento de código
OPENAI_API_KEY=sk-...
LANGFUSE_PUBLIC_KEY=pk-lf-...
LANGFUSE_SECRET_KEY=sk-lf-...
LANGFUSE_HOST=[https://cloud.langfuse.com](https://cloud.langfuse.com)
🛠️ Guía de Ejecución Rápida
Ejecuta el pipeline pasando las rutas del contrato original y su enmienda:

Bash
python main.py data/test_contracts/documento_1__original.jpg data/test_contracts/documento_1__enmienda.jpg
