# Resumos de revisão — Interface Hardware/Software

Versão condensada (1 página por unidade) do material do Prof. Leo Fernandes (IFAL). Fonte: https://leofernandesmo.github.io/hwsw-material/


---

# Unidade 0 — Introdução, abstração e ferramentas (revisão)

## Ideia central
Um programa em alto nível não roda direto: atravessa camadas de tradução até virar binário. Entender essa cadeia é entender a **interface hardware/software**. A frase que costura tudo: **informação = bits + contexto** — o mesmo padrão de bits pode ser inteiro, float, caractere ou instrução; o **tipo** é a interpretação.

## Pipeline de tradução (gcc)
| Fase | Ferramenta | Entrada → Saída |
|---|---|---|
| Pré-processamento | `cpp` | `ola.c` → `ola.i` (expande `#include`/`#define`) |
| Compilação | `cc1` | `ola.i` → `ola.s` (assembly) |
| Montagem | `as` | `ola.s` → `ola.o` (objeto realocável) |
| Ligação | `ld` | `ola.o` + bibliotecas → `ola` (executável) |

Depois entra o **carregador** (loader) do SO, que copia o executável para a memória e inicia o processo.
Comandos: `gcc -E` (só pré-processa), `-S` (assembly), `-c` (objeto), `-o` (executável).

## Métodos de implementação
- **Compilação** (C, C++): tradução inteira para código de máquina; execução rápida.
- **Interpretação pura** (JS, PHP): executa sentença a sentença; 10–100× mais lenta; erros apontam para o fonte.
- **Híbrido** (Java, Python): compila para **bytecode**, interpretado por uma **VM**; **JIT** compila trechos quentes em tempo de execução.

## Como o hardware executa
Ciclo: **busca → decodifica → executa → atualiza o PC**. O **PC** guarda o endereço da próxima instrução; **ISA** define o conjunto de instruções. Operações básicas: `Load`, `Store`, `Operate`, `Jump`.

**Von Neumann**: memória única para dados e instruções, separada da CPU — base das linguagens imperativas (variável = célula, atribuição = move dados, iteração = instruções adjacentes). A ligação CPU–memória limitada é o **gargalo de von Neumann**.

## Hierarquia de memória e SO
Registradores → L1 → L2 → L3 → DRAM → SSD/disco → rede: cada nível é **cache** do abaixo; funciona pela **localidade** (temporal e espacial).

SO oferece três abstrações: **processo** (programa em execução, com CPU/memória "só para si"), **memória virtual** (espaço de endereços privado e uniforme) e **arquivo** (todo dispositivo de E/S como sequência de bytes).

## Paradigmas e critérios (Sebesta)
Paradigmas: imperativo/procedural (C), orientado a objetos (Java/C++), funcional (Lisp/Haskell), lógico (Prolog). Scripts são imperativas — o que as une é a **implementação** (interpretação).

Critérios: **legibilidade, facilidade de escrita, confiabilidade, custo** — costumam entrar em conflito (ex.: Java checa índice de vetor = mais confiável, mais lento).

## Fórmula
Lei de Amdahl: se fração α é acelerada k vezes,
\[ S = \frac{1}{(1-\alpha) + \alpha/k} \]
Ex.: α = 0,6 e k = 3 → S ≈ 1,67×.

## Pegadinhas de prova
- Pré-processador **não entende C**; só manipula texto.
- Assembly é saída comum a compiladores de linguagens diferentes.
- Interpretação pura não gera código de máquina; híbrido gera **bytecode**.
- O gargalo de von Neumann é a **conexão** CPU–memória, não a CPU.
- Acelerar parte pequena do sistema rende pouco (Amdahl).

## Perguntas-relâmpago
1. Quatro fases + ferramentas + arquivos? 2. Diferença compilação/interpretação/híbrido? 3. O que o PC faz após um `Jump`? 4. Três abstrações do SO? 5. Por que von Neumann favorece linguagens imperativas?

---

# Unidade 1 — Representação de dados (revisão)

## Ideia central
Tudo é bit; o **tipo** dá o contexto. Três leituras do mesmo padrão: **sem sinal**, **complemento de dois** e **ponto flutuante**. Como o número de bits é finito, operações podem **estourar** (overflow).

