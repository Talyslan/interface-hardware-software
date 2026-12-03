# Unidade 2 — C: fundamentos (revisão)

## Explicando sem pressa

Em C, uma variável não é apenas um nome: é uma **região de memória com tipo**. O tipo define quantos bytes serão reservados e como o conteúdo será interpretado. Declarar é pedir espaço; atribuir é escrever nesse espaço; ler antes de atribuir é ler lixo.

C também é explícito em outros sentidos: blocos usam chaves, comandos terminam em ponto e vírgula, a entrada precisa do endereço da variável e o programa é compilado antes de rodar. Nada disso é capricho — é o que permite ao compilador gerar código eficiente e avisar sobre erros cedo.

## Conceitos essenciais

**Estrutura.** Todo programa tem uma `main`, o ponto de entrada. `#include <stdio.h>` traz declarações de `printf` e `scanf`. O `return 0` informa sucesso ao sistema.

**Variáveis.** `tipo nome;` reserva espaço; `tipo nome = valor;` também inicializa. Nomes aceitam letras, números e `_`, não começam com número, diferenciam maiúsculas e não podem ser palavras reservadas.

**Lixo de memória.** A posição já continha bits de uso anterior. Se você não inicializa, o valor é imprevisível — e pode mudar de uma execução para outra.

**Tipos básicos.** `char` (1 byte), `int` (tipicamente 4), `float` (4), `double` (8) e `void` (sem valor). Modificadores ajustam faixa e tamanho: `signed`, `unsigned`, `short`, `long`.

**Saída.** `printf` usa especificadores: `%d` inteiro, `%u` sem sinal, `%f` real, `%c` caractere, `%s` string, `%x` hexadecimal, `%p` ponteiro. A ordem dos valores deve casar com a ordem dos especificadores.

**Entrada.** `scanf` precisa saber **onde** guardar, então recebe o endereço: `scanf("%d", &idade)`. Esquecer o `&` é um erro que compila e costuma travar. Para um caractere, `getchar` e `putchar`.

**Constantes.** `#define` é substituição de texto feita antes de compilar; `const` cria uma variável que o compilador não deixa alterar. São mecanismos diferentes, com efeitos diferentes.

**Operadores.** Divisão entre inteiros trunca: `5/4` é 1. Basta um operando real para obter o resultado fracionário. `=` atribui; `==` compara. `++x` incrementa antes; `x++` usa antes. O cast `(float)` força a conversão.

**Precedência.** Parênteses primeiro; depois unários, multiplicação/divisão, soma/subtração, shifts, comparações, igualdade, operadores bit a bit, lógicos, ternário e atribuição. Na dúvida, coloque parênteses: o código fica claro e correto.

**Do C à máquina.** `gcc -S` mostra o assembly; o montador gera os bytes. Ver os três níveis — C, assembly e binário — é ver a interface hardware/software no seu próprio código.

## Erros comuns

- Dividir inteiros e esperar casas decimais.
- Escrever `if (x = 5)` querendo comparar.
- Usar `%d` para imprimir `float`; o resultado é indefinido.
- Esquecer o `&` no `scanf`.
- Achar que declarar zera a variável.

## O que as questões cobram

1. **Somar, subtrair e multiplicar dois inteiros.** Ler com `scanf("%d %d", &a, &b)` e imprimir as três contas.
2. **Constante × variável.** Variável muda; `const` é somente leitura e `#define` é substituição de texto.
3. **O que é lixo de memória.** O conteúdo indefinido de uma variável não inicializada.
4. **Quais nomes são válidos.** `_teste` e `Val_123`; `1cont`, `int` e `nota-final` não são.
5. **`%d` com `float`.** É comportamento indefinido: os bits do float são lidos como inteiro.
6. **`5/2` e `5/2.0`.** O primeiro dá 2 (divisão inteira); o segundo, 2,5.
7. **Pré e pós-incremento.** Com `y = x++`, `y` recebe o valor antigo; com `y = ++x`, recebe o novo.
8. **Condição de faixa.** `x >= 0 && x <= 100`; escrever `0 <= x <= 100` não funciona.
9. **Por que `if (x = 5)` é sempre verdadeiro.** Porque atribui 5 e a expressão vale 5.
10. **Calcular IMC.** `peso / (altura * altura)`, com variáveis `float` e `%.2f`.

## Perguntas-relâmpago

1. **Por que inicializar variáveis?**
   Porque a memória pode conter qualquer coisa; sem inicialização, o valor é imprevisível.

2. **Quando usar `#define` e quando usar `const`?**
   `#define` para constantes simples de texto; `const` quando você quer uma variável tipada e protegida pelo compilador.

3. **O que acontece em `scanf` sem `&`?**
   O programa passa uma cópia do valor em vez do endereço e escreve em memória inválida — costuma travar.

4. **Por que `5/4.0` dá 1,25?**
   Porque o operando real promove a divisão para ponto flutuante.

5. **O que `gcc -S` produz?**
   Um arquivo `.s` com o assembly gerado a partir do C.
