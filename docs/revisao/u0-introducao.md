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

## O que as questões cobram

As 10 questões giram em torno de:
- **Q1:** ordem das fases de tradução, ferramenta e produto de cada uma.
- **Q2:** dar um exemplo **próprio** de "bits + contexto" (não repetir o do texto).
- **Q3:** papel do PC e o que um `Jump` faz com ele.
- **Q4–Q5:** justificar a hierarquia, definir localidade e citar as três abstrações do SO.
- **Q6:** ler o assembly de `gcc -S` e achar a chamada de `printf`/`puts`.
- **Q7–Q8:** comparar compilação, interpretação e híbridos; explicar von Neumann.
- **Q9:** critérios de Sebesta com um trade-off concreto.
- **Q10:** aplicar Amdahl (α = 0,5 e k = 4 → 1,6×).

## Perguntas-relâmpago
1. Quatro fases + ferramentas + arquivos? 2. Diferença compilação/interpretação/híbrido? 3. O que o PC faz após um `Jump`? 4. Três abstrações do SO? 5. Por que von Neumann favorece linguagens imperativas?
