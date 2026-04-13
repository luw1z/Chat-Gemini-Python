# Chat com Gemini em Python

Script simples para testar a API do Gemini no terminal.
Você digita uma mensagem e recebe a resposta da IA.

## Requisitos

* Python 3
* Biblioteca `google-genai`

## Instalação

```bash
pip install google-genai
```

## Configuração

Defina sua API Key como variável de ambiente.

No Windows (PowerShell):

```bash
setx GEMINI_API_KEY "sua_chave_aqui"
```

Reabra o terminal depois disso.

## Como usar

```bash
python treino.py
```

Digite sua pergunta e pressione Enter.
Para encerrar, use `sair`.

## Observações

* O uso gratuito tem limite de requisições.
* Evite chamadas em sequência muito rápida.
* Não inclua sua API Key diretamente no código.

## Objetivo

Projeto feito para prática de integração com API e uso básico de IA em Python.

