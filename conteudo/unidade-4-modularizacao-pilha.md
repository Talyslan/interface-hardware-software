# Unidade 4 — Funções e a pilha

!!! abstract "Em 30 segundos"
    Funções dividem o problema em partes reutilizáveis. Por baixo, cada chamada empilha um **quadro** com argumentos, endereço de retorno e variáveis locais — e é essa pilha que permite voltar ao lugar certo.

## Por que modularizar

Compare repetir o mesmo laço duas vezes no `main` com escrever uma função:

```c
void tabuada(int n) {
    for (int i = 1; i <= 10; i++)
        printf("%d x %d = %d\n", n, i, n * i);
}
```

Além de evitar repetição, o `main` passa a contar uma história em alto nível. Funções de cálculo devem **receber dados e retornar resultado**, deixando `printf`/`scanf` para quem chama.

## Declaração, protótipo e retorno

```c
int quadrado(int a);          // protótipo: só a assinatura

int main(void) { ... }

int quadrado(int a) { return a * a; }   // definição
```

Cada parâmetro precisa do próprio tipo (`int soma(int x, int y)`). Sem parâmetros, use `void`. `return` devolve o valor e **encerra** a função.

## Passagem por valor × por referência

Em C, argumentos são **sempre passados por valor**: a função recebe uma cópia.

```c
void soma_um(int n) { n++; }   // muda só a cópia
```

Para alterar a variável original, passe o **endereço**:

```c
void soma_um(int *n) { (*n)++; }
soma_um(&x);
```

É exatamente o que `scanf("%d", &x)` faz. Arrays são um caso especial: o que se passa é o endereço do primeiro elemento (por isso não se copia o vetor inteiro), e normalmente se informa o tamanho.

## Recursão

Uma função que chama a si mesma precisa de **caso-base** e **passo recursivo**:

```c
int fatorial(int n) {
    if (n == 0) return 1;        // caso-base
    return n * fatorial(n - 1);  // passo
}
```

A execução tem ida (empilhando chamadas até o caso-base) e volta (combinando resultados). Sem caso-base, a pilha estoura.

## A pilha de execução

A pilha é **LIFO** e cresce para endereços menores. `%rsp` aponta para o topo. Cada chamada cria um **quadro** com:

1. argumentos que não couberam em registradores;
2. **endereço de retorno**;
3. registradores salvos;
4. variáveis locais.

Duas instruções fazem a mágica:

- `call Q` empilha o endereço da instrução seguinte e desvia para `Q`;
- `ret` desempilha esse endereço e volta.

Por isso a recursão funciona: cada `fatorial(n)` tem **seu próprio quadro**, com seu próprio `n`.

## Buffer overflow: quando a pilha quebra

C não verifica limites de arrays, e variáveis locais ficam ao lado do endereço de retorno.

```c
char buf[8];
gets(buf);       // perigoso: escreve o que vier
```

Se o texto passar de 7 caracteres, `gets` invade a pilha. No mínimo o `ret` volta para um endereço inválido; no pior caso, o atacante escolhe esse endereço e desvia a execução.

!!! danger "Nunca use `gets`"
    A função foi removida do padrão. Use `fgets(buf, sizeof(buf), stdin)`, que limita a leitura e sempre termina com `'\0'`.

## Compilação separada e ligação

```bash
gcc -c main.c        # main.o
gcc -c util.c        # util.o
gcc -o app main.o util.o
```

O **ligador** junta os objetos, resolve símbolos entre arquivos e conecta bibliotecas:

- **estáticas** (`.a`): copiadas para dentro do executável;
- **dinâmicas** (`.so`): carregadas em tempo de execução e compartilhadas.

O erro "referência não resolvida" significa que o ligador não achou a definição de algum símbolo.

## O que mais cai em prova

- Passagem por valor × referência (e o `&` do `scanf`).
- Recursão: caso-base, passo e consumo de pilha.
- Partes de um quadro e o papel de `call`/`ret`.
- Por que `gets` é perigoso e como usar `fgets`.
- Comandos de compilação separada e o papel do ligador.

## Exercícios

**1.** Escreva `int maior(int x, int y)`.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
int maior(int x, int y) {
    return (x > y) ? x : y;
}
```

</details>

**2.** Explique a diferença entre passagem por valor e por referência. Por que `scanf` usa `&`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Por valor, a função recebe uma **cópia** e não altera o original. Por referência, recebe o **endereço** e pode alterar o valor apontado. `scanf` precisa escrever na variável do chamador; sem `&`, ela receberia uma cópia inútil (e o programa escreveria em endereço inválido).

</details>

**3.** Escreva `void troca(int *a, int *b)` e comprove na `main`.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
void troca(int *a, int *b) {
    int t = *a; *a = *b; *b = t;
}
int main(void) {
    int x = 2, y = 3;
    troca(&x, &y);
    printf("%d %d\n", x, y);   // 3 2
}
```

Sem ponteiros, a função trocaria apenas as cópias.

</details>

**4.** Escreva uma função recursiva que soma de 1 até `n`.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
int soma(int n) {
    if (n <= 0) return 0;   // caso-base
    return n + soma(n - 1);
}
```

Caso-base: `n <= 0`. Passo: `n + soma(n-1)`, que se aproxima do caso-base.

</details>

**5.** Reescreva o exercício 4 de forma iterativa. Qual usa menos memória?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
int soma(int n) {
    int s = 0;
    for (int i = 1; i <= n; i++) s += i;
    return s;
}
```

A iterativa usa memória **constante**; a recursiva empilha `n+1` quadros ao mesmo tempo. Para `n` grande, a recursiva pode estourar a pilha.

</details>

**6.** O que é o endereço de retorno e onde ele fica?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

É o endereço da instrução que deve executar depois que a função terminar. A instrução `call` o empilha no **quadro da função chamada**, na pilha de execução; `ret` o desempilha e salta para lá.

</details>

**7.** Por que recursão sem caso-base causa *stack overflow*?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Cada chamada empilha um novo quadro e nunca desempilha, porque não há condição de parada. A pilha tem tamanho limitado; ao esgotá-la, o processo é encerrado.

</details>

**8.** Por que `gets` é perigosa? Reescreva de forma segura.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque não conhece o tamanho do buffer e escreve tudo o que o usuário digitar, corrompendo a pilha. Seguro:

```c
char buf[8];
fgets(buf, sizeof(buf), stdin);
```

`fgets` lê no máximo `sizeof(buf)-1` caracteres e garante o `'\0'`.

</details>

**9.** Escreva os comandos para compilar `main.c` e `util.c` separadamente e ligá-los.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```bash
gcc -c main.c
gcc -c util.c
gcc -o app main.o util.o
```

Cada `.c` vira `.o` independente; o terceiro comando chama o ligador.

</details>

**10.** Que instruções você espera ver entrando e saindo de uma função no `objdump`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Na chamada, `call` (empilha o endereço de retorno e desvia). Na saída, `ret` (desempilha e volta). Dentro da função costuma haver ajuste de `%rsp` e salvamento de registradores.

</details>
