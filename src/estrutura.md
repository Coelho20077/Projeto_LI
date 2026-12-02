@page estrutura Estrutura do Programa

# Ficheiros

| Ficheiro | Responsabilidade |
|----------|------------------|
| config.py | Constantes do problema: tamanho do vetor e intervalo de valores |
| leitura.py | Leitura do teclado com validação de entrada |
| operacoes.py | Cálculos das opções 1 a 6 (sem leitura nem escrita) |
| apresentacao.py | Formatação e escrita no ecrã (menu, vetores, matriz) |
| main.py | Ciclo do menu: liga a leitura, os cálculos e a apresentação |

# Princípios seguidos

- **Uma tarefa por função:** cada função faz só uma coisa e tem um nome que a descreve.
- **Separação de responsabilidades:** as funções de cálculo recebem dados e
  devolvem resultados, sem usar `input()` nem `print()`, o que permite testá-las
  automaticamente.
- **Sem valores fixos no código:** o tamanho do vetor e o intervalo de valores
  estão em config.py; as mensagens, o menu e a matriz adaptam-se a esses valores.
- **Reutilização:** ler_inteiro() serve para os valores e para o menu, e
  ler_vetor() serve para os dois vetores.
- **Menu extensível:** as opções estão na lista `OPCOES` de main.py; para
  acrescentar uma opção basta acrescentar uma entrada à lista.
