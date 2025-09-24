#x = 5

#y =int(5)





#marcas = ["Nike", "Adidas", "Puma"]
#print(marcas[0])

#elementos = ["Fogo", "Água", "Terra", "Ar"]
 
#for elemento in elementos:
    #print(elemento)
    
    
#print(type(x))

#print('Hello','World')


#txt = "Hello World"
#if "H" in txt:
  #print("Yes, 'H' is present.")



from os import system

lista = ["pão", "leite", "maçãs"]

while True:
    novo_item = input("Adicione o novo item (ou 'q' para sair): ")
    if novo_item.lower() in ['q', 'quit', 'exit']:
        break
    
    lista.append(novo_item)
    system('clear')
    print("A tua lista tem", len(lista), "produtos")
    for produto in lista:
        print(produto)
    print("\nDigite 'q' para sair ou continue adicionando itens...")
 


















#print(x,y)
