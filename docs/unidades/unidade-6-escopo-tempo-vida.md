# Unidade 6 — Onde cada variável vive

!!! abstract "Em 30 segundos"
    **Escopo** responde “onde posso usar este nome?”. **Tempo de vida** responde “quando este dado existe na memória?”. São coisas diferentes — e cada resposta aponta para uma região do processo.

## Escopo: global e local

- **Global:** declarada fora de funções; visível no programa todo.
- **Local:** declarada dentro de um bloco `{ }`; visível só ali.

```c
int x = 5;            // global
void f(void) { x++; }

int main(void) {
    int y = 10;       // local
}
```

Quando um nome interno repete um externo, o interno **oculta** o outro — é o **sombreamento**:

```c
int x = 1;
int main(void) {
    int x = 2;
    { int x = 3; printf("%d", x); }  // 3
    printf("%d", x);                 // 2
}
```

Evite globais: qualquer parte altera, fica difícil rastrear mudanças e elas ocupam memória o tempo todo.

## Classes de armazenamento

| Classe | Efeito |
|---|---|
| `auto` | padrão das locais; nasce e morre com o bloco |
| `static` | duração do programa; numa local, **mantém o valor** entre chamadas |
| `register` | sugere registrador (dica; pouco relevante hoje) |
| `extern` | declara algo definido em outro arquivo |

```c
void conta(void) {
    static int n = 0;   // inicializa uma vez
    n++;
    printf("%d ", n);
}
// conta(); conta(); conta(); -> 1 2 3
```

## As regiões do processo

| Região | Guarda | Duração |
|---|---|---|
| **Pilha** (cresce ↓) | locais e quadros de função | automática |
| **Heap** (cresce ↑) | blocos de `malloc` | dinâmica |
| **Dados estáticos** | globais e `static` | estática |
| **Código** | instruções (somente leitura) | fixa |

Pilha e heap crescem em direções opostas: é uma forma econômica de deixar espaço livre entre eles.

## Alocação dinâmica

Quando o tamanho só é conhecido em execução, peça memória ao sistema:

```c
int *v = malloc(n * sizeof(int));
if (v == NULL) return 1;

for (int i = 0; i < n; i++) v[i] = i + 1;

free(v);
```

Funções de `<stdlib.h>`:

| Função | Papel |
|---|---|
| `malloc(n)` | aloca `n` bytes (sem zerar) |
| `calloc(n, t)` | aloca e **zera** |
| `realloc(p, n)` | redimensiona |
| `free(p)` | devolve ao sistema |

!!! danger "Vazamento de memória"
    O heap não é liberado sozinho. Se você perde o ponteiro sem `free`, o bloco fica ocupado e inacessível até o processo terminar. Regra: **para cada `malloc`, um `free`**. Cuidado também com usar depois do `free` (*dangling pointer*) e com `free` duplo.

## O que mais cai em prova

- Diferenciar escopo de tempo de vida.
- Prever o valor impresso em casos de sombreamento.
- Efeito de `static` numa variável local.
- Associar local/global/`malloc` às regiões.
- Reconhecer vazamento e ponteiro pendurado.

## Exercícios

**1.** Explique a diferença entre escopo e tempo de vida.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Escopo é a **região do código** onde o nome é visível. Tempo de vida é o **período em que o objeto existe na memória**. Uma variável `static` local, por exemplo, tem escopo local mas tempo de vida do programa inteiro.

</details>

**2.** No código com três `x`, que valores são impressos e por quê?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Imprime **3** dentro do bloco interno (o `x` mais próximo) e **2** depois (o `x` da `main`). A global (`1`) fica oculta pelos dois locais.

</details>

**3.** Por que evitar variáveis globais?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque qualquer função pode alterá-las, dificultando saber onde o valor mudou; elas permanecem na memória durante toda a execução e criam acoplamento entre partes do programa. Prefira parâmetros e retornos.

</details>

**4.** O que `static` faz numa variável local?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Dá a ela duração **estática**: é inicializada uma única vez e mantém o valor entre chamadas, embora continue visível apenas dentro da função. Útil para contadores e caches simples.

</details>

**5.** Onde vivem uma local, uma global e um bloco de `malloc`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Local → **pilha**. Global (e `static`) → **dados estáticos**. `malloc` → **heap**.

</details>

**6.** Leia `n` e aloque um vetor de `n` `double`, preencha, imprima e libere.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
int n;
scanf("%d", &n);
double *v = malloc(n * sizeof(double));
if (!v) return 1;
for (int i = 0; i < n; i++) v[i] = i * 1.5;
for (int i = 0; i < n; i++) printf("%.1f ", v[i]);
free(v);
```

</details>

**7.** O que é vazamento de memória e como evitar?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

É um bloco do heap que continua alocado mas não é mais acessível, porque o único ponteiro para ele foi perdido. Evita-se liberando cada alocação (`free`) e mantendo um único dono claro para cada bloco.

</details>

**8.** Por que `malloc` retorna `void *`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque o alocador não conhece o tipo que será armazenado; `void *` é um ponteiro genérico que pode ser convertido para qualquer tipo. Em C, a conversão é implícita; o cast é opcional.

</details>

**9.** Por que testar se `malloc` retornou `NULL`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque a alocação pode falhar (memória insuficiente) e devolver `NULL`. Usar esse ponteiro causa comportamento indefinido; testar permite tratar o erro de forma controlada.

</details>

**10.** Por que pilha e heap crescem em direções opostas?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Para compartilhar o espaço livre entre as duas regiões: a pilha cresce para baixo e o heap para cima, aproveitando o máximo de memória disponível sem reservar áreas fixas grandes para cada uma.

</details>
