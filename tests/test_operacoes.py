## @file test_operacoes.py
# @brief Testes automáticos às funções de operacoes.py.
# @details Executar a partir da pasta do projeto com:
#          python3 -m unittest discover -s tests -v
# @author Afonso Monteiro Coelho, Diana de Oliveira Inacio,
#         Maria Margarida Sá Lima Galrão, Rebeca Gonçalves Guerreiro
# @version 2.0

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import operacoes  # noqa: E402

## Vetor usado nos testes, com os resultados confirmados à mão.
VETOR = [7, 7, 8, 9, 8, 7, 6, 7, 8, 9, 8, 7, 8, 9, 7, 9, 7, 8, 8, 7]


class TestOperacoes(unittest.TestCase):
    """!
    @brief Testes às seis funcionalidades do programa.
    """

    def test_soma_metades(self):
        """Opção 1 com o vetor de teste e com um vetor de tamanho ímpar."""
        self.assertEqual(operacoes.soma_metades(VETOR),
                         [15, 14, 16, 18, 15, 16, 13, 15, 16, 16])
        self.assertEqual(operacoes.soma_metades([1, 2, 99, 3, 4]), [4, 6])

    def test_mediana(self):
        """Opção 2 com tamanho par e ímpar; o vetor não pode mudar."""
        copia = list(VETOR)
        self.assertEqual(operacoes.mediana(VETOR), 8.0)
        self.assertEqual(operacoes.mediana([10, 6, 8]), 8)
        self.assertEqual(VETOR, copia)

    def test_mais_proximos_media(self):
        """Opção 3 sem empate e com empate."""
        self.assertEqual(operacoes.mais_proximos_media(VETOR), [8])
        self.assertEqual(operacoes.mais_proximos_media([7] * 10 + [8] * 10), [7, 8])

    def test_pares_primeiro(self):
        """Opção 4: ordem mantida dentro de cada grupo."""
        self.assertEqual(operacoes.pares_primeiro(VETOR),
                         [8, 8, 6, 8, 8, 8, 8, 8, 7, 7, 9, 7, 7, 9, 7, 9, 7, 9, 7, 7])

    def test_contar_pares_impares(self):
        """Opção 5: contagens e percentagens."""
        self.assertEqual(operacoes.contar_pares_impares(VETOR), (8, 12))
        self.assertEqual(operacoes.percentagem(8, 20), 40.0)

    def test_construir_matriz(self):
        """Opção 6 com o exemplo do enunciado."""
        self.assertEqual(operacoes.construir_matriz([3, 7, 2, 5], [4, 1, 6, 2]),
                         [[3, 7, 2, 5], [4, 1, 6, 2], [4, 7, 6, 5]])


if __name__ == "__main__":
    unittest.main()
