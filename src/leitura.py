## @file leitura.py
# @brief Funções de leitura de dados do teclado com validação de entrada.
# @details Todas as leituras do programa (valores dos vetores e opção do menu)
#          passam pela função ler_inteiro(), que só devolve um valor quando a
#          entrada é válida.
# @author Afonso Monteiro Coelho, Diana de Oliveira Inacio,
#         Maria Margarida Sá Lima Galrão, Rebeca Gonçalves Guerreiro
# @version 2.0


def ler_inteiro(mensagem, minimo, maximo):
    """!
    @brief Lê um número inteiro do teclado, repetindo até ser válido.
    @details Rejeita texto, números decimais e linhas vazias (ValueError) e
             valores fora do intervalo [minimo, maximo]. Em cada caso mostra
             uma mensagem de erro e volta a pedir o valor. Se a entrada
             terminar (Ctrl+D), o programa termina de forma limpa.
    @param mensagem Texto mostrado antes de cada tentativa.
    @param minimo Valor mínimo aceite (inclusive).
    @param maximo Valor máximo aceite (inclusive).
    @return O número inteiro válido introduzido pelo utilizador.
    """
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Valor inválido! Introduza um número inteiro.")
            continue
        except EOFError:
            raise SystemExit("\nFim da entrada. Até à próxima!")

        if minimo <= valor <= maximo:
            return valor

        print(f"Valor inválido! Introduza um número entre {minimo} e {maximo}.")


def ler_vetor(tamanho, minimo, maximo, nome="vetor"):
    """!
    @brief Lê um vetor de números inteiros, validando cada valor.
    @details Reutiliza ler_inteiro() para cada posição. É usada tanto para o
             vetor inicial como para o segundo vetor da opção 6.
    @param tamanho Número de valores a ler.
    @param minimo Valor mínimo aceite em cada posição.
    @param maximo Valor máximo aceite em cada posição.
    @param nome Nome do vetor, mostrado na mensagem inicial.
    @return Lista com os valores introduzidos.
    """
    print(f"Introduza os {tamanho} valores do {nome} (entre {minimo} e {maximo}):")
    vetor = []

    for i in range(tamanho):
        vetor.append(ler_inteiro(f"  {i + 1}º valor: ", minimo, maximo))

    return vetor
