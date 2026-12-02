# Operações sobre um Vetor de Inteiros

Trabalho de grupo da Unidade Curricular de **Laboratórios de Informática**
(Universidade da Beira Interior, 2026/2027).

O programa pede ao utilizador 20 números inteiros entre 6 e 20, com validação de
entrada, e apresenta um menu com seis operações sobre esses valores:

1. Soma, elemento a elemento, da primeira metade com a segunda metade;
2. Mediana dos elementos do vetor;
3. Valor(es) mais próximo(s) da média (todos, em caso de empate);
4. Pares primeiro e ímpares depois, mantendo a ordem original;
5. Contagem de pares e ímpares, com percentagem;
6. Matriz 3x20 a partir de um segundo vetor.

A opção 0 termina o programa.

## Grupo

| Número | Nome |
|:------:|------|
| 57826 | Afonso Monteiro Coelho |
| 58079 | Diana de Oliveira Inacio |
| 58426 | Maria Margarida Sá Lima Galrão |
| 58189 | Rebeca Gonçalves Guerreiro |

## Estrutura do repositório

```
├── src/               código-fonte e páginas da documentação
│   ├── main.py            ciclo do menu (ponto de entrada)
│   ├── config.py          tamanho do vetor e intervalo de valores
│   ├── leitura.py         leitura com validação de entrada
│   ├── operacoes.py       cálculos das opções 1 a 6
│   ├── apresentacao.py    escrita no ecrã
│   └── *.md               páginas da documentação (Doxygen)
├── tests/             testes automáticos (unittest)
├── relatorio/         relatório técnico em LaTeX (modelo da UBI)
├── Doxyfile           configuração do Doxygen
└── logo.png           logótipo usado na documentação
```

## Como usar

Requisitos: Python 3, Doxygen e LaTeX (pdflatex e bibtex).

```bash
# executar o programa
python3 src/main.py

# correr os testes
python3 -m unittest discover -s tests -v

# gerar a documentação (fica em docs/html/index.html)
git clone --depth 1 https://github.com/jothepro/doxygen-awesome-css.git /tmp/awesome
cp /tmp/awesome/doxygen-awesome.css /tmp/awesome/doxygen-awesome-sidebar-only.css .
doxygen Doxyfile

# compilar o relatório
cd relatorio
pdflatex relatorio-projeto.tex && bibtex relatorio-projeto
pdflatex relatorio-projeto.tex && pdflatex relatorio-projeto.tex
```
