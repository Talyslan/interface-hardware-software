# Unidade 3 — Decidir e repetir

!!! abstract "Em 30 segundos"
    Toda estrutura de controle é a mesma ideia: **testar** algo e **escolher** para onde ir. No hardware, isso vira comparação (`cmp`) e salto (`jmp`/`je`/`jl`...).

## A regra que vale para tudo

Em C, **zero é falso; qualquer outro valor é verdadeiro**. Então `if (n)` equivale a `if (n != 0)`, e `if (!n)` a `if (n == 0)`.

## Condicionais

```c
if (idade >= 18) {
    printf("maior\n");
} else if (idade >= 12) {
    printf("adolescente\n");
} else {
    printf("crianca\n");
}
```

- Chaves são opcionais para um comando só, mas evite omitir.
- `if (cond);` cria um `if` **vazio** — o comando seguinte roda sempre.
- **Dangling else**: o `else` pertence ao `if` **mais próximo**, não à indentação.
- **Ternário**: `maior = (a > b) ? a : b;` — é uma expressão, não um comando.

## `switch`: escolha múltipla

```c
switch (op) {
    case '+': r = a + b; break;
    case '-': r = a - b; break;
    default:  puts("invalida");
}
```

Só compara **igualdade com constantes** (nada de faixas ou condições). Sem `break`, a execução **vaza** para o próximo `case` (*fallthrough*) — às vezes útil para agrupar casos, mas é fonte clássica de bug.

## Laços

| Laço | Testa | Executa |
|---|---|---|
| `while` | antes | 0 ou mais vezes |
| `for` | antes | 0 ou mais vezes |
| `do`-`while` | depois | 1 ou mais vezes |

```c
for (int i = 1; i <= 10; i++) { ... }   // init; condição; passo
```

O `for` é um `while` disfarçado. Qualquer cláusula pode ser omitida (`for (;;)` = infinito), e a vírgula permite duas expressões (`i++, j--`). O `do`-`while` exige `;` no final.

!!! warning "Laço infinito"
    Se nada dentro do laço altera a condição, ele nunca termina. Outro erro comum é pôr `;` logo após `while (cond)`.

## `break`, `continue` e `goto`

- `break`: encerra o laço/`switch` inteiro.
- `continue`: pula só a iteração atual.
- `goto`: salta para um rótulo. Aceitável para sair de laços aninhados; fora disso, vira espaguete.

## Como a máquina decide

A CPU não conhece `if`: ela tem **flags** de 1 bit atualizadas pela última operação:

| Flag | Indica |
|---|---|
| `ZF` | resultado zero |
| `SF` | resultado negativo |
| `CF` | carry (estouro sem sinal) |
| `OF` | overflow com sinal |

`cmp a, b` calcula `b - a` só para ajustar as flags. Depois, um salto condicional decide:

```asm
cmpq %rsi, %rdi     ; compara x e y
jge  .L2            ; se x >= y, salta
...                 ; ramo "then"
jmp  .Lfim
.L2: ...            ; ramo "else"
```

Um `for` é a mesma receita com um salto **para trás**. Reconhecer `cmp` + `jump` no `objdump` é reconhecer a estrutura de controle original.

## O que mais cai em prova

- `switch` sem `break` (fallthrough).
- `continue` em `while` causando laço infinito.
- `do`-`while` executando ao menos uma vez.
- Mapear `if`/`for` para `cmp` + salto.
- Diferenciar `break` de `continue`.

## Exercícios

**1.** Imprima os múltiplos de 3 entre 1 e 100.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
for (int i = 1; i <= 100; i++)
    if (i % 3 == 0) printf("%d ", i);
```

Alternativa mais eficiente: começar em 3 e somar 3 (`for (int i = 3; i <= 100; i += 3)`).

</details>

**2.** Reescreva `for (int i = 0; i < 5; i++) printf("%d", i);` usando `while`.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
int i = 0;
while (i < 5) {
    printf("%d", i);
    i++;
}
```

A inicialização sai para antes; o incremento vira a última linha do corpo.

</details>

**3.** Leia um inteiro e diga se é par ou ímpar.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
int n;
scanf("%d", &n);
if (n % 2 == 0) printf("par\n");
else            printf("impar\n");
```

Para negativos, `n % 2` pode ser −1; testar `== 0` continua correto para par/ímpar.

</details>

**4.** Leia dois números e mostre o maior com o operador ternário.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
int a, b;
scanf("%d %d", &a, &b);
printf("maior = %d\n", (a > b) ? a : b);
```

</details>

**5.** Por que `if (x = 5)` é sempre verdadeiro?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque `=` atribui: `x` recebe 5 e a expressão resulta em 5 (diferente de zero). Para comparar, use `==`. Compilar com `-Wall` ajuda a pegar esse erro.

</details>

**6.** Leia um número de 1 a 7 e imprima o dia da semana com `switch`.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
switch (dia) {
    case 1: puts("domingo"); break;
    case 2: puts("segunda"); break;
    case 3: puts("terca");   break;
    case 4: puts("quarta");  break;
    case 5: puts("quinta");  break;
    case 6: puts("sexta");   break;
    case 7: puts("sabado");  break;
    default: puts("invalido");
}
```

</details>

**7.** Qual a diferença entre `while` e `do`-`while`? Dê um caso de uso.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

`while` testa **antes**, podendo executar zero vezes; `do`-`while` testa **depois**, executando ao menos uma vez. Um menu que precisa ser mostrado antes da primeira leitura é o caso típico:

```c
do {
    mostra_menu();
    scanf("%d", &op);
} while (op < 1 || op > 3);
```

</details>

**8.** O que imprime o trecho abaixo?

```c
for (int i = 1; i <= 6; i++) {
    if (i % 2 == 0) continue;
    printf("%d ", i);
}
```

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

**`1 3 5`**. O `continue` pula os pares e volta direto para o incremento/teste; os ímpares são impressos.

</details>

**9.** Use laços aninhados para imprimir a tabuada de 1 a 5 em forma de matriz.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
for (int i = 1; i <= 5; i++) {
    for (int j = 1; j <= 5; j++)
        printf("%3d ", i * j);
    printf("\n");
}
```

O laço externo percorre as linhas; o interno, as colunas.

</details>

**10.** No `objdump`, que par de instruções traduz um `if`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Uma instrução de comparação (`cmp`, que ajusta as flags) seguida de um **salto condicional** (`je`, `jne`, `jl`, `jge`...). O salto escolhe entre o caminho "verdadeiro" e o "falso".

</details>
