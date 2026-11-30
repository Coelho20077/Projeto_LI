## @file operacoes.py
# @brief Cálculos e operações sobre vetores (opções 1 a 6 do menu).
# @details As funções deste ficheiro não leem do teclado nem escrevem no ecrã:
#          recebem os dados e devolvem o resultado. Nenhuma altera o vetor que
#          recebe. Funcionam para vetores de qualquer tamanho, e não apenas
#          para N = 20.
# @author Afonso Monteiro Coelho, Diana de Oliveira Inacio,
#         Maria Margarida Sá Lima Galrão, Rebeca Gonçalves Guerreiro
# @version 2.0


def soma_metades(vetor):
    """!
    @brief Soma, elemento a elemento, a primeira metade do vetor com a segunda.
    @details O resultado tem metade do tamanho do vetor. Se o tamanho for
             ímpar, o elemento central fica de fora.
    @param vetor Lista de números.
    @return Lista com as somas.
    """
    metade = len(vetor) // 2
    inicio_segunda = metade + len(vetor) % 2

    return [vetor[i] + vetor[inicio_segunda + i] for i in range(metade)]


def mediana(vetor):
    """!
    @brief Calcula a mediana dos elementos do vetor.
    @details Ordena uma cópia do vetor com sorted(), para não alterar o
             original. Se o número de elementos for par, a mediana é a média
             dos dois valores centrais.
    @param vetor Lista de números (não vazia).
    @return A mediana do vetor.
    """
    ordenado = sorted(vetor)
    meio = len(ordenado) // 2

    if len(ordenado) % 2 == 0:
        return (ordenado[meio - 1] + ordenado[meio]) / 2
    return ordenado[meio]


def media(vetor):
    """!
    @brief Calcula a média aritmética dos elementos do vetor.
    @param vetor Lista de números (não vazia).
    @return A média do vetor.
    """
    return sum(vetor) / len(vetor)


def mais_proximos_media(vetor):
    """!
    @brief Identifica o(s) valor(es) do vetor mais próximo(s) da média.
    @details Calcula a menor distância de um valor à média e devolve todos os
             valores a essa distância (empates). Cada valor aparece uma só vez,
             pela ordem em que surge no vetor.
    @param vetor Lista de números (não vazia).
    @return Lista com os valores mais próximos da média.
    """
    m = media(vetor)
    menor_distancia = min(abs(valor - m) for valor in vetor)

    proximos = []
    for valor in vetor:
        if abs(valor - m) == menor_distancia and valor not in proximos:
            proximos.append(valor)

    return proximos


def e_par(valor):
    """!
    @brief Indica se um número inteiro é par.
    @param valor Número inteiro.
    @return True se o número for par, False caso contrário.
    """
    return valor % 2 == 0


def pares_primeiro(vetor):
    """!
    @brief Reorganiza o vetor com os valores pares primeiro e os ímpares depois.
    @details Mantém a ordem original dentro de cada grupo. É criada uma lista
             nova; o vetor original não é alterado.
    @param vetor Lista de números inteiros.
    @return Lista reorganizada.
    """
    pares = [valor for valor in vetor if e_par(valor)]
    impares = [valor for valor in vetor if not e_par(valor)]

    return pares + impares


def contar_pares_impares(vetor):
    """!
    @brief Conta os valores pares e os valores ímpares do vetor.
    @param vetor Lista de números inteiros.
    @return Tuplo (número de pares, número de ímpares).
    """
    pares = sum(1 for valor in vetor if e_par(valor))

    return pares, len(vetor) - pares


def percentagem(parte, total):
    """!
    @brief Calcula a percentagem que uma parte representa num total.
    @param parte Quantidade parcial.
    @param total Quantidade total (maior do que zero).
    @return Percentagem, entre 0 e 100.
    """
    return parte / total * 100


def construir_matriz(vetor1, vetor2):
    """!
    @brief Constrói uma matriz de 3 linhas a partir de dois vetores.
    @details A 1.ª linha é o primeiro vetor, a 2.ª linha é o segundo vetor e a
             3.ª linha é o maior dos dois valores de cada coluna.
    @param vetor1 Primeiro vetor.
    @param vetor2 Segundo vetor, com o mesmo tamanho do primeiro.
    @return Matriz, representada como uma lista de 3 listas.
    """
    maiores = [max(a, b) for a, b in zip(vetor1, vetor2)]

    return [list(vetor1), list(vetor2), maiores]
