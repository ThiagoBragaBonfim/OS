import os
#funções
def titulo(texto):
  print("-"*50)
  print(" "*8,texto.upper())
  print("-"*50)

def linha():
   print("-"*50)

def mostrar_pasta():
   indicador = 0
   for itens in (os.listdir(pasta)):
            indicador += 1
            print(indicador,"-",itens)
   linha()



# caminho da pasta que sera modificada
lista_de_endereco = ["/code/python/os","/code/python","/code","/code/web_site","/code/arduino","/code/web_site/arduncode","/code/python/os/projeto_arquivo",]
print("1-Ver lista de endereços")
print("2-Digitar endereço")
opcao = int(input(">>>  "))

if opcao == 1:
    while True:
        indice = -1
        for enderecos in lista_de_endereco:
            indice += 1
            print(indice,"-",enderecos)
        linha()
        num_endereco = int(input("Informe o numero do endereço desejado: "))

        if 0 <= num_endereco < len(lista_de_endereco):
            endereco = lista_de_endereco[num_endereco]
            c = "c:"
            pasta = os.path.join(c,endereco)
            print("Endereço encontrado")
            break
        else:
            print("Endereço invalido")
            linha()


if opcao == 2:
    while True:
        pasta = input("Informe o endereço: c:")
        c = "c:"
        pasta = os.path.join(c,pasta)
        if os.path.exists(pasta):
            print("endereço Encontrado")
            break
        else:
            print("Endereço não encontrado")

while True:
    pasta = pasta
    titulo("Gerenciador de Arquivos")
    print("Pasta atual:",pasta)
    print("O Que você deseja fazer? ")
    print("1-Criar nova pasta")
    print("2-Excluir pasta (em manutenção)")
    print("3-Renomear pasta")
    print("4-Verificar pasta")
    print("5-Abrir pasta")
    print("6-Mudar caminho")
    print("7-Abrir cmd")
    print(f"8-Abrir {pasta} no VScode")
    print("0-Sair")
    linha()
    opcao = int(input(">>>   "))
    #fechar programa
    
    if opcao == 0:
       print("Programa fechado")
       break
    #criar pasta

    if opcao == 1:
       titulo("Criar pasta")
       nome_nova_pasta = input("Qual será o nome da pasta?: ")
       criar_pasta = os.path.join(pasta,nome_nova_pasta)
       os.mkdir(criar_pasta)
       print("Pasta criada com sucesso!!!")
       mostrar_pasta()


    # excluir pasta
    if opcao == 2:
        titulo("Em Manutenção!!!")


    #renomear pasta
    if opcao == 3:
       titulo("renomear pasta")
       mostrar_pasta()
       nome_antigo_pasta = input('Informe o nome da pasta que deseja renomear: ')
       nome_novo_pasta =input('Informe o novo nome da pasta: ') 

       antigo = os.path.join(pasta,nome_antigo_pasta)
       novo = os.path.join(pasta,nome_novo_pasta)


       if os.path.isdir(antigo):
          os.rename(antigo,novo) 
          print("Pasta renomeada com sucesso!")
          linha()
          mostrar_pasta()
 
    #Verificar Pasta
    if opcao == 4:
        titulo("Verificar pasta")
        mostrar_pasta()
        print("A pasta possui",len(os.listdir(pasta)),"itens") 

    #abrir pasta
    if opcao == 5:
        titulo("Abrir pasta")
        os.startfile(pasta)

    #mudar caminho    
    if opcao == 6:
        titulo("Mudar Caminho")
        print("Pasta atual:",pasta)
        lista_de_endereco = lista_de_endereco
        print("1-Ver lista de endereços")
        print("2-Digitar endereço")
        opcao = int(input(">>>  "))
        if opcao == 1:
            while True:
                indice = -1
                for enderecos in lista_de_endereco:
                    indice += 1
                    print(indice,"-",enderecos)
                linha()
                num_endereco = int(input("Informe o numero do endereço desejado: "))
                if 0<= num_endereco < len(lista_de_endereco):
                    endereco = lista_de_endereco[num_endereco]
                    c = "c:"
                    pasta = os.path.join(c,endereco)
                    print("Endereço encontrado")
                    break
                else:
                    print("Endereço inválido")


        if opcao == 2:
            while True:
                print("Pasta atual:",pasta)
                pasta = input("Informe o endereço: c:")
                c = "c:"
                pasta = os.path.join(c,pasta)
                if os.path.exists(pasta):
                    print("endereço Encontrado")
                    print("Pasta atual:",pasta)
                    break
                else:
                    print("Endereço não encontrado")
    #abrir cmd         
    if opcao == 7:
        titulo("Abrir Cmd")
        os.system(f'start cmd /k "cd/d {pasta}')
    # abrir pasta no vscode
    if opcao == 8:
        titulo("Abrir pasta no VScode")
        print(f"Abrndo pasta {pasta} no VS code")
        os.system(f"code {pasta}")
        
  