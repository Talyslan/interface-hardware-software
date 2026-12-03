# Unidade 5 — Ponteiros e arrays (revisão)

## Ideia central
Array = bloco **contíguo** de elementos do mesmo tipo. O nome do array é um **ponteiro para o primeiro elemento**, e `v[i]` é açúcar para `*(v + i)`.

## Arrays
```c
float notas[100];
int v[5] = {1,2,3,4,5};
```
- Índices de **0 a N−1**; C **não verifica limites** (`v[N]` compila e corrompe memória).
- Não se copia array com `=`; percorra elemento por elemento.
- **Matrizes**: `int m[3][2]`; memória em **ordem de linhas** (*row-major*); dois laços aninhados.

## Strings
Array de `char` terminado em `'\0'`.
```c
char nome[10] = "Joao";   // ocupa J o a o \0
fgets(nome, 30, stdin);   // seguro
```
`<string.h>`: `strlen` (sem `\0`), `strcpy`, `strcat`, `strcmp` (0 = iguais). Não use `=` nem `==` com strings.

## Ponteiros
Guardam **endereços**. Operadores: `&` (endereço de) e `*` (conteúdo apontado).
```c
int count = 10;
int *p = &count;
printf("%d", *p);   // 10
*p = 12;            // altera count
```
- Ponteiro não inicializado é perigoso; use `NULL` (de `<stdlib.h>`).
- `void *` é genérico (exige cast para dereferenciar).

## Aritmética de ponteiros
Escalada pelo **tamanho do tipo**: em `int *`, `p + 1` avança 4 bytes; em `double *`, 8; em `void *`, 1.

Equivalências:
```c
int *p = v;        // == &v[0]
v[i]  ==  *(v + i)  ==  p[i]
```

## Arrays na memória
Para `T A[N]`, `L = sizeof(T)`:
- região contígua de `N × L` bytes;
- `A` aponta para o início \(x_A\);
- `A[i]` está em \(x_A + L \cdot i\).

| Declaração | L | Endereço de A[i] |
|---|---|---|
| `char A[12]` | 1 | \(x_A + i\) |
| `int C[6]` | 4 | \(x_C + 4i\) |
| `double D[5]` | 8 | \(x_D + 8i\) |

No x86-64: `movl (%rdx,%rcx,4), %eax` calcula base + 4·i — os fatores de escala 1/2/4/8 são os tamanhos dos tipos.

## Array × lista encadeada
- Array: acesso por índice **O(1)**, boa localidade; crescer exige realocar e copiar (**O(n)**).
- Lista: inserção barata; acesso ao i-ésimo exige percorrer (**O(n)**).

## Pegadinhas de prova
- `sizeof(v)` dentro de função que recebe `int v[]` dá o tamanho do **ponteiro**, não do array.
- `p + 1` não é "próximo byte", é "próximo elemento".
- `v[i]` não checa limites; o programador é responsável.
- `NULL` é endereço inválido por convenção, não "vazio".

## O que as questões cobram

- **Q1 e Q8:** percorrer/altear vetores (maior elemento e função `dobra`).
- **Q2–Q3:** justificar `v[i] ≡ *(v+i)` e calcular aritmética de ponteiros.
- **Q4:** matrizes com laços aninhados (soma por linha).
- **Q5–Q6:** strings: contar sem `strlen` e inverter.
- **Q7:** consequências de acessar fora dos limites.
- **Q9:** endereço de `v[3]` a partir da base.
- **Q10:** decodificar `movl (%rdx,%rcx,4), %eax`.

## Perguntas-relâmpago
1. Por que `v[i] ≡ *(v+i)`? 2. `int *p` em 1000; `p+3`? (1012) 3. E `double *p`? (1024) 4. Como copiar strings? (`strcpy`) 5. O que `movl (%rdx,%rcx,4)` calcula?
