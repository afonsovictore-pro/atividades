
# quando o usuario digita um numero par o continue pula o print
# quando é um numero impar o print é realizado
cont = 5
while cont > 0: 
    num = int(input("Digite um número inteiro: "))
    cont -= 1
    if num % 2 == 0: 
        continue
    print(f'{num} é um número ímpar')

