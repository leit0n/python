#lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]  # Changed to list

# print(lista[11:16]) 

#while True:
#   input("Adiciona outro numero: ")
#   if input['q', 'quit', 'exit','Q']:
#        break
#lista.append(int(input))
#print(lista)



def ImprimeSquencia(n):
    sequencia = [0, 1]
    for i in range(1, n + 1):
        sequencia.append(sequencia[i] + sequencia[i - 1])
    return sequencia


print(ImprimeSquencia(10))
        