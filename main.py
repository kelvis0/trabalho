import random
import time


def jogar():
    # Status do Jogador
    hp_max = 100
    hp_atual = hp_max
    nivel = 1
    ataque_base = 15
    vitorias = 0

    print("--- ARENA DE GLADIADORES (TERMINAL) ---")
    nome = input("Qual o nome do seu guerreiro? ")

    while hp_atual > 0:
        # Gerar Inimigo
        inimigo_hp = 40 + (nivel * 20)
        inimigo_ataque = 5 + (nivel * 5)
        print(f"\n" + "=" * 30)
        print(f"UM NOVO DESAFIANTE APARECEU! (Nível {nivel})")

        while inimigo_hp > 0 and hp_atual > 0:
            print(f"\n{nome}: {hp_atual}/{hp_max} HP | Inimigo: {inimigo_hp} HP")
            print("1. Atacar com Espada ⚔️")
            print("2. Usar Poção de Cura ❤️")
            escolha = input("O que deseja fazer? ")

            if escolha == "1":
                dano = random.randint(ataque_base, ataque_base + 10)
                inimigo_hp -= dano
                print(f"Você golpeou o inimigo e causou {dano} de dano!")
            elif escolha == "2":
                cura = 30
                hp_atual = min(hp_max, hp_atual + cura)
                print(f"Você usou uma poção e recuperou {cura} de HP!")
            else:
                print("Você se atrapalhou e perdeu a vez!")

            # Vez do Inimigo
            if inimigo_hp > 0:
                dano_inimigo = random.randint(inimigo_ataque - 3, inimigo_ataque + 3)
                hp_atual -= dano_inimigo
                print(f"O inimigo contra-atacou! Você recebeu {dano_inimigo} de dano.")

            time.sleep(0.5)

        if hp_atual > 0:
            vitorias += 1
            nivel += 1
            ataque_base += 5
            hp_max += 20
            hp_atual = hp_max  # Recupera HP ao subir de nível
            print(f"\nVIATÓRIA! Você venceu {vitorias} lutas.")
            print(f"LEVEL UP! Sua espada agora está mais afiada (Nível {nivel}).")

            continuar = input("\nDeseja avançar para a próxima fase? (s/n): ").lower()
            if continuar != 's':
                print(f"Você se aposentou como uma lenda no Nível {nivel}!")
                break
        else:
            print(f"\nVOCÊ CAIU EM COMBATE! Pontuação final: {vitorias} vitórias.")


if __name__ == "__main__":
    jogar()