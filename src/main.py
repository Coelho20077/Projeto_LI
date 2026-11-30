## @file main.py
# @brief Programa principal: leitura do vetor e ciclo do menu.
# @details Liga as restantes partes do programa: usa leitura.py para obter os
#          dados, operacoes.py para os cálculos e apresentacao.py para mostrar
#          os resultados. Executar com: python3 src/main.py
# @author Afonso Monteiro Coelho, Diana de Oliveira Inacio,
#         Maria Margarida Sá Lima Galrão, Rebeca Gonçalves Guerreiro
# @version 2.0

from config import N, VALOR_MIN, VALOR_MAX
from leitura import ler_inteiro, ler_vetor
from apresentacao import formatar_vetor, mostrar_menu, mostrar_matriz
import operacoes


def opcao_soma_metades(vetor):
    """!
    @brief Opção 1: mostra a soma da primeira metade com a segunda metade.
    @param vetor Vetor inicial.
    """
    print("Soma das metades:", formatar_vetor(operacoes.soma_metades(vetor)))


def opcao_mediana(vetor):
    """!
    @brief Opção 2: mostra a mediana do vetor.
    @param vetor Vetor inicial.
    """
    print(f"Mediana: {operacoes.mediana(vetor):.1f}")


def opcao_mais_proximos_media(vetor):
    """!
    @brief Opção 3: mostra a média e o(s) valor(es) mais próximo(s) dela.
    @param vetor Vetor inicial.
    """
    print(f"Média: {operacoes.media(vetor):.2f}")
    print("Valor(es) mais próximo(s) da média:",
          formatar_vetor(operacoes.mais_proximos_media(vetor)))


def opcao_pares_primeiro(vetor):
    """!
    @brief Opção 4: mostra o vetor com os pares primeiro e os ímpares depois.
    @param vetor Vetor inicial (não é alterado).
    """
    print("Vetor reorganizado:", formatar_vetor(operacoes.pares_primeiro(vetor)))


def opcao_contar_pares_impares(vetor):
    """!
    @brief Opção 5: mostra a contagem e a percentagem de pares e de ímpares.
    @param vetor Vetor inicial.
    """
    pares, impares = operacoes.contar_pares_impares(vetor)
    total = len(vetor)
    print(f"Pares:   {pares} ({operacoes.percentagem(pares, total):.1f}%)")
    print(f"Ímpares: {impares} ({operacoes.percentagem(impares, total):.1f}%)")


def opcao_matriz(vetor):
    """!
    @brief Opção 6: lê um segundo vetor e mostra a matriz de 3 linhas.
    @details O segundo vetor é lido com as mesmas regras do vetor inicial.
    @param vetor Vetor inicial.
    """
    segundo = ler_vetor(len(vetor), VALOR_MIN, VALOR_MAX, "segundo vetor")
    print(f"Matriz 3x{len(vetor)}:")
    mostrar_matriz(operacoes.construir_matriz(vetor, segundo))


## Opções do menu, pela ordem do enunciado: (descrição, função a executar).
OPCOES = [
    ("Soma da 1.ª metade com a 2.ª metade", opcao_soma_metades),
    ("Mediana", opcao_mediana),
    ("Valor(es) mais próximo(s) da média", opcao_mais_proximos_media),
    ("Pares primeiro, ímpares depois", opcao_pares_primeiro),
    ("Contagem de pares e ímpares", opcao_contar_pares_impares),
    (f"Matriz 3x{N} com um segundo vetor", opcao_matriz),
]


def main():
    """!
    @brief Função principal do programa.
    @details Lê o vetor inicial e mostra o menu repetidamente até o utilizador
             escolher a opção 0. A opção escolhida é usada como índice da
             lista OPCOES.
    """
    vetor = ler_vetor(N, VALOR_MIN, VALOR_MAX, "vetor inicial")
    print("Vetor lido:", formatar_vetor(vetor))

    while True:
        mostrar_menu([descricao for descricao, _ in OPCOES])
        opcao = ler_inteiro("Opção: ", 0, len(OPCOES))

        if opcao == 0:
            print("Até à próxima!")
            break

        _, funcao = OPCOES[opcao - 1]
        funcao(vetor)


if __name__ == "__main__":
    main()
