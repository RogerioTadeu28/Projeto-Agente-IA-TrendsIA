# P0 — Resumidor Inteligente de Textos

## 1. Descrição

Aplicação desenvolvida em Python que utiliza um modelo de linguagem (LLM) para produzir resumos objetivos e organizados a partir de textos fornecidos pelo usuário.

O projeto integra a LLM institucional disponibilizada pela SOFTEX, por meio de uma API compatível com a interface da OpenAI.

## 2. Objetivo

Facilitar a compreensão de textos extensos, identificando e preservando suas informações mais importantes.

## 3. Tecnologias utilizadas

- Python 3.13
- API institucional da SOFTEX
- Cliente Python OpenAI
- python-dotenv
- Docker
- Pytest

## 4. Pré-requisitos

Para execução local:

- Python 3.13 ou superior.
- Ambiente virtual Python.
- Dependências declaradas em `requirements.txt`.

Para execução institucional:

- Acesso ao ambiente Devel da SOFTEX.
- Docker para construção da imagem.
- Imagem Docker exportada no formato `.tar`.

## 5. Instalação local

1. Clone o repositório:

   ```bash
   git clone https://github.com/RogerioTadeu28/Projeto-Agente-IA-TrendsIA.git
   ```

2. Acesse a pasta do projeto:

   ```bash
   cd Projeto-Agente-IA-TrendsIA/P0-Resumidor-LLM
   ```

3. Crie um ambiente virtual:

   ```bash
   python -m venv .venv
   ```

4. Ative o ambiente virtual no Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

5. Instale as dependências:

   ```bash
   python -m pip install -r requirements.txt
   ```

## 6. Configuração

Crie um arquivo `.env` na raiz do projeto, utilizando o `.env.example` como referência.

Configure as variáveis:

```env
OPENAI_BASE_URL=https://llm-internal.softex:9001/v1
OPENAI_API_KEY=anything
OPENAI_MODEL=qwen3.5:9b-q4_K_M
```

A URL e as configurações acima correspondem à LLM institucional utilizada no projeto.

**Importante:** o acesso à LLM institucional é realizado pelo ambiente Devel da SOFTEX. A execução local pelo terminal permite testar a aplicação, mas não possui acesso direto ao serviço institucional.

Não publique arquivos com credenciais ou configurações privadas no GitHub.

## 7. Execução local

Na raiz do projeto, execute:

```bash
python -m src.app
```

A aplicação solicita um texto pelo terminal e apresenta o resumo retornado pela LLM.

## 8. Execução no Devel

Para utilizar a LLM institucional, a aplicação é executada em um container Docker no ambiente Devel.

A entrada textual é configurada por meio da variável de ambiente `P0_INPUT`.

Exemplo:

```env
P0_INPUT=Texto que será enviado para resumo.
```

As demais variáveis de ambiente necessárias à comunicação com a LLM também devem ser configuradas no portal Devel.

Após iniciar o container, o resultado da execução pode ser consultado na opção **Logs** do painel.

A execução institucional utiliza entrada por variável de ambiente e apresenta a resposta nos Logs, conforme orientação do instrutor para aplicações executadas no Devel.

## 9. Construção da imagem Docker

Na raiz do projeto, execute:

```bash
sudo docker build --platform linux/amd64 -t resumidor-p0:1.0 .
```

Para exportar a imagem:

```bash
sudo docker save --platform linux/amd64 -o resumidor-p0.tar resumidor-p0:1.0
```

O arquivo `.tar` gerado deve ser enviado ao portal Devel.

## 10. Testes automatizados

Para executar os testes:

```bash
python -m pytest -v
```

## 11. Estrutura do projeto

```text
P0-Resumidor-LLM/
├── src/
│   ├── __init__.py
│   ├── app.py
│   └── client.py
├── tests/
│   └── test_cliente.py
├── .env.example
├── .gitignore
├── .dockerignore
├── Dockerfile
├── requirements.txt
├── README.md
└── RELATORIO_EXECUCAO.md
```

## 12. Status

Projeto P0 — Resumidor Inteligente de Textos.

Execução institucional validada no ambiente Devel da SOFTEX.