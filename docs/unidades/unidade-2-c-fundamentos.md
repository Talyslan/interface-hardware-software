# Unidade 2 — C sem sustos

!!! abstract "Em 30 segundos"
    Em C, uma variável é um **pedaço de memória com nome e tipo**. Declarar tipo, compilar antes de rodar e cuidar da entrada/saída são as três diferenças que mais assustam quem vem de Python — e as três que você domina nesta unidade.

## A anatomia de um programa

```c
#include <stdio.h>      // traz printf e scanf

int main(void) {        // ponto de entrada
    printf("Ola!\n");
    return 0;           // 0 = sucesso para o sistema
}
```

Comandos terminam em `;`, blocos usam `{ }`, comentários usam `//` ou `/* ... */`. Todo programa começa pela `main`.

## Variáveis: declarar, inicializar, usar

```c
int idade = 18;
int a, b, c;
```

!!! danger "Lixo de memória"
    Declarar **não** zera. A posição já contém algum padrão de bits anterior; ler antes de atribuir produz valor imprevisível. Inicialize sempre.

Nomes aceitam letras, números e `_`, não começam com número, diferenciam maiúsculas de minúsculas e não podem ser palavras reservadas (`int`, `for`, `return`...).

## Tipos e modificadores

| Tipo | Tamanho típico | Guarda |
|---|---|---|
| `char` | 8 bits | um caractere ou inteiro pequeno |
| `int` | 32 bits | inteiro |
| `float` | 32 bits | real de precisão simples |
| `double` | 64 bits | real de precisão dupla |
| `void` | — | "sem valor" |

Os modificadores ajustam faixa e tamanho: `signed` (padrão), `unsigned` (só ≥ 0, dobra o alcance positivo), `short` (16 bits) e `long`. Podem ser combinados: `unsigned long int`.

## Falar com o mundo: `printf` e `scanf`

`printf` usa **especificadores**: `%d` (inteiro), `%u` (sem sinal), `%f` (real), `%c` (caractere), `%s` (string), `%x` (hex), `%p` (ponteiro), `%e` (científico).

```c
int x = 10;
float y = 5.0;
printf("%d e %.2f\n", x, y);
```

`scanf` lê do teclado e **precisa do endereço** da variável:

```c
scanf("%d", &x);        // & = "onde guardar"
scanf("%d/%d/%d", &dia, &mes, &ano);
```

!!! tip "Regra de bolso"
    `printf`: sem `&`. `scanf`: com `&` (para tipos básicos). Esquecer o `&` compila, mas costuma travar o programa.

Para um caractere só, use `getchar()` e `putchar()`.

## Constantes e caracteres especiais

- `#define PI 3.14` — substituição de texto feita pelo pré-processador, antes da compilação.
- `const float PI = 3.14;` — variável que o compilador impede de alterar.

Escapes comuns: `\n` (linha), `\t` (tabulação), `\\` (barra), `\"` (aspas), `\0` (nulo), `\a` (bipe).

## Operadores que decidem provas

- **Aritméticos**: `+ - * / %`. Divisão entre inteiros **trunca**: `5/4 == 1`. Basta um real (`5/4.0`) para obter 1,25.
- **Relacionais** devolvem 1 ou 0.
- **Lógicos**: `&&`, `||`, `!`, com curto-circuito.
- **`=` atribui; `==` compara.** `if (x = 5)` é sempre verdadeiro.
- **Simplificados**: `x += 5`. Cuidado: `x *= y - 10` é `x = x * (y - 10)`.
- **`++`/`--`**: `++x` incrementa antes; `x++` usa antes.
- **Cast**: `(float) a / b` força a divisão real.

Precedência (resumo): parênteses → unários → `* / %` → `+ -` → shifts → relacionais → igualdade → bit a bit → lógicos → ternário → atribuição. Na dúvida, parênteses.

## Do C ao que a máquina entende

