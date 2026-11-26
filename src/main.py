## @file main.py
# @brief Programa principal: leitura do vetor e ciclo do menu.
# @details Versão inicial: a leitura com validação e o menu já funcionam;
#          as opções ainda estão por implementar.
# @author Afonso Monteiro Coelho, Diana de Oliveira Inacio,
#         Maria Margarida Sá Lima Galrão, Rebeca Gonçalves Guerreiro
# @version 0.1

from config import N, VALOR_MIN, VALOR_MAX
from leitura import ler_inteiro, ler_vetor

## Descrições das opções do menu, pela ordem do enunciado.
OPCOES = [
    "Soma da 1.ª metade com a 2.ª metade",
    "Mediana",
    "Valor(es) mais próximo(s) da média",
    "Pares primeiro, ímpares depois",
    "Contagem de pares e ímpares",
    f"Matriz 3x{N} com um segundo vetor",
]


def mostrar_menu():

    print("\n" + "=" * 15 + " MENU " + "=" * 15)
    for numero, descricao in enumerate(OPCOES, start=1):
        print(f" {numero} - {descricao}")
    print(" 0 - Sair")
    print("=" * 36)


def main():

    vetor = ler_vetor(N, VALOR_MIN, VALOR_MAX, "vetor inicial")
    print("Vetor lido:", vetor)

    while True:
        mostrar_menu()
        opcao = ler_inteiro("Opção: ", 0, len(OPCOES))

        if opcao == 0:
            print("Até à próxima!")
            break

        print(f"Opção {opcao} - ainda por implementar.")


if __name__ == "__main__":
    main()
