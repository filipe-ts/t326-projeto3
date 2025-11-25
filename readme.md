# Como instalar as dependências do projeto (pt-BR)

Este repositório oferece duas formas de instalar as dependências Python:

- Usando Poetry (recomendado)
- Usando pip com o arquivo requirements.txt

Observação: o projeto foi testado com Python 3.13 (veja o arquivo .python-version). Use, no mínimo, Python 3.10 e abaixo de 3.14.

## 1) Instalação com Poetry (recomendado)

Pré-requisitos:
- Python instalado (3.10 ≤ versão < 3.14). 
- Poetry instalado. Se ainda não tiver o Poetry:
  - macOS/Linux: `curl -sSL https://install.python-poetry.org | python3 -`
  - Windows (PowerShell): `(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -`

Passos:
1. Clone o repositório e entre na pasta do projeto.
2. Crie/ative o ambiente virtual via Poetry e instale as dependências:
   - Instalar no ambiente gerenciado pelo Poetry:
     - `poetry install`
   - Para executar comandos dentro do ambiente virtual do Poetry, você pode usar:
     - `poetry shell` (abre um shell ativado)
     - ou prefixar comandos com `poetry run`, por exemplo: `poetry run python -m pip --version`

3. (Opcional) Instalar dependências de desenvolvimento (formatadores/linters) — já vêm configuradas no pyproject:
   - `poetry install --with dev`

4. (Opcional) Jupyter/Lab: já estão nas dependências. Para abrir:
   - `poetry run jupyter lab`

5. (Opcional) Pre-commit hooks:
   - `poetry run pre-commit install`

## 2) Instalação com pip e requirements.txt

Se preferir não usar o Poetry, você pode usar o arquivo `requirements.txt`.

Passos:
1. Crie e ative um ambiente virtual (recomendado):
   - macOS/Linux:
     - `python3 -m venv .venv`
     - `source .venv/bin/activate`
   - Windows (PowerShell):
     - `py -m venv .venv`
     - `.venv\\Scripts\\Activate.ps1`

2. Atualize o pip e instale as dependências:
   - `python -m pip install --upgrade pip`
   - `pip install -r requirements.txt`

3. (Opcional) Para abrir o Jupyter Lab:
   - `jupyter lab`

## Dicas e solução de problemas

- Conflitos de versão do Python: se estiver usando pyenv/asdf, selecione a versão 3.13 (ou compatível) antes de instalar as dependências.
- No macOS com chips Apple, algumas bibliotecas (ex.: TensorFlow) podem exigir versões específicas do Python e do pip. Verifique mensagens do instalador.
- Em redes corporativas, pode ser necessário configurar variáveis de proxy para instalar pacotes.

## Estrutura relevante

- `pyproject.toml`: lista as dependências gerenciadas pelo Poetry.
- `requirements.txt`: lista as dependências para instalação via pip.
- `.python-version`: sugere a versão do Python utilizada no projeto.

Se tiver dúvidas, abra uma issue ou entre em contato.