## Bytes, endereços e bases
- Memória = vetor de **bytes** (8 bits), cada um com um **endereço**.
- **Palavra** de w bits → espaço de endereços de 0 a \(2^w-1\) (32 bits = 4 GB; 64 bits = 16 EB).
- Hexadecimal: cada dígito = 4 bits (conversão imediata). `0x` em C.

## Inteiros
Sem sinal: \(B2U_w = \sum x_i 2^i\); faixa \(0\) a \(UMax = 2^w-1\).

Complemento de dois: o bit mais significativo pesa **negativo**:
\[ B2T_w = -x_{w-1}2^{w-1} + \sum_{i=0}^{w-2} x_i 2^i \]
Faixa assimétrica: \(TMin = -2^{w-1}\), \(TMax = 2^{w-1}-1\) (8 bits: −128 a 127). Todos os bits em 1 = −1.

**Overflow** é circular (módulo \(2^n\)): `unsigned char 255+1 → 0`; `signed char 127+1 → -128`.

**Signed × unsigned**: na comparação, o signed é convertido para unsigned → `-1 < 0U` é **falso** (−1 vira \(2^{32}-1\)).

## Operadores bit a bit
`&` (E), `|` (OU), `~` (NÃO), `^` (XOR). Uso típico: **mascaramento**.
- extrair byte baixo: `x & 0xFF`
- ligar bit 4: `x | (1u << 4)`
- desligar: `x & ~0xFFu`
- inverter bit 0: `x ^ 1u`

**Lógicos** `&&`, `||`, `!` retornam 0/1 e fazem **curto-circuito** (`p && *p` é seguro).

## Deslocamentos
- `x << k` = multiplicar por \(2^k\) (preenche com zeros).
- `x >> k`: **lógico** (unsigned, zeros) ou **aritmético** (signed, copia o bit de sinal) = dividir por \(2^k\).
- **Precedência**: `+` antes de `<<`; `1 << 2 + 3` = `1 << 5` = 32. Use parênteses.

## Caracteres e endianness
`char` = 1 byte; ASCII: `'A'=65`, `'a'=97`, `'0'=48`; string termina em `'\0'`.
**Little endian**: byte menos significativo primeiro (Intel/ARM). **Big endian**: mais significativo primeiro (redes, algumas IBM). Para `0x01234567`: LE = `67 45 23 01`; BE = `01 23 45 67`.

## IEEE 754
\(V = (-1)^s \times M \times 2^E\). Campos:
| Formato | Sinal | Expoente | Fração |
|---|---|---|---|
| float | 1 | 8 | 23 |
| double | 1 | 11 | 52 |

- **Normalizado**: \(E = e - Bias\), Bias = 127 (float) / 1023 (double); mantissa \(M = 1,f\) (**1 implícito**).
- **Denormalizado** (`exp`=0): \(M = 0,f\), números perto de zero.
- **Especiais** (`exp`=1): fração 0 → ±∞; fração ≠ 0 → **NaN**.

Exemplo 6,5: \(110{,}1_2 = 1{,}101_2 \times 2^2\) → s=0, e=129, fração `101` + zeros.

Ponto flutuante é **aproximado**: `0.1 + 0.2 != 0.3`; nunca compare com `==`; soma não é associativa.

## Pegadinhas de prova
- `UMax` e `TMax` não são o mesmo número.
- Shift à direita de negativo é **aritmético** (depende do compilador/implementação, mas o esperado é preservar sinal).
- `~` de `unsigned char` promove para `int` — cuidado com casts.
- IEEE 754 não representa todos os decimais exatamente.

## Perguntas-relâmpago
1. −6 em 8 bits? (`11111010`) 2. Por que `-1 < 0U` é falso? 3. `1 << 2 + 3`? (32) 4. Campos e bias do float? 5. Por que `0.1+0.2 != 0.3`?

---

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

## Perguntas-relâmpago
1. `int x = 5/2;` e `float f = 5/2.0;`? (2 e 2.5) 2. Por que inicializar variáveis? 3. `x=10; y=x++;` → ? (y=10, x=11) 4. Expressão para 0 ≤ x ≤ 100? (`x >= 0 && x <= 100`) 5. O que `gcc -S` produz?

---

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

