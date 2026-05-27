
import random
secreto = random.randint(1, 10)
chances = 5
print(secreto)
while chances > 0:
    palpite = int(input("Adivinhe o número (1 a 10): "))
    if palpite >10:
        continue
    chances -= 1
    if secreto == palpite: 
        print("Você acertou o numero, parabens")
        break
        
