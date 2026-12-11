
import os
from dotenv import load_dotenv
from openai import OpenAI

# Carregar as variáveis do arquivo .env
load_dotenv()

# Criar conexão com o OpenRouter
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# Enviar uma pergunta para a IA
resposta = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "user",
            "content": "Olá! Explique brevemente o que é análise de dados."
        }
    ]
)

# Exibir a resposta
print(resposta.choices[0].message.content)