## Perguntas-relâmpago
1. Por que `if (x = 5)` é sempre verdadeiro? 2. Diferença `while` × `do-while`? 3. O que imprime o laço com `continue` para pares de 1 a 6? (1 3 5) 4. Quais flags existem? 5. Que par de instruções traduz um `if`? (`cmp` + salto condicional)

---

# Unidade 4 — Modularização e a pilha (revisão)

## Ideia central
Programas grandes se dividem em **funções** (estrutura + reuso). A chamada de função usa a **pilha**: é o que permite voltar ao ponto certo — e, mal usada, vira **buffer overflow**.

## Funções
`tipo_retorno nome(parâmetros) { corpo }`; declare **antes de usar** ou use **protótipo**:
```c
int quadrado(int a);       // protótipo
int quadrado(int a) { return a * a; }
```
- Cada parâmetro precisa do próprio tipo; sem parâmetros use `void`.
- `return` devolve o valor e **encerra** a função.
- Boa prática: funções de cálculo não fazem E/S (`printf`/`scanf` ficam na `main`).

## Passagem de parâmetros
- **Por valor**: a função recebe uma **cópia**; alterar o parâmetro não muda o original.
- **Por referência**: passa-se o **endereço** (`&` na chamada, `*` na declaração); aí sim altera o original.
  ```c
  void soma_um(int *n) { *n = *n + 1; }
  soma_um(&x);
  ```
- `scanf("%d", &x)` é passagem por referência.
- **Arrays são sempre "por referência"**: passa-se o endereço do primeiro elemento; normalmente um segundo parâmetro informa o tamanho.

## Recursão
Precisa de **caso-base** + **passo recursivo** que se aproxima dele.
```c
int fatorial(int n) {
    if (n == 0) return 1;
    return n * fatorial(n - 1);
}
```
Custo: profundidade N usa N (+1) quadros simultâneos; sem caso-base → *stack overflow*. A versão iterativa usa memória constante.

## Pilha de execução
Estrutura **LIFO**; `%rsp` aponta para o topo; a pilha **cresce para endereços menores**. Cada chamada tem um **quadro** (stack frame):
1. argumentos extras;
2. **endereço de retorno**;
3. registradores salvos;
4. variáveis locais (no topo, perto de `%rsp`).

Instruções: `call Q` empilha o endereço de retorno e desvia; `ret` desempilha e volta.

## Buffer overflow
C não verifica limites de arrays; locais ficam ao lado do endereço de retorno.
```c
char buf[8];
gets(buf);          // NUNCA: não limita o tamanho
fgets(buf, sizeof(buf), stdin);   // seguro: lê no máx. 7 + '\0'
```
Escrever além de `buf` corrompe a pilha: no mínimo quebra no `ret`; no pior caso o atacante controla o endereço de retorno.

## Compilação separada e ligação
```sh
gcc -c main.c          # main.o
gcc -c mat.c           # mat.o
gcc -o app main.o mat.o
```
O **ligador** resolve símbolos entre módulos e bibliotecas:
- **estática** (`.a`): código copiado para o executável;
- **dinâmica** (`.so`/`.dll`): carregada em tempo de execução e compartilhada.
Erro "referência não resolvida" = o ligador não achou a definição.

## Pegadinhas de prova
- "Passagem por referência" em C é feita com **ponteiros**; a linguagem só tem passagem por valor.
- `gets` foi removida do padrão — use `fgets`.
- `call` empilha o endereço de retorno, não os argumentos.
- Recursão sem caso-base não "trava": estoura a pilha.

## Perguntas-relâmpago
1. Diferença valor × referência? 2. O que `call` empilha? 3. Quatro partes de um quadro? 4. Por que `gets` é perigoso? 5. Comandos para compilar dois arquivos e ligar?

---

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

## Perguntas-relâmpago
1. Por que `v[i] ≡ *(v+i)`? 2. `int *p` em 1000; `p+3`? (1012) 3. E `double *p`? (1024) 4. Como copiar strings? (`strcpy`) 5. O que `movl (%rdx,%rcx,4)` calcula?

---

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

## Perguntas-relâmpago
1. Escopo × tempo de vida? 2. O que `static int n` faz numa função? 3. Onde vivem locais, globais e `malloc`? 4. O que é vazamento? 5. `malloc` × `calloc`?

---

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

## Perguntas-relâmpago
1. `struct` × `union` na memória? 2. `p->x` equivale a? 3. Valor de `TER` no enum? 4. `sizeof(struct S1)`? (12) 5. Como reduzir padding?

---

# Unidade 8 — SO e hierarquia de memória (revisão)

## Ideia central
Memória não é um bloco único: é uma **hierarquia** em que cada nível é cache do abaixo. O que faz isso funcionar é a **localidade** dos programas.

## O abismo processador–memória
Processadores ficaram muito mais rápidos que a DRAM. Tecnologias:
| Tecnologia | Onde | Perfil |
|---|---|---|
| SRAM | registradores e caches | muito rápida, cara, pequena |
| DRAM | memória principal | rápida, capacidade média |
| SSD/disco | armazenamento | lento, enorme, barato |

## Localidade
- **Temporal**: dado acessado agora tende a ser acessado de novo em breve (ex.: `sum` no laço).
- **Espacial**: endereços vizinhos tendem a ser acessados (ex.: percorrer array em ordem).

Percorrer `v[0], v[1], ...` é **stride-1** (melhor localidade). Quanto maior o passo, pior.

## Hierarquia
Registradores (0 ciclos) → L1 (~4) → L2 (~10) → L3 (~50) → DRAM (~200) → SSD/disco (milhões). Dados sobem/descem em **blocos**.

## Caches
- **Hit**: dado está na cache → rápido.
- **Miss**: busca o **bloco** no nível abaixo e guarda; pode remover outro (política **LRU**).
Aceleram por localidade temporal (reuso) e espacial (bloco traz vizinhos). Tudo é automático por hardware — mas o **padrão de acesso** do programa decide os hits.

## Código amigável à cache
Matrizes em C são **row-major**. Somar por linhas = stride-1 (ótimo); por colunas = stride-N (péssimo), mesmo resultado numérico, desempenho muito diferente:
```c
for (i...) for (j...) s += a[i][j];   // rápido
for (j...) for (i...) s += a[i][j];   // lento
```

## Memória virtual
Endereços **virtuais** são traduzidos para físicos pela **MMU** com ajuda do SO. Três papéis:
1. **Cache**: páginas (tipicamente 4 KB) no disco; DRAM é cache delas; ausência = **page fault**.
2. **Gerência**: cada processo vê seu próprio espaço de endereços, uniforme e privado.
3. **Proteção**: impede um processo de acessar a memória de outro/kernel.

## SO
Camada entre aplicação e hardware; abstrações: **processo**, **memória virtual**, **arquivo**.

## Pegadinhas de prova
- Localidade é propriedade do **programa**, não da cache.
- Hit/miss é decidido por hardware; a ordem dos laços é decisão do programador.
- Page fault não é erro fatal: o SO traz a página do disco.
- Memória virtual não é "memória no disco"; é a **ilusão** de espaço contínuo.

## Perguntas-relâmpago
1. Localidade temporal × espacial? 2. Hit × miss? 3. Por que por linhas é mais rápido? 4. Três papéis da memória virtual? 5. O que é page fault?

---

# Unidade 9 — Otimização de desempenho (revisão)

## Ideia central
Correção vem primeiro. Otimizar é **medir**, achar o **gargalo** e só então transformar — sempre preservando o comportamento.

## Níveis de otimização
| Nível | Efeito |
|---|---|
| `-O0` | sem otimização (padrão) |
| `-O1` | básicas, já melhora bastante |
| `-O2` | padrão da indústria |
| `-O3` | mais agressivo, pode aumentar o código |

Só ligar `-O2` pode dobrar a velocidade sem esforço.

## Limite do compilador: aliasing
```c
void twiddle1(long *xp, long *yp) { *xp += *yp; *xp += *yp; }
void twiddle2(long *xp, long *yp) { *xp += 2 * *yp; }
```
Se `xp == yp`, `twiddle1` quadruplica e `twiddle2` triplica. Como o compilador **não sabe** se os ponteiros se sobrepõem (*memory aliasing*), não pode trocar um pelo outro. O programador precisa escrever código otimizável.

## Meça antes
- Use **profiler** para achar o gargalo; intuição costuma errar.
- **Lei de Amdahl**: acelerar parte pequena rende pouco.
- Métrica de laços no CSAPP: **CPE** (ciclos por elemento).

## Code motion
Mover cálculo **invariante** para fora do laço.
```c
// O(n²): strlen a cada iteração
for (int i = 0; i < strlen(s); i++) ...
// O(n): calcula uma vez
int len = strlen(s);
for (int i = 0; i < len; i++) ...
```
Para ~1 milhão de caracteres: minutos × milissegundos (ganho > 500.000×). O compilador muitas vezes não pode fazer isso sozinho (não sabe se `strlen` tem efeito colateral).

## Acumulador local
```c
for (...) *dest = *dest OP data[i];   // 2 acessos à memória por volta
acc = IDENT;
for (...) acc = acc OP data[i];       // acumula em registrador
*dest = acc;                          // escreve uma vez
```
Ganho típico de **2× a 5×**.

## ILP e paralelismo
Processadores modernos executam várias instruções em paralelo/fora de ordem (**ILP**).
- **Loop unrolling**: mais trabalho por iteração, menos custo de controle.
- **Múltiplos acumuladores**: quebram a **cadeia de dependências**; duas somas independentes rodam em paralelo.
```c
data_t acc0 = IDENT, acc1 = IDENT;
for (i = 0; i < n; i += 2) {
    acc0 = acc0 OP data[i];
    acc1 = acc1 OP data[i+1];
}
result = acc0 OP acc1;
```
Ganho satura: 2 acumuladores ≈ 2×; 4 rende menos que 4× (limites do hardware e combinação final).

## Localidade também é otimização
Percorrer matriz por linhas (stride-1) em vez de colunas pode ser várias vezes mais rápido sem mudar o algoritmo (Unidade 8).

## Pegadinhas de prova
- Otimizar sem medir costuma acelerar o que não importa.
- `-O2` não corrige código com comportamento indefinido (ex.: overflow com sinal).
- Unrolling e múltiplos acumuladores não mudam o resultado, só a ordem das operações — cuidado com ponto flutuante (não associativo).
- Ganho de ILP não é linear.

## Perguntas-relâmpago
1. Por que `twiddle1` ≠ `twiddle2`? 2. O que é CPE? 3. Por que `lower1` é O(n²)? 4. O que é code motion? 5. Como dois acumuladores aceleram?

---

# Apêndice A — Arquitetura de processador (Y86-64) (revisão)

## Ideia central
Abrir a "caixa-preta": como o hardware **implementa** uma ISA. A **Y86-64** é uma versão didática e simplificada do x86-64 (CSAPP cap. 4): menos tipos, instruções e modos de endereçamento — só palavras de 8 bytes.

## ISA × microarquitetura
- **ISA**: o que o programador vê (instruções, registradores, efeitos).
- **Microarquitetura**: como isso é construído em hardware (datapath, controle).

Definir uma ISA = estado + conjunto de instruções/codificação + convenções + exceções.

## Estado visível ao programador
| Componente | O que é |
|---|---|
| 15 registradores | `%rax`…`%r14`, 64 bits; `%rsp` é o ponteiro de pilha |
| Códigos de condição | `ZF`, `SF`, `OF` |
| PC | endereço da instrução atual |
| Memória | vetor de bytes (código + dados) |
| Stat | normal ou exceção |

## Instruções
`halt`, `nop`, `rrmovq`, `irmovq`, `rmmovq`, `mrmovq`, `OPq` (`addq`, `subq`, `andq`, `xorq`), `jXX`, `cmovXX`, `call`/`ret`, `pushq`/`popq`.

O `movq` do x86-64 foi dividido em quatro (`irmovq`, `rrmovq`, `mrmovq`, `rmmovq`) para tornar explícita a origem (imediato/registrador/memória) e o destino — simplifica o hardware.

## Seis etapas de execução
1. **Busca** (*fetch*): lê bytes no PC; calcula `valP`.
2. **Decodificação**: lê operandos (`valA`, `valB`).
3. **Execução**: ALU calcula `valE`; ajusta flags.
4. **Memória**: lê/escreve (`valM`).
5. **Escrita** (*write back*): grava registradores.
6. **Atualização do PC**.

Traço de `subq %rdx, %rbx` com `%rdx=9`, `%rbx=21`: busca `0x61 0x23` em `0x014` (`valP=0x016`); `valE=12`; `%rbx=12`; `PC=0x016`.

## SEQ
Implementação **sequencial**: uma instrução inteira por ciclo de clock. Correta, mas o relógio precisa ser lento o bastante para a pior etapa → desperdício de hardware.

## Pipelining
Linha de montagem: estágios independentes, várias instruções em andamento ao mesmo tempo, uma entra por ciclo.
- **Não** reduz a latência de uma instrução.
- Aumenta a **vazão** (instruções concluídas por segundo) — até ~5× com 5 estágios em regime.

**Riscos (hazards)**: dependência entre instruções no pipeline ou desvio que muda o fluxo. Soluções: *forwarding*, bolhas, previsão de desvio.

## Pegadinhas de prova
- Pipeline aumenta vazão, não velocidade individual.
- SEQ não é "errada"; é correta, porém ineficiente.
- `%rsp` é usado por `pushq`/`popq`, `call`/`ret`.
- Flags são ajustadas por operações aritméticas e por `cmp`, não por `mov`.

## Perguntas-relâmpago
1. ISA × microarquitetura? 2. Cinco componentes do estado? 3. Seis etapas? 4. Por que SEQ desperdiça? 5. O que é hazard?

---

# Apêndice B — Python e C: comparativo (revisão)

## Ideia central
Python e C ocupam cantos opostos: Python prioriza **produtividade**; C prioriza **controle e desempenho**. Saber C revela o que Python esconde (memória, tipos, processador).

## Execução
- **C**: compilada para código de máquina; roda direto na CPU; rápido; exige compilar e é específico por arquitetura.
- **Python**: híbrido — compila para **bytecode** e interpreta na **PVM**; roda o `.py` direto; tipicamente 10–100× mais lento.
- Em C, muitos erros aparecem na **compilação**; em Python, só ao executar a linha.

## Tipagem (dois eixos diferentes)
| Eixo | Python | C |
|---|---|---|
| Quando | dinâmica | estática |
| Rigidez | forte (recusa misturar) | fraca (converte sozinha) |

```python
x = 10; x = "texto"      # OK
"5" + 3                  # TypeError
```
```c
int x = 10;
x = "texto";             // erro de compilação
char c = 'A'; int n = c + 1;   // n = 66
double m = 7 / 2;        // 3.0 (divisão inteira antes)
```

## Inteiros
- Python: ilimitados (`2**200` exato).
- C: tamanho fixo; `2000000000 + 2000000000` estoura e vira negativo.

## Divisão
`7 / 2` → Python 3.5 (`//` = 3); C = 3 (inteiro). Média de inteiros precisa de `/ 3.0`.

## Sintaxe e E/S
- Python: indentação; C: chaves `{ }` + `;`; tipos declarados.
- Saída C: `printf` com `%d`, `%s`, `%f`; entrada `scanf` exige `&idade`.
```c
scanf("%49s", nome);
scanf("%d", &idade);
```

## Laços e coleções
- `for i in range(5)` × `for (int i=0; i<5; i++)`.
- **Lista** Python: cresce, mistura tipos, sabe o tamanho, `IndexError`.
- **Array** C: fixo, homogêneo, sem checagem (`v[10]` lê lixo/quebra). Crescer exige `malloc`/`realloc` + cópia.

## Memória
- Python: **garbage collector**; nunca se libera manualmente.
- C: manual — `malloc`/`free`; esquecer = **vazamento**; usar depois do free = bug.

## Quadro-resumo
| Dimensão | Python | C |
|---|---|---|
| Execução | bytecode + PVM | código de máquina |
| Velocidade | 10–100× mais lenta | muito rápida |
| Tipagem | dinâmica e forte | estática e fraca |
| Inteiros | ilimitados | fixos (estouram) |
| `7/2` | 3.5 | 3 |
| Blocos | indentação | `{ }` + `;` |
| Coleção | `list` | array |
| Memória | automática | manual |
| Ponteiros | escondidos | explícitos |
| Foco | produtividade | controle |

## Pegadinhas de prova
- "Tipagem forte" ≠ "tipagem estática": são eixos independentes.
- C é fracamente tipada, mas **estaticamente** tipada.
- Python é dinamicamente tipada, mas **fortemente** tipada.
- Divisão inteira em C é a fonte clássica de médias erradas.

## Perguntas-relâmpago
1. O que significa híbrido? 2. Dinâmica × estática? 3. Forte × fraca? 4. Por que `7/2` difere? 5. Quem libera memória em cada uma?
