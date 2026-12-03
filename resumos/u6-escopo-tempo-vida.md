# Unidade 6 — Escopo e tempo de vida (revisão)

## Ideia central
**Escopo** = onde a variável é visível. **Tempo de vida** = por quanto tempo ela existe. São propriedades independentes, ligadas às **regiões de memória**.

## Escopo
- **Global**: fora de todas as funções; visível no programa todo.
- **Local**: dentro de um bloco `{ }`; visível só ali.
- **Sombreamento** (*shadowing*): a variável mais interna oculta a de mesmo nome mais externa.

```c
int x = 1;
int main(void) {
    int x = 2;
    { int x = 3; printf("%d", x); } // 3
    printf("%d", x);                // 2
}
```
Evite globais: qualquer parte altera, dificulta manutenção e ocupa memória o tempo todo.

## Classes de armazenamento
| Classe | Efeito |
|---|---|
| `auto` | padrão das locais (pilha) |
| `static` | duração estática; numa local, **preserva o valor** entre chamadas |
| `register` | sugere registrador (dica; pouco usada) |
| `extern` | definida em outro arquivo (ligação) |

```c
void conta(void) { static int n = 0; n++; printf("%d ", n); }
// conta(); conta(); conta(); -> 1 2 3
```

## Regiões e durações
| Região | Guarda | Duração |
|---|---|---|
| **Pilha** (cresce ↓) | locais e quadros | **automática** |
| **Heap** (cresce ↑) | `malloc`/`free` | **dinâmica** |
| **Dados estáticos** | globais e `static` | **estática** |
| **Código** | instruções | fixa |

## Alocação dinâmica
Funções de `<stdlib.h>`:
- `sizeof(tipo)` → tamanho em bytes;
- `malloc(n)` → `n` bytes ou `NULL`;
- `calloc(n, tam)` → `n` elementos, **zerados**;
- `realloc(p, n)` → redimensiona;
- `free(p)` → libera.

```c
int *v = malloc(n * sizeof(int));
if (v == NULL) return 1;   // SEMPRE teste
for (int i = 0; i < n; i++) v[i] = i + 1;
free(v);
```
O ponteiro do `malloc` é usado como array (`v[i]`).

## Perigos
- **Vazamento** (*leak*): perder o ponteiro sem `free` → bloco ocupado e inacessível.
- **Ponteiro pendurado**: usar depois do `free`.
- **Double free**: liberar duas vezes.
- Regra de ouro: **para cada `malloc`, um `free`**.

## Pegadinhas de prova
- `static` local não é global: escopo continua local, mas o valor sobrevive.
- Heap **não** é liberado sozinho ao fim da função (diferente da pilha).
- `malloc` não zera memória; `calloc` zera.
- Escopo ≠ tempo de vida: uma global pode não ser visível em outro arquivo sem `extern`.

## O que as questões cobram

- **Q1–Q3:** distinguir escopo de tempo de vida, prever sombreamento e justificar evitar globais.
- **Q4:** efeito de `static` numa local.
- **Q5:** mapear local/global/`malloc` para pilha, dados estáticos e heap.
- **Q6:** alocar vetor dinâmico e liberar.
- **Q7–Q9:** vazamento, retorno `void *` e teste de `NULL`.
- **Q10:** por que pilha e heap crescem em sentidos opostos.

## Perguntas-relâmpago
1. Escopo × tempo de vida? 2. O que `static int n` faz numa função? 3. Onde vivem locais, globais e `malloc`? 4. O que é vazamento? 5. `malloc` × `calloc`?
