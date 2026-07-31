# Importação das bibliotecas.
from playwright.sync_api import sync_playwright, Playwright
import re
import pandas as pd
# Apelido para playwright

def executavel_automacao(lista_pastas, arquivo_saida="E-mails.xlsx"):
    relatorio = []                                          #Variável para armazenar todas as informações em forma de dicionário e coloca-las dentro da planilha.
    with sync_playwright() as pw:
    #O prefixo "sync" garante que o código funcionará de forma síncrona, de cima para baixo da esquerda para a direita.

        chrome = pw.chromium                                    #Define navegador padrão do playwright
        navegador = chrome.launch_persistent_context(user_data_dir="./dados_navegador",headless=False)       #Inicializa o navegador com uma nova aba armazenando dados dentro da pasta dados_navegador dentro do projeto.
        pagina = navegador.pages[0]                             #Ao abrir sempre abre a página já aberta anteriormente
        pagina.goto("https://outlook.live.com/mail/")           # Indica qual site deve ir após abrir a página 

        #Pega o nome da primeira pasta definida para utilizar como âncora para evitar a quebra do código.
        primeira_pasta = lista_pastas[0]

        #Ancora para verificar se a pasta está disponível para continuar a automação.
        pasta_ancora = pagina.get_by_role("treeitem").filter(has_text=primeira_pasta)
        
        #O código fica congelado enquanto a pasta não aparecer na tela.
        pasta_ancora.wait_for(state="visible", timeout=0)

        #for percorre cada pasta que esteja dentro do vetor "Lista_pastas"
        for nome in lista_pastas:
            total_chaves = 0
            total_anexos = 0
            #Busca dentro do HTML o "role = 'treeitem' ", buscando dentro dese role, o nome de cada pasta.
            pasta_alvo = pagina.get_by_role("treeitem").filter(has_text=nome)  
            pasta_alvo.click()
            pagina.wait_for_timeout(3000)                           #Aguarda um tempo de 3000ms para a pasta que contém os e-mails carregar.
            lista_email = pagina.get_by_role("option").all()        #cria uma lista de e-mails
            emails_processados = set()                              #Cria uma "caixa" mutável que não deixa entrar duplicidade.
        
            #for percorre todos os e-mails dentro da pasta atual do código.
            for email in lista_email:

                identificador = email.inner_text()                  #Variável serve para identificar os textos de titulos já "limpos" do e-mail                  
                if identificador not in emails_processados:
                    emails_processados.add(identificador)           
                    email.click()
                    pagina.wait_for_timeout(500)                    #Tempo  de segurança para o processamento de todos os e-mails aparecerem

                    #Busca dentro do HTML o corpo da mensagem do e-mail.
                    localizador = pagina.locator('[data-test-id="mailMessageBodyContainer"]')       
                    #Limpa a mensagem do texto, mantendo somente o texto
                    mensagem_texto = localizador.inner_text()

                    #Criação de pesquisa através de regras do regex, para procurar especificamente as chaves de acessos.
                    chaves_encontradas = re.findall(r"\b\d{44}\b", mensagem_texto)
                    #\b = "espaço/inicio/fim", \d = digitos {44} = quantidade caracteres.
                    #re.findall retorna uma lista de strings.
                    quantidade_chaves = len(chaves_encontradas)         #Conta a quantidade de strings presente na lista.
                    total_chaves += quantidade_chaves
                    pagina.wait_for_timeout(500)
                    #Define um local de procura de anexos a partir de um "label" do HTML
                    local_de_procura = pagina.get_by_label("anexos de arquivo")

                    if local_de_procura.is_visible():

                        #Utiliza um encadeamento com o "local de procura" para definir com exatidão onde encontrar os anexos do e-mail.
                        lista_anexos = local_de_procura.get_by_role("option")

                        #Cria uma regra para definir a contagem de somente os arquivos que são .pdf
                        anexos_pdfs = lista_anexos.filter(has_text=".pdf")
                        qtd_anexos = anexos_pdfs.count()
                        total_anexos += qtd_anexos
                    else: 
                        qtd_anexos = 0
                    #Através de todas as informações no loop, adiciona as mesmas na variavel criada no ínicio. Por meio de um dicionário.
            relatorio.append({
            "Pasta": nome,
            "Título": identificador,
            "Quantidade Chaves": total_chaves,
            "Quantidade Anexos":  total_anexos
            })

        navegador.close()
        #Cria um dataframe que é uma estrutura parecida com uma planilha do excel, através dos dicionários armazenados em "relatorio"
        data = pd.DataFrame(relatorio) 
        #Utiliza os dados armazenados em forma de "tabela" da 'data' e exporta para um arquivo Excel
        data.to_excel(arquivo_saida, index = False, engine="openpyxl")
        #index = False, indica para não ser criado a numeração de linhas padrão do pandas na planilha.
        # engine especifica a biblioteca interna do pandas para realizar a ação.
