# 🤖 Automação de Leitura e Consolidação de NF-e no Outlook Web (RPA)

Projeto de automação robótica desenvolvido em Python que navega por pastas personalizadas no Outlook Web, extrai Chaves de Acesso de Nota Fiscal Eletrônica (44 dígitos) do corpo das mensagens e contabiliza os anexos em formato PDF, gerando um relatório consolidado em Excel.

## 📚 Bibliotecas e ferramentas utilizadas

As seguintes ferramentas, linguagens e bibliotecas foram utilizadas no projeto.

### Linguagens

- ![Python](https://www.python.org) - Usada em todo o processo de automatização

### Ferramentas e bibliotecas

- ![JSON](https://www.json.org/json-en.html) - Usado para configuração e armazenagem de dados

- ![Pandas](https://pandas.pydata.org) - Biblioteca Python que permite trabalhar com dados, geração de planilhas

- ![Openpyxl](https://openpyxl.readthedocs.io/en/stable/) - Extensão para a criação dos arquivos .xlsx.

- ![Playwright](https://playwright.dev) - Biblioteca Python que permite fazer automações a partir do código fonte da página, garantindo precisão na automação.

---

## 📁 Estrutura do Projeto

```text
meu-projeto-outlook/
│
├── dados_navegador/       # Pasta onde a sessão do navegador é salva (mantida vazia no Git)
├── automacao.py           # Módulo principal com a inteligência do robô
├── main.py                # Ponto de entrada do sistema (arquivo executável)
├── config.json            # Arquivo de configuração para o usuário personalizar
├── requirements.txt       # Dependências/bibliotecas do projeto
├── .gitignore             # Arquivos ignorados pelo Git
└── README.md              # Documentação do projeto

```
# ⚙️ Onde posso alterar?

Para isso, você não precisa de mexer em nenhum código Python. Toda a personalização e alteração é feita diretamente no arquivo `config.json`, abra esse arquivo e altere conforme as suas necessidades.

# ✏️ Campos editáveis:
- `nome_arquivo_saida`: Esse será o nome do arquivo Excel que será criado pelo robô.
- `lista_de_pastas`: A lista com TODOS os nomes *EXATOS* das pastas de sua caixa de entrada do Outlook, se houver letra maiúscula o nome que será colocado deverá também conter todas as letras maiúsculas.

## 🚀 Passo a Passo de Instalação e execução

1. Pré-requisitos:
- Certifique-se de ter o Python 3.8 ou superior instalado na máquina.

2. Criar e Ativar o Ambiente Virtual
- É altamente recomendado o uso de um ambiente virtual para isolar as dependências do projeto. No seu terminal, execute:

**No Windows:**
```bash
#Cria o ambiente virtual
python -m venv .venv

#Ativa o ambiente virtual
.\.venv\Scripts\activate
```

**No Linux/macOS:**
```bash
#Cria o ambiente virtual
python3 -m venv .venv

#Ativa o ambiente virtual
source .venv/bin/activate

```
3. Instalar as Dependências necessárias.

```Bash
#Instalar as bibliotecas necessárias
pip install -r requirements.txt

#Instalar o navegador Chromium do Playwright
playwright install chromium

```

4. Executando o Robô
- Após realizar toda a configuração no `config.json`, execute o arquivo principal no terminal:

```Bash

python main.py

```

```Bash
💡 Se for primeira execução, ao começar a rodar a automação, a mesma ficará travada na página inicial do Outlook para login.
Siga o passo a passo abaixo:
```

## ❓ O que fazer?

1. Faça login com a conta que deseja fazer o filtro de notas no e-mail

2. Permita pular a etapa de login para entrar

3. Feche o navegador que foi aberto

4. Rode novamente com o passo a passo para execução.

