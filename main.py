import json
from automacao import executavel_automacao

def carregar_configuracao():
    try:
        with open("config.json", "r", encoding="utf-8") as arquivo:
            config = json.load(arquivo)
            return config
    except FileNotFoundError:
        print("ERRO: O arquivo 'config.json', não foi encontrado na pasta do projeto. ")
        return None
    except json.JSONDecodeError:
        print("ERRO: O arquivo 'config.json' contém erros na formatação. ")
        return None

if __name__ == "__main__":
    config = carregar_configuracao()
    if config:
        print("Iniciando a automação do projeto.........")

        executavel_automacao(
            lista_pastas=config["lista_de_pastas"],
            arquivo_saida=config["nome_arquivo_saída"]
        )