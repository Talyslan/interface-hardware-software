# Unidade 7 — Tipos definidos pelo usuário (revisão)

## Ideia central
`struct` agrupa campos de tipos diferentes; `union` compartilha memória; `enum` nomeia constantes; `typedef` cria apelidos. Na memória, tudo vira **offset + padding**.

## `struct`
```c
struct cadastro {
    char nome[50];
    int  idade;
    char rua[50];
    int  numero;
};                  // ; obrigatório
```
Acesso com `.`:
```c
struct cadastro c;
strcpy(c.nome, "Carlos");
c.idade = 18;
```
- Inicialização posicional: `{"Carlos", 18, "Avenida Brasil", 1082}`.
- **Array de structs** e **structs aninhadas** são naturais.
- Struct **pode** ser copiada com `=` (copia todos os campos) — diferente de array.

## Ponteiros para struct: `->`
`p->campo` ≡ `(*p).campo` (os parênteses são necessários porque `.` tem precedência maior que `*`).
```c
long area(struct rect *rp) { return rp->width * rp->height; }
```

## `union`
Todos os campos ocupam o **mesmo espaço**; tamanho = maior membro; só um válido por vez.
```c
union tipo { short x; unsigned char c; };  // sizeof = 2
t.x = 1545;   // t.c lê o byte baixo
```
Serve para reinterpretar os mesmos bytes sob tipos diferentes.

## `enum`
Constantes nomeadas, representadas por inteiros começando em **0**.
```c
enum semana { DOM, SEG, TER, QUA, QUI, SEX, SAB }; // DOM=0 ... SAB=6
enum status { OK = 0, ERRO = 1, FIM = -1 };
```

## `typedef`
Cria **sinônimo** (não um tipo novo):
```c
typedef struct { char nome[50]; int idade; } Cadastro;
Cadastro c;   // dispensa "struct"
```

## Layout e alinhamento
Struct = região contígua; o compilador guarda o **offset** de cada campo.
Para `struct rec { int i; int j; int a[2]; int *p; }`:
| Campo | i | j | a[0] | a[1] | p |
|---|---|---|---|---|---|
| Offset | 0 | 4 | 8 | 12 | 16 |

Total: 24 bytes. `r->j` vira `mov 4(%rdi), ...` — o nome do campo desaparece.

**Padding**: cada tipo de K bytes deve ficar em endereço múltiplo de K.
```c
struct S1 { int i; char c; int j; };
```
| i | c | padding | j |
|---|---|---|---|
| 0 | 4 | 5–7 | 8 |

`sizeof(struct S1) == 12`, não 9. **A ordem dos campos muda o tamanho**: declare do maior para o menor alinhamento.

## Pegadinhas de prova
- `union` não soma os tamanhos; `struct` soma (mais padding).
- `enum` é inteiro para o compilador — `printf("%d", hoje)` funciona.
- `typedef` não cria tipo distinto para o compilador (não há checagem extra).
- `sizeof` de struct com padding surpreende; calcule offsets, não só a soma.

## O que as questões cobram

- **Q1 e Q7:** criar structs, ler arrays de structs e calcular (distância/média).
- **Q2 e Q9:** `.` × `->` e por que o operador seta existe.
- **Q3–Q4:** struct × union na memória e `sizeof` de uma union.
- **Q5:** valores de um `enum`.
- **Q6:** reescrever com `typedef`.
- **Q8:** structs aninhadas.
- **Q10:** calcular `sizeof` com **padding**.

## Perguntas-relâmpago
1. `struct` × `union` na memória? 2. `p->x` equivale a? 3. Valor de `TER` no enum? 4. `sizeof(struct S1)`? (12) 5. Como reduzir padding?
