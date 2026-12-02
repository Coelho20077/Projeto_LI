@page decisoes Decisões de Interpretação

# Validação de entrada
Todas as leituras passam por ler_inteiro(). Texto, números decimais e linhas
vazias são rejeitados, tal como valores fora do intervalo pedido. Se a entrada
terminar (Ctrl+D), o programa termina com uma mensagem, em vez de dar erro.

# Opção 1 - Soma das metades
Soma-se o elemento i da primeira metade com o elemento i da segunda metade. Se o
tamanho do vetor for ímpar, o elemento central fica de fora.

# Opção 2 - Mediana
É ordenada uma cópia do vetor com `sorted()`, para não alterar o original. Com um
número par de elementos, a mediana é a média dos dois valores centrais.

# Opção 3 - Valor mais próximo da média
Em caso de empate são mostrados todos os valores à menor distância. Valores
repetidos no vetor aparecem apenas uma vez. A média também é mostrada.

# Opção 4 - Pares primeiro
É mostrado um vetor novo; o vetor original não é alterado, para que as
restantes opções continuem a usar os valores pela ordem introduzida.

# Opção 5 - Contagem de pares e ímpares
As percentagens são mostradas com uma casa decimal.

# Opção 6 - Matriz 3x20
O enunciado não indica limites para o segundo vetor; foram aplicadas as mesmas
regras do primeiro, por coerência. Cada vez que a opção é escolhida é pedido um
novo segundo vetor.
