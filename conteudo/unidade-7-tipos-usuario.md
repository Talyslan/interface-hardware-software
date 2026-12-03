# Unidade 7 — Tipos feitos por você

!!! abstract "Em 30 segundos"
    `struct` junta campos diferentes em um tipo só; `union` sobrepõe esses campos no mesmo espaço; `enum` dá nomes a inteiros; `typedef` cria apelidos. Na memória, tudo vira **offset** — com **padding** no meio.

## `struct`: agrupar o que anda junto

```c
struct cadastro {
    char nome[50];
    int  idade;
    char rua[50];
    int  numero;
};                      // o ; é obrigatório
```

```c
struct cadastro c;
strcpy(c.nome, "Carlos");
c.idade = 18;
struct cadastro c2 = c;   // struct pode ser copiada com =
```

Structs podem conter outras structs e formar arrays:

```c
struct cadastro turma[40];
turma[0].ender.numero = 1082;
```

## Ponteiro para struct: `->`

`p->campo` é o atalho para `(*p).campo` — necessário porque `.` tem precedência maior que `*`.

```c
long area(struct rect *r) {
    return r->largura * r->altura;
}
```

## `union`: um espaço, várias leituras

Numa struct, os campos se somam. Numa union, eles **compartilham** o mesmo espaço; o tamanho é o do **maior** membro.

```c
union tipo { short x; unsigned char c; };   // sizeof = 2
```

Depois de escrever `x`, ler `c` reinterpreta os mesmos bytes. Útil para inspecionar representações, perigoso se você perder o controle de qual membro está ativo.

## `enum`: constantes com nome

```c
enum semana { DOM, SEG, TER, QUA, QUI, SEX, SAB };
```

Para o compilador, `DOM` vale 0, `SEG` vale 1, e assim por diante. Pode-se fixar valores: `enum status { OK = 0, ERRO = 1, FIM = -1 };`. O código fica mais legível que usar números soltos.

## `typedef`: apelido para tipo

```c
typedef struct { char nome[50]; int idade; } Cadastro;
Cadastro c;    // dispensa escrever "struct"
```

`typedef` **não cria um tipo novo** para o compilador; apenas um sinônimo. Use com moderação para não esconder informação.

## Layout e alinhamento

Cada campo tem um **offset** a partir do início da struct. Acesso é soma de endereço — o nome do campo nem aparece no código de máquina.

O hardware prefere dados alinhados: um `int` em endereço múltiplo de 4, um `double` em múltiplo de 8. Para garantir isso, o compilador insere **padding**.

```c
struct S1 { int i; char c; int j; };
```

| Campo | i | c | padding | j |
|---|---|---|---|---|
| Offset | 0 | 4 | 5–7 | 8 |

`sizeof(struct S1)` é **12**, não 9. Declarar os campos do maior para o menor alinhamento costuma reduzir o desperdício — importante quando há milhões de structs ou comunicação pela rede.

## O que mais cai em prova

- `struct` × `union` (soma vs sobreposição).
- `p->campo` ≡ `(*p).campo`.
- Valor inicial de um `enum` e valores fixados.
- Cálculo de `sizeof` com padding.
- Ordem dos campos afetando o tamanho.

## Exercícios

**1.** Crie `struct ponto` com `x` e `y`, leia dois pontos e calcule a distância.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
struct ponto { double x, y; };
...
double dx = a.x - b.x, dy = a.y - b.y;
printf("%.2f\n", sqrt(dx*dx + dy*dy));
```

Inclua `<math.h>` e compile com `-lm`.

</details>

**2.** Qual a diferença entre `c.campo` e `p->campo`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

`c.campo` acessa o campo de uma variável struct. `p->campo` acessa o campo através de um **ponteiro** para struct; equivale a `(*p).campo`. O `->` existe para evitar os parênteses e deixar a intenção clara.

</details>

**3.** Qual a diferença essencial entre `struct` e `union` na memória?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Na **struct**, cada campo tem seu próprio espaço; o tamanho é a soma (mais padding). Na **union**, todos os campos começam no mesmo endereço; o tamanho é o do maior membro e só um valor faz sentido por vez.

</details>

**4.** Dada `union { int i; char c[4]; }`, quantos bytes ela ocupa?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

**4 bytes** (assumindo `int` de 4 bytes): os dois membros ocupam o mesmo espaço e o tamanho é o do maior. `c[0]` corresponde ao byte menos significativo em little endian.

</details>

**5.** Num `enum` com os meses, que valores têm janeiro e dezembro?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Começando em zero: **janeiro = 0** e **dezembro = 11**. Se quiser 1 a 12, fixe `JANEIRO = 1` e os seguintes continuam em sequência.

</details>

**6.** Reescreva `struct cadastro c;` usando `typedef`.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
typedef struct { char nome[50]; int idade; } Cadastro;
Cadastro c;
```

O `typedef` cria o sinônimo `Cadastro` para o tipo anônimo.

</details>

**7.** Crie `Aluno` (nome + 3 notas), leia 5 e mostre o de maior média.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
typedef struct { char nome[50]; float n[3]; } Aluno;

Aluno a[5];
int melhor = 0;
for (int i = 0; i < 5; i++) {
    scanf("%49s %f %f %f", a[i].nome, &a[i].n[0], &a[i].n[1], &a[i].n[2]);
}
float media(Aluno x) { return (x.n[0]+x.n[1]+x.n[2])/3.0; }
for (int i = 1; i < 5; i++)
    if (media(a[i]) > media(a[melhor])) melhor = i;
printf("%s\n", a[melhor].nome);
```

</details>

**8.** Crie `struct retangulo` com dois campos `struct ponto`.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
struct retangulo {
    struct ponto sup_esq;
    struct ponto inf_dir;
};
```

O acesso é encadeado: `r.sup_esq.x`.

</details>

**9.** Por que o operador `->` existe, se já temos `.` e `*`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque `*p.campo` seria interpretado como `*(p.campo)` — o `.` tem precedência maior. Seria preciso escrever `(*p).campo`; o `->` faz o mesmo com menos ruído e menos chance de erro.

</details>

**10.** Quantos bytes ocupa `struct S { char a; int b; };`? Explique.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

**8 bytes**: 1 byte para `a`, 3 de padding para alinhar `b` em múltiplo de 4 e 4 para `b`. Sem padding seriam 5, mas o alinhamento exige o preenchimento.

</details>
