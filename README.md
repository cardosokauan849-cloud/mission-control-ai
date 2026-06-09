#  Mission Control AI – EnviroSat

## Integrantes

- Kauan Cardoso dos Santos – RM: 568385 – Turma: 1CCPR
- Pedro Tahan Lopes da Conceição – RM: 567397 – Turma: 1CCPR

## O que o projeto faz

O sistema simula a operação de um satélite ambiental responsável pelo monitoramento de queimadas. Através de dados simulados de telemetria, a aplicação identifica situações críticas e utiliza IA generativa para interpretar os eventos em linguagem natural.

## Persona atendida

Operador de centro de controle ambiental responsável por apoiar brigadas de combate a incêndios.

## Tecnologias utilizadas

- Python 3.10+
- Ollama Cloud
- Rich
- Prompt Toolkit
- Python Dotenv
- PyFiglet

## Problema resolvido

Detectar queimadas rapidamente e auxiliar órgãos ambientais na tomada de decisão.

## Quem paga pela solução?

Modelo híbrido envolvendo órgãos governamentais e instituições ambientais.

## Métrica de impacto

Monitoramento de aproximadamente 500 mil hectares de áreas protegidas por ano.

## Modelo de negócio

Dado-como-serviço para instituições públicas.

## Como executar

1. Instale as dependências:
pip install -r requirements.txt

2. Crie o arquivo .env

3. Adicione:
OLLAMA_API_KEY=sua_chave

4. Execute:
python main.py