`gcc -S` mostra o **assembly**; o montador gera os bytes. Uma função `int soma(int x, int y)` vira algo como:

```asm
movl %edi, -4(%rbp)
movl %esi, -8(%rbp)
movl -8(%rbp), %eax
addl -4(%rbp), %eax
ret
```

Os três níveis do mesmo programa: C → assembly → bytes (`03 45 fc` para o `addl`). `objdump -d` mostra os dois últimos. É a interface hardware/software aparecendo no seu código.

## O que mais cai em prova

- Divisão inteira e o efeito de `cast`.
- Diferença entre `=` e `==`, e entre `++x` e `x++`.
- `scanf` com `&`; especificadores corretos.
- Precedência de operadores (especialmente `*`, `+` e shifts).
- O que `gcc -S` e `objdump` mostram.

## Exercícios

**1.** Leia dois inteiros e imprima soma, diferença e produto.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
#include <stdio.h>
int main(void) {
    int a, b;
    scanf("%d %d", &a, &b);
    printf("soma=%d dif=%d prod=%d\n", a + b, a - b, a * b);
    return 0;
}
```

</details>

**2.** Qual a diferença entre constante e variável?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Variável é uma região de memória cujo valor pode mudar durante a execução. Constante tem valor fixo: com `const`, é uma variável somente leitura verificada pelo compilador; com `#define`, é uma substituição de texto feita antes de compilar (nem ocupa memória como variável).

</details>

**3.** O que é lixo de memória e por que inicializar?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

É o conteúdo indefinido que já estava na posição de memória antes da declaração. Como a linguagem não zera automaticamente, ler uma variável não inicializada produz resultado imprevisível — e bugs que variam de execução para execução.

</details>

**4.** Quais nomes são válidos: `1cont`, `_teste`, `Val_123`, `int`, `nota-final`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Válidos: **`_teste`** e **`Val_123`**. Inválidos: `1cont` (começa com número), `int` (palavra reservada) e `nota-final` (hífen não é permitido; seria `nota_final`).

</details>

**5.** Leia um `float` e imprima com `%d`. O que acontece?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

É **comportamento indefinido**: `printf` interpreta os bits do float como se fossem um `int`, produzindo um número sem relação com o valor (além de o tamanho poder diferir). O compilador não impede, mas o resultado não é confiável. Use `%f`.

</details>

**6.** Quanto vale `x` em `int x = 5/2;` e em `float x = 5/2.0;`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

No primeiro, **2**: ambos são inteiros, então a divisão trunca antes de atribuir. No segundo, **2.5**: a presença de `2.0` promove a operação para ponto flutuante.

</details>

**7.** Qual a saída de `int x=10; int y=x++;`? E com `++x`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Com `x++` (pós): `y = 10` e `x = 11` — usa o valor atual e depois incrementa.
Com `++x` (pré): `x = 11` e `y = 11` — incrementa antes de atribuir.

</details>

**8.** Escreva uma condição verdadeira quando `x` está entre 0 e 100, inclusive.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
x >= 0 && x <= 100
```

Não use `0 <= x <= 100`: em C, isso vira `(0 <= x) <= 100`, ou seja, `0` ou `1` comparado com 100 — sempre verdadeiro.

</details>

**9.** Por que `if (x = 5)` quase nunca é o que se quer?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque `=` **atribui**: `x` recebe 5 e a expressão vale 5 (verdadeiro). A intenção provavelmente era comparar: `if (x == 5)`. O compilador pode até avisar com `-Wall`, mas o código compila.

</details>

**10.** Leia altura e peso, calcule o IMC e imprima com duas casas.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
#include <stdio.h>
int main(void) {
    float altura, peso;
    scanf("%f %f", &altura, &peso);
    float imc = peso / (altura * altura);
    printf("IMC = %.2f\n", imc);
    return 0;
}
```

Aqui não há divisão inteira porque `peso` e `altura` já são `float`.

</details>
