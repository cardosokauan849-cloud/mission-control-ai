import os
from pathlib import Path

from ollama import Client
from dotenv import load_dotenv

from src.telemetria import coletar
from src.alertas import avaliar

load_dotenv()

client = Client(
    host="https://ollama.com",
    headers={
        "Authorization":
        "Bearer " + os.environ.get("OLLAMA_API_KEY", "")
    }
)


def llm(prompt, system=None):
    messages = []

    if system:
        messages.append(
            {"role": "system", "content": system}
        )

    messages.append(
        {"role": "user", "content": prompt}
    )

    try:
        resposta = client.chat(
            model="gpt-oss:120b",
            messages=messages,
            stream=False
        )

        return resposta["message"]["content"]

    except Exception:
        return (
            " IA indisponível.\n"
            "Verifique sua API Key do Ollama."
        )


def load_system_prompt():
    caminho = Path("prompts/system_prompt.md")

    if caminho.exists():
        return caminho.read_text(encoding="utf-8")

    return "Você é um assistente."


class MissionEngine:

    def __init__(self):
        self.system_prompt = load_system_prompt()

    def is_ready(self):
        return True

    def status_snapshot(self):
        dados = coletar()

        return (
            f"Temperatura: {dados['temperatura']}°C\n"
            f"Energia: {dados['energia']}%\n"
            f"Buffer: {dados['buffer']}%\n"
            f"Geolocalização: {dados['geolocalizacao']}%"
        )

    def analyze(self, pergunta_usuario):

        dados = coletar()

        alertas, acoes = avaliar(dados)

        prompt = f"""
Dados da missão:

Temperatura: {dados['temperatura']}°C
Energia: {dados['energia']}%
Buffer: {dados['buffer']}%
Geolocalização: {dados['geolocalizacao']}%

Alertas:
{alertas}

Ações:
{acoes}

Pergunta:
{pergunta_usuario}
"""

        resposta_ia = llm(
            prompt,
            system=self.system_prompt
        )

        return (
            f"TELEMETRIA:\n{dados}\n\n"
            f"ALERTAS:\n{alertas}\n\n"
            f"AÇÕES:\n{acoes}\n\n"
            f"ANÁLISE DA IA:\n{resposta_ia}"
        )