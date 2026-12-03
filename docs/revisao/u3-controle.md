# Unidade 3 — Estruturas de controle (revisão)

## Ideia central
Controle = **testar** uma condição e **desviar** o fluxo. No nível da máquina, `if`/`while`/`for`/`switch` viram `cmp` + **saltos**.

## Condições em C
**Zero é falso; diferente de zero é verdadeiro.** Logo, `if (num)` equivale a `if (num != 0)`, e `!num` a `num == 0`.

## Condicionais
- `if (cond) { ... } else { ... }`
- Encadeamento: `if / else if / else`.
- **Pegadinha**: `if (cond);` cria um `if` vazio e a linha seguinte executa **sempre**.
- **Dangling else**: o `else` liga-se ao `if` **mais próximo**, não à indentação.
- **Ternário**: `z = (x > y) ? x : y;` (produz valor).

## `switch`
Compara `int`/`char` com constantes. Cada `case` é ponto de entrada; sem `break` ocorre **fallthrough** (vaza para o próximo caso — útil para agrupar vogais, por exemplo). `default` é opcional. Só testa **igualdade** com constantes (não aceita faixas nem condições).

## Laços
| Laço | Teste | Executa |
|---|---|---|
| `while` | antes | 0+ vezes |
| `for` | antes | 0+ vezes |
| `do-while` | depois | 1+ vez |

- `for (init; cond; passo)`: init → cond → corpo → passo → cond...
- Cláusulas podem ser omitidas (`for (;;)` = infinito); vírgula permite múltiplas expressões.
- `do-while` exige `;` final.
- **Laço infinito**: a condição nunca fica falsa (esqueceu de atualizar a variável, ou `;` após `while`).

## `break`, `continue`, `goto`
- `break`: encerra o laço/`switch` por completo.
- `continue`: abandona só a iteração atual.
- `goto`: salta para um rótulo; uso aceitável = sair de laços aninhados. Fora isso, gera "código espaguete".

## Controle na máquina
Flags de 1 bit da última operação:
| Flag | Significado |
|---|---|
| `ZF` | resultado zero |
| `SF` | resultado negativo |
| `CF` | carry (estouro sem sinal) |
| `OF` | overflow em complemento de dois |

`cmp a, b` calcula `b - a` só para ajustar flags. Saltos: `jmp` (incondicional), `je`, `jne`, `jl`, `jg`...

`if (x < y)` vira algo como:
```
cmpq %rsi, %rdi
jge  .L2      ; se x >= y, salta
...           ; ramo then
jmp  .Lfim
.L2: ...      ; ramo else
```
Laço = `cmp` + salto **para trás**. É o mesmo padrão que o `objdump` mostra.

## Pegadinhas de prova
- `switch` sem `break` não é erro de compilação — é lógica.
- `continue` em `while` pode causar loop infinito se pular a atualização.
- `do-while` sempre executa ao menos uma vez (bom para menus).
- Ternário não substitui `if` com efeitos colaterais complexos.

## O que as questões cobram

- **Q1–Q2:** laços simples e conversão `for` ↔ `while`.
- **Q3–Q4:** `%` para par/ímpar e ternário para máximo.
- **Q5:** por que `if (x = 5)` é sempre verdadeiro.
- **Q6:** `switch` com `break` e `default`.
- **Q7:** diferença `while` × `do`-`while` e caso de uso.
- **Q8:** prever a saída com `continue`.
- **Q9:** laços aninhados (matriz/tabuada).
- **Q10:** reconhecer `cmp` + salto condicional no `objdump`.

## Perguntas-relâmpago
1. Por que `if (x = 5)` é sempre verdadeiro? 2. Diferença `while` × `do-while`? 3. O que imprime o laço com `continue` para pares de 1 a 6? (1 3 5) 4. Quais flags existem? 5. Que par de instruções traduz um `if`? (`cmp` + salto condicional)
