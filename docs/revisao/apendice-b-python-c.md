# Apêndice B — Python e C: comparativo (revisão)

## Explicando sem pressa

Python e C foram feitos para prioridades diferentes. Python quer que você escreva rápido e pense no problema; C quer que você controle a máquina e obtenha desempenho. Aprender C é, em boa parte, descobrir o que Python esconde: tipos fixos, memória manual e compilação.

As diferenças não são "melhor ou pior". São trade-offs. Saber qual escolher depende do que você precisa: prototipar rápido ou controlar cada byte.

## Conceitos essenciais

**Execução.** C é compilado para código de máquina nativo; roda direto e é rápido, mas exige compilar e gera binário por plataforma. Python compila para bytecode e interpreta numa máquina virtual; roda direto, porém mais lento.

**Tipagem — dois eixos.** Dinâmica × estática responde *quando* o tipo é definido: em execução (Python) ou na compilação (C). Forte × fraca responde *quão rígida* é a mistura: Python recusa `"5" + 3`; C converte muita coisa sozinho.

**Inteiros.** Python usa precisão arbitrária; C usa tamanho fixo e pode estourar. `2000000000 + 2000000000` vira negativo em `int`.

**Divisão.** Em Python 3, `/` sempre dá float. Em C, divisão entre inteiros trunca. Para obter 3,5 em C, use `7 / 2.0`.

**Sintaxe.** C declara tipos, usa chaves e ponto e vírgula. A indentação é só estilo. Python usa indentação como parte da sintaxe.

**Entrada e saída.** Python usa `input` e `print`; C usa `scanf` com `&` e `printf` com especificadores. Em C, limite o tamanho da string lida.

**Coleções.** Lista Python cresce, mistura tipos e verifica índice. Array C tem tamanho fixo, tipo único e nenhuma verificação; crescer exige `malloc`/`realloc` e cópia.

**Memória.** Python tem coletor de lixo. C exige `free` para cada `malloc`; esquecer gera vazamento.

## Erros comuns

- Achar que "tipagem forte" é o mesmo que "tipagem estática".
- Esperar que `7/2` dê 3,5 em C.
- Usar `scanf("%s")` sem limite e estourar o buffer.
- Acessar índice inválido em C e esperar um erro.
- Esquecer o `free`.

## O que as questões cobram

1. **O que é execução híbrida.** Compilar para bytecode e interpretar em uma máquina virtual.
2. **Dinâmica × estática.** O tipo pertence ao valor em execução ou à variável na compilação.
3. **Forte × fraca.** Recusa conversões implícitas ou permite muitas conversões silenciosas.
4. **Por que `7/2` difere.** Python produz float; C faz divisão inteira.
5. **Por que inteiros estouram em C.** Porque têm tamanho fixo; Python cresce conforme necessário.
6. **Ler nome e idade.** Em C, `scanf("%49s")` e `scanf("%d", &idade)`.
7. **Crescer uma coleção.** `append` em Python; realocar e copiar em C.
8. **Acessar índice inválido.** Python levanta `IndexError`; C tem comportamento indefinido.
9. **Quem libera memória.** O coletor de lixo em Python; o programador em C.
10. **Escolher linguagem por cenário.** Protótipo → Python; driver/hardware → C; análise de dados → Python.

## Perguntas-relâmpago

1. **C é fortemente ou fracamente tipada?**
   Fracamente: converte muitos tipos implicitamente e permite reinterpretar bits com cast.

2. **Python é estática ou dinâmica?**
   Dinâmica: o tipo acompanha o valor em execução.

3. **Por que a divisão inteira engana?**
   Porque trunca a parte fracionária antes de qualquer atribuição a float.

4. **O que o coletor de lixo faz?**
   Libera automaticamente memória que não é mais usada.

5. **Qual a maior responsabilidade ao programar em C?**
   Gerenciar memória e respeitar limites de buffers e arrays.
