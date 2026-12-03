import os
from google import genai

client = genai.Client(
    api_key="AQ.Ab8RN6KSz4uoTjomEv2WkY6VDCftU3rpnUcTvW-LlSXJRBn5XA",
)

generation_config = {
    'max_output_tokens': 65536,
    'thinking_level': 'medium',
}

interaction = client.interactions.create(
    model='models/gemini-3.8-flash',
    input="Ты — технический ассистент. Отвечай кратко и структурированно.Назови 3 главных преимущества использования пайтон в разработке.",
    generation_config=generation_config,
)

print(interaction.output_text)
