import random

print("🎲 Bem-vindo ao Jogo da Adivinhação!")
print("Tente adivinhar o número entre 1 e 100.")

# O computador escolhe um número aleatório
numero_secreto = random.randint(1, 100)
tentativas = 0
acertou = False

while not acertou:
    # Usuário dá o palpite
    palpite = int(input("Digite seu palpite: "))
    tentativas += 1

    if palpite == numero_secreto:
        print(f"🎉 Parabéns! Você acertou em {tentativas} tentativas!")
        acertou = True
    elif palpite < numero_secreto:
        print("🔼 O número é maior.")
    else:
        print("🔽 O número é menor.")

print("\n✨ Jogo produzido por Pajé ✨")
