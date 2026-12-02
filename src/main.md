@mainpage Operações sobre um Vetor de Inteiros

Programa desenvolvido para a Unidade Curricular de **Laboratórios de Informática**
da Universidade da Beira Interior (2026/2027).

# Objetivo

O programa pede ao utilizador 20 números inteiros entre 6 e 20 (com validação de
entrada), guarda-os num vetor e apresenta um menu com as seguintes opções:

| Opção | Funcionalidade |
|:-----:|----------------|
| 1 | Soma, elemento a elemento, da primeira metade com a segunda metade |
| 2 | Mediana dos elementos do vetor |
| 3 | Valor(es) mais próximo(s) da média (todos, em caso de empate) |
| 4 | Pares primeiro e ímpares depois, mantendo a ordem original |
| 5 | Contagem de pares e ímpares, com percentagem |
| 6 | Matriz 3x20 a partir de um segundo vetor |
| 0 | Sair |

# Como executar

    python3 src/main.py

Testes automáticos:

    python3 -m unittest discover -s tests -v

# Organização do código

O código está dividido em cinco ficheiros, descritos em @ref estrutura.

# Mais informação

- @subpage estrutura
- @subpage decisoes

# Autores

| Número | Nome |
|:------:|------|
| 57826 | Afonso Monteiro Coelho |
| 58079 | Diana de Oliveira Inacio |
| 58426 | Maria Margarida Sá Lima Galrão |
| 58189 | Rebeca Gonçalves Guerreiro |
