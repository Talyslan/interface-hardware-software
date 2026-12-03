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

## O que as questões cobram

- **Q1–Q3:** escrever funções, explicar valor × referência e fazer `troca` com ponteiros.
- **Q4–Q5:** recursão com caso-base e comparação com a versão iterativa (memória).
- **Q6–Q7:** endereço de retorno e por que recursão sem base estoura a pilha.
- **Q8:** perigo do `gets` e reescrita com `fgets`.
- **Q9:** compilação separada e ligação (`gcc -c` + `gcc -o`).
- **Q10:** Reconhecer `call`/`ret` no `objdump`.

## Perguntas-relâmpago
1. Diferença valor × referência? 2. O que `call` empilha? 3. Quatro partes de um quadro? 4. Por que `gets` é perigoso? 5. Comandos para compilar dois arquivos e ligar?
