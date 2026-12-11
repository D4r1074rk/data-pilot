
import os
import json
from dotenv import load_dotenv
from openai import OpenAI

import tools

# Carregar chave da API
load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# Definir as ferramentas disponíveis para a IA
ferramentas = [
    {
        "type": "function",
        "function": {
            "name": "calcular_receita",
            "description": "Calcula o faturamento total dos pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "contar_pedidos",
            "description": "Conta a quantidade de pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_ticket_medio",
            "description": "Calcula o ticket médio dos pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "contar_clientes",
            "description": "Conta os clientes únicos que realizaram pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_taxa_cancelamento",
            "description": "Calcula a porcentagem de pedidos cancelados.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "categoria_maior_faturamento",
            "description": "Identifica a categoria com maior faturamento entre os pedidos concluídos e retorna seu faturamento.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }

]



# Relacionar os nomes das ferramentas às funções Python
funcoes = {
    "calcular_receita": tools.calcular_receita,
    "contar_pedidos": tools.contar_pedidos,
    "calcular_ticket_medio": tools.calcular_ticket_medio,
    "contar_clientes": tools.contar_clientes,
    "calcular_taxa_cancelamento": tools.calcular_taxa_cancelamento,
    "categoria_maior_faturamento": tools.categoria_maior_faturamento
}



def responder(pergunta):
    # Instruir a IA sobre como responder
    mensagens = [
        {
            "role": "system",
            "content": (
                "Você é o assistente de análise de vendas do Data Pilot. "
                "Responda sempre em português. "
                "Quando precisar de números sobre as vendas, utilize "
                "as ferramentas disponíveis. Nunca invente valores. "
                "Explique os resultados de forma clara e objetiva."
            )
        },
        {
            "role": "user",
            "content": pergunta
        }
    ]

    # Solicitar à IA que analise a pergunta
    resposta = client.chat.completions.create(
        model="openrouter/free",
        messages=mensagens,
        tools=ferramentas,
        tool_choice="auto"
    )

    mensagem = resposta.choices[0].message

    # Executar as ferramentas solicitadas pela IA
    if mensagem.tool_calls:
        mensagens.append(mensagem)

        for chamada in mensagem.tool_calls:
            nome_funcao = chamada.function.name
            argumentos = json.loads(chamada.function.arguments or "{}")

            if nome_funcao in funcoes:
                resultado = funcoes[nome_funcao](**argumentos)
            else:
                resultado = {"erro": "Ferramenta não encontrada."}

            mensagens.append({
                "role": "tool",
                "tool_call_id": chamada.id,
                "content": json.dumps(resultado, ensure_ascii=False)
            })

        # Enviar os resultados para a IA formular a resposta
        resposta_final = client.chat.completions.create(
            model="openrouter/free",
            messages=mensagens
        )

        return resposta_final.choices[0].message.content

    # Caso não seja necessário chamar uma ferramenta
    return mensagem.content
