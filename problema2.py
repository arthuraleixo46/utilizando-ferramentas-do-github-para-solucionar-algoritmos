# Descrição: Agora vamos solicitar uma string e um número inteiro como entrada. Depois teremos que retornar a string repetida o número de vezes informado.


# Receber a string e o número de repetições do usuário
texto = input("Digite um texto: ")
repeticoes = int(input("Digite o número de vezes que o texto deve ser repetido: "))

# Repetir a string o número de vezes informado
resultado = texto * repeticoes

# Mostrar o resultado
print("Resultado:", resultado)
