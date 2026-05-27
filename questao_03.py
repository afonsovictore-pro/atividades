soma = 0
while True: 
    num = int(input("Digite um número: "))
    soma += num
    if num == 0:
        break
    if num < 0:
        continue
    if soma > 100:
        break