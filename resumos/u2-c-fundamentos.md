# Unidade 2 — C: fundamentos (revisão)

## Ideia central
Uma **variável** é uma região de memória **nomeada e tipada**. C exige declarar tipos, compilar antes de rodar e gerenciar memória — o oposto do Python (ver Apêndice B).

## Estrutura e tipos
- `main` é o ponto de entrada; `#include <stdio.h>` traz `printf`/`scanf`; comandos terminam em `;`; blocos usam `{ }`.
- Tipos: `char` (8), `int` (32), `float` (32), `double` (64), `void`.
- Modificadores: `signed`, `unsigned` (dobra o alcance positivo), `short` (16), `long`.
- **Lixo de memória**: variável não inicializada contém valor imprevisível — inicialize antes de ler.
- Identificadores: letras/números/`_`, não começam com número, *case-sensitive*, não podem ser palavra-chave.

## Entrada e saída
Especificadores: `%c`, `%d`/`%i`, `%u`, `%f`, `%s`, `%x`, `%p`, `%e`.
- `printf` **sem** `&`; `scanf` **com** `&` (para tipos básicos).
- `scanf("%d/%d/%d", &d, &m, &a)` impõe formato.
- `getchar()`/`putchar()` para um caractere.
- `%.2f` = duas casas decimais.

## Constantes e escapes
- `#define PI 3.1415`: substituição de texto **antes** de compilar (pré-processador).
- `const float PI = ...`: variável somente leitura.
- Sufixos: `3.14F` (float), `10L` (long), `453U` (unsigned).
- Escapes: `\n`, `\t`, `\\`, `\"`, `\'`, `\0`, `\a`.

## Operadores
- **Aritméticos**: `+ - * / %`; `/` entre inteiros é **divisão inteira** (`5/4 == 1`); basta um real (`5/4.0`) para obter 1.25.
- **Relacionais** retornam 1/0: `> >= < <= == !=`.
- **Lógicos**: `&&`, `||`, `!` (com curto-circuito).
- **`=` atribui, `==` compara** — `if (x = 5)` é sempre verdadeiro.
- **Atribuição simplificada**: `x += 5`; cuidado: `x *= y - 10` é `x = x * (y - 10)`.
- **Incremento**: `++x` incrementa antes; `x++` usa antes.
- **Cast**: `(float) a / b`.
- **Precedência** (resumo): `()` → unários → `* / %` → `+ -` → shifts → relacionais → igualdade → `& ^ |` → `&& ||` → `?:` → atribuição → `,`.

## Do C ao código de máquina
`gcc -S` gera assembly (legível); o montador gera bytes. Exemplo de `int soma(int x, int y){return x+y;}` em x86-64 `-O0`:
```
55 48 89 e5 89 7d fc 89 75 f8 8b 45 f8 03 45 fc 5d c3
```
Três níveis do mesmo programa: C → assembly (`addl ...`) → bytes (`03 45 fc`). `objdump -d` mostra os dois últimos. A ISA define o que a CPU entende.

## Pegadinhas de prova
- `5 / 2` é 2, não 2.5; média de inteiros precisa de `/ 3.0` ou cast.
- Esquecer `&` no `scanf` compila, mas grava em endereço inválido.
- `#define` não é variável; não tem tipo nem escopo.
- `=` dentro de `if` é erro silencioso.
- `sizeof`/tipos variam por arquitetura (os tamanhos da tabela são típicos).

## O que as questões cobram

- **Q1 e Q10:** escrever programas completos com `scanf`/`printf` (soma e IMC).
- **Q2–Q4:** const × variável, lixo de memória e validade de identificadores.
- **Q5:** comportamento de especificador de formato incompatível (`%d` com `float`).
- **Q6:** divisão inteira × real (`5/2` e `5/2.0`).
- **Q7:** pré × pós-incremento.
- **Q8:** condição de faixa (`0 <= x <= 100` não funciona como parece).
- **Q9:** `=` dentro de `if`.

## Perguntas-relâmpago
1. `int x = 5/2;` e `float f = 5/2.0;`? (2 e 2.5) 2. Por que inicializar variáveis? 3. `x=10; y=x++;` → ? (y=10, x=11) 4. Expressão para 0 ≤ x ≤ 100? (`x >= 0 && x <= 100`) 5. O que `gcc -S` produz?
