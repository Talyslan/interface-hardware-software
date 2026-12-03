# Unidade 5 — Arrays, strings e ponteiros

!!! abstract "Em 30 segundos"
    Um array é um bloco **contíguo** de elementos do mesmo tipo. O nome do array aponta para o primeiro elemento, e `v[i]` nada mais é do que `*(v + i)`.

## Arrays

```c
float notas[100];
int v[5] = {1, 2, 3, 4, 5};
```

- Índices vão de **0 a N−1**.
- Os elementos ficam lado a lado na memória.
- C **não verifica limites**: `v[N]` compila e corrompe memória.
- Não se copia array com `=`; percorra elemento por elemento.

**Matrizes** usam `tipo m[linhas][colunas]` e ficam em **ordem de linhas** (*row-major*): toda a linha 0, depois a 1, e assim por diante.

## Strings

Uma string é um array de `char` terminado por `'\0'` — o terminador é o que marca o fim.

```c
char nome[10] = "Joao";   // J o a o \0
fgets(nome, sizeof(nome), stdin);
```

Como são arrays, `=` e `==` não funcionam como você espera. Use `<string.h>`:

| Função | Papel |
|---|---|
| `strlen(s)` | tamanho, sem contar `'\0'` |
| `strcpy(d, s)` | copia |
| `strcat(d, s)` | concatena |
| `strcmp(a, b)` | 0 se iguais |

## Ponteiros em uma frase

Ponteiro é uma variável que guarda um **endereço**. `&` obtém o endereço; `*` acessa o conteúdo apontado.

```c
int count = 10;
int *p = &count;
printf("%d", *p);   // 10
*p = 12;            // altera count
```

Ponteiro não inicializado aponta para lugar indefinido: inicialize com um endereço válido ou `NULL`. `void *` é genérico e exige cast para ser dereferenciado.

## Aritmética de ponteiros

O avanço é **escalado pelo tipo**: `p + 1` anda `sizeof(*p)` bytes, não um byte.

| Ponteiro | `p + 1` avança |
|---|---|
| `char *` | 1 byte |
| `int *` | 4 bytes |
| `double *` | 8 bytes |

A equivalência central:

\[ v[i] \;\equiv\; *(v + i) \]

```c
int v[5] = {1,2,3,4,5};
int *p = v;          // == &v[0]
printf("%d", p[2]);  // 3
```

## Arrays na memória

Para `T A[N]`, com `L = sizeof(T)`:

- ocupa `N × L` bytes contíguos;
- `A` aponta para o início \(x_A\);
- `A[i]` está em \(x_A + L \cdot i\).

| Declaração | L | Endereço de `A[i]` |
|---|---|---|
| `char A[12]` | 1 | \(x_A + i\) |
| `int C[6]` | 4 | \(x_C + 4i\) |
| `double D[5]` | 8 | \(x_D + 8i\) |

No x86-64, `movl (%rdx,%rcx,4), %eax` calcula `base + 4*i` em uma instrução. Os fatores 1, 2, 4 e 8 existem porque são os tamanhos dos tipos primitivos.

## Array × lista encadeada

- **Array:** acesso por índice O(1) e ótima localidade; crescer exige realocar e copiar (O(n)).
- **Lista:** inserir é barato, mas chegar ao i-ésimo elemento exige percorrer (O(n)).

Não existe estrutura melhor: existe a mais adequada ao padrão de acesso.

## O que mais cai em prova

- `v[i]` ≡ `*(v+i)` e o escalonamento por tipo.
- Endereço de um elemento a partir da base.
- Strings e o terminador `'\0'`; funções de `<string.h>`.
- Perigo de acessar fora dos limites.
- Row-major e o endereçamento no x86-64.

## Exercícios

**1.** Leia 10 inteiros e imprima o maior.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
int v[10], maior;
for (int i = 0; i < 10; i++) scanf("%d", &v[i]);
maior = v[0];
for (int i = 1; i < 10; i++)
    if (v[i] > maior) maior = v[i];
printf("%d\n", maior);
```

</details>

**2.** Por que `v[i]` é equivalente a `*(v + i)`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque `v` é o endereço do primeiro elemento. `v + i` avança `i` elementos (escalados por `sizeof`), e `*` busca o conteúdo nesse endereço. O colchete é apenas açúcar sintático para essa conta.

</details>

**3.** Se `int *p` aponta para 1000, quanto vale `p + 3`? E se fosse `double *p`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

`int` ocupa 4 bytes: `1000 + 3×4 =` **1012**.
`double` ocupa 8 bytes: `1000 + 3×8 =` **1024**.

</details>

**4.** Leia uma matriz 3×3 e imprima a soma de cada linha.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
int m[3][3];
for (int i = 0; i < 3; i++)
    for (int j = 0; j < 3; j++)
        scanf("%d", &m[i][j]);

for (int i = 0; i < 3; i++) {
    int s = 0;
    for (int j = 0; j < 3; j++) s += m[i][j];
    printf("linha %d: %d\n", i, s);
}
```

</details>

**5.** Sem `strlen`, conte os caracteres de uma string.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
int n = 0;
while (s[n] != '\0') n++;
```

O laço para no terminador; `n` é o comprimento.

</details>

**6.** Leia uma string e imprima de trás para frente.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
int n = 0;
while (s[n]) n++;
for (int i = n - 1; i >= 0; i--) putchar(s[i]);
```

Também é possível inverter no próprio vetor trocando `s[i]` com `s[n-1-i]`.

</details>

**7.** O que acontece ao acessar `v[10]` num vetor de tamanho 10?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Comportamento indefinido: o índice está fora da faixa (válidos: 0 a 9). Pode ler lixo, sobrescrever outra variável ou quebrar o programa — sem aviso do compilador. É a porta do *buffer overflow*.

</details>

**8.** Escreva `void dobra(int *v, int n)`.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
void dobra(int *v, int n) {
    for (int i = 0; i < n; i++)
        v[i] *= 2;
}
```

Como o array é passado por referência (endereço), as alterações valem no chamador.

</details>

**9.** `int v[5]` começa em `x`. Onde está `v[3]`? (`int` = 4 bytes)

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

\(x + 3 \times 4 =\) **\(x + 12\)**.

</details>

**10.** O que `movl (%rdx,%rcx,4), %eax` calcula?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Lê o `int` no endereço `%rdx + 4 × %rcx` e guarda em `%eax`. Se `%rdx` é a base de um vetor de `int` e `%rcx` é o índice, isso é exatamente `v[i]` em uma instrução.

</details>
