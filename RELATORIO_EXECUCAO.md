# Relatório de Execução — P0 Resumidor Inteligente de Textos

## 1. Identificação do projeto

- **Projeto:** Resumidor Inteligente de Textos
- **Etapa:** P0 — Básico
- **Linguagem:** Python 3.13
- **Modelo utilizado:** qwen3.5:9b-q4_K_M
- **Ambiente de execução:** Devel — SOFTEX

## 2. Objetivo do teste

Verificar o funcionamento da aplicação Python integrada à LLM institucional da SOFTEX, desde o recebimento do texto até a apresentação do resumo gerado.

## 3. Ambiente de execução

A aplicação foi empacotada em uma imagem Docker e disponibilizada no ambiente Devel.

- **Imagem:** resumidor-p0:1.0
- **Formato de exportação:** Docker TAR
- **Arquitetura:** linux/amd64
- **Porta configurada no Devel:** 8080
- **Identificação do container:** 406

## 4. Entrada utilizada

Texto enviado por meio da variável de ambiente `P0_INPUT`:

> A inteligência artificial está transformando diversos setores da sociedade. Na educação, permite personalizar o ensino e apoiar estudantes. Nas empresas, automatiza tarefas, melhora processos e auxilia na tomada de decisões. Entretanto, seu uso exige responsabilidade, segurança e atenção à qualidade das informações.

## 5. Saída obtida

Resumo retornado pela LLM institucional:

> A inteligência artificial transforma diversos setores, como educação e negócios, automatizando tarefas, otimizando processos e auxiliando na tomada de decisões. Contudo, seu uso deve ser acompanhado de responsabilidade, segurança e atenção à qualidade das informações.

## 6. Resultado da execução

**Resultado: SUCESSO**

Foi possível executar a aplicação no ambiente Devel, estabelecer comunicação com a LLM institucional, enviar o texto de entrada e receber o resumo correspondente.

A saída foi apresentada nos Logs do container.

## 7. Conclusão

O teste demonstrou o funcionamento do núcleo da solução proposto para o P0, contemplando o processamento de uma entrada textual por uma aplicação Python e a apresentação da resposta produzida por um modelo de linguagem.

A execução institucional ocorreu no ambiente Devel, utilizando variável de ambiente para fornecer o texto de entrada e os Logs para visualizar a resposta, conforme orientação do instrutor da disciplina.