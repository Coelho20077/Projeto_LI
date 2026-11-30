## @file apresentacao.py
# @brief Funções que mostram informação no ecrã.
# @details Reúne a formatação da saída (menu, vetores e matrizes), separando-a
#          dos cálculos feitos em operacoes.py.
# @author Afonso Monteiro Coelho, Diana de Oliveira Inacio,
#         Maria Margarida Sá Lima Galrão, Rebeca Gonçalves Guerreiro
# @version 2.0


def formatar_vetor(vetor):
    """!
    @brief Converte um vetor em texto, no formato [a, b, c].
    @param vetor Lista de números.
    @return Texto com os valores separados por vírgulas, entre parêntesis retos.
    """
    return "[" + ", ".join(str(valor) for valor in vetor) + "]"


def mostrar_menu(opcoes):
    """!
    @brief Mostra o menu com as opções numeradas e a opção 0 para sair.
    @details O número de cada opção é calculado a partir da sua posição na
             lista; para acrescentar uma opção basta acrescentá-la à lista.
    @param opcoes Lista com as descrições das opções, pela ordem do menu.
    """
    print("\n" + "=" * 15 + " MENU " + "=" * 15)
    for numero, descricao in enumerate(opcoes, start=1):
        print(f" {numero} - {descricao}")
    print(" 0 - Sair")
    print("=" * 36)


def mostrar_matriz(matriz):
    """!
    @brief Mostra uma matriz no ecrã, com as colunas alinhadas.
    @details A largura de cada coluna é calculada a partir do maior número da
             matriz, para que o alinhamento funcione com quaisquer valores.
    @param matriz Lista de listas de números inteiros.
    """
    largura = max(len(str(valor)) for linha in matriz for valor in linha) + 1

    for linha in matriz:
        print("".join(f"{valor:{largura}d}" for valor in linha))
