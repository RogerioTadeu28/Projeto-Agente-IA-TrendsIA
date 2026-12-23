
import os
import openai
from openai import OpenAI
from dotenv import load_dotenv

# Carrega as variáveis de ambiente
load_dotenv()

# Configurações da LLM institucional
API_URL = os.getenv(
    "OPENAI_BASE_URL",
    "https://llm-internal.softex:9001/v1"
)

API_KEY = os.getenv("OPENAI_API_KEY", "anything")

MODEL = os.getenv(
    "OPENAI_MODEL",
    "qwen3.5:9b-q4_K_M"
)

TIMEOUT = 300


def gerar_resumo(texto):
    """
    Envia um texto para a LLM institucional e retorna seu resumo.
    """

    # 1. Validar o texto recebido
    if not texto or not texto.strip():
        raise ValueError("O texto não pode estar vazio.")

    # 2. Criar o cliente da API institucional
    try:
        client = OpenAI(
            base_url=API_URL,
            api_key=API_KEY,
            http_client=openai.DefaultHttpxClient(verify=False),
            timeout=TIMEOUT,
        )

        # 3. Enviar a solicitação ao modelo
        resposta = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Você é um assistente especializado em resumir textos. "
                        "Produza um resumo objetivo, claro e organizado, "
                        "preservando as informações mais importantes. "
                        "Não invente informações que não estejam no texto."
                    )
                },
                {
                    "role": "user",
                    "content": texto
                }
            ]
        )

        # 4. Extrair o resumo
        resumo = resposta.choices[0].message.content

        if not resumo or not resumo.strip():
            raise RuntimeError(
                "A LLM não retornou um resumo válido."
            )

        return resumo.strip()

    except openai.APITimeoutError as erro:
        raise RuntimeError(
            "Tempo de conexão esgotado. Tente novamente."
        ) from erro

    except openai.APIConnectionError as erro:
        raise RuntimeError(
            "Não foi possível conectar à LLM institucional. "
            "Verifique se a aplicação está sendo executada no Devel."
        ) from erro

    except openai.APIStatusError as erro:
        raise RuntimeError(
            f"Erro HTTP {erro.status_code} na comunicação com a LLM."
        ) from erro

    except openai.APIError as erro:
        raise RuntimeError(
            "Ocorreu um erro durante a comunicação com a LLM."
        ) from erro
