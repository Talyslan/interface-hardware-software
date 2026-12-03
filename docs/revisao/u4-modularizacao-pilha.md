# Unidade 4 — Modularização e a pilha (revisão)

## Explicando sem pressa

Funções existem para não repetir código e para dar nome a uma tarefa. Em vez de um `main` gigante, você escreve pequenas funções com responsabilidades claras e as chama. O programa fica mais fácil de ler, testar e corrigir.

Por baixo, chamar uma função é mais do que "pular para outro lugar". A máquina precisa lembrar **para onde voltar**, guardar as variáveis locais e passar os argumentos. Ela faz isso com uma **pilha**: uma estrutura em que o último a entrar é o primeiro a sair, como uma pilha de pratos.

## Conceitos essenciais

**Declaração e protótipo.** A função precisa ser conhecida antes do uso. Se você a define depois da `main`, declare antes um protótipo com a assinatura. Cada parâmetro precisa do próprio tipo.

**Passagem por valor.** Em C, a função recebe sempre uma **cópia**. Alterar o parâmetro não altera a variável original. Para alterar, passe o endereço e use ponteiro: a função mexe no valor apontado.

```c
void soma_um(int *n) { (*n)++; }
soma_um(&x);
```

É exatamente o que `scanf` faz. Arrays são um caso especial: o que se passa é o endereço do primeiro elemento, então alterações dentro da função afetam o vetor original.

**Recursão.** Uma função pode chamar a si mesma. Precisa de **caso-base** (quando parar) e **passo recursivo** (que se aproxima do caso-base). Sem isso, a pilha cresce até estourar.

**Quadro de pilha.** Cada chamada cria um quadro com argumentos, endereço de retorno, registradores salvos e variáveis locais. `%rsp` aponta para o topo; a pilha cresce para endereços menores. `call` empilha o retorno; `ret` desempilha e volta.

**Buffer overflow.** Arrays locais ficam na pilha, ao lado do endereço de retorno. Se um programa escreve além do limite, pode sobrescrever esse endereço. `gets` não limita a leitura e por isso foi removida do padrão; use `fgets`, que respeita o tamanho.

**Compilação separada.** Cada `.c` vira um `.o`. O ligador junta os objetos e resolve símbolos entre eles e as bibliotecas. Bibliotecas estáticas são copiadas para o executável; dinâmicas são carregadas em tempo de execução.

## Erros comuns

- Achar que alterar o parâmetro dentro da função altera a variável do chamador.
- Esquecer o caso-base da recursão.
- Usar `gets` ou `scanf("%s")` sem limite de tamanho.
- Confundir "endereço de retorno" com "valor de retorno".
- Achar que o ligador compila; ele só combina o que já foi compilado.

## O que as questões cobram

1. **Escrever `maior(x, y)`.** Retornar o maior com `if` ou ternário.
2. **Valor × referência.** Por valor, a função recebe cópia; por referência, recebe endereço e altera o original. `scanf` usa `&` para escrever na variável.
3. **Trocar dois valores.** `void troca(int *a, int *b)` com variável temporária; chamada com `&`.
4. **Soma recursiva de 1 a n.** Caso-base `n <= 0`; passo `n + soma(n-1)`.
5. **Versão iterativa.** Um `for` acumulando; usa memória constante, enquanto a recursiva empilha quadros.
6. **Endereço de retorno.** Fica no quadro, empilhado por `call` e consumido por `ret`.
7. **Recursão sem base.** Cada chamada empilha e nunca desempilha; a pilha estoura.
8. **Perigo do `gets`.** Não conhece o tamanho do buffer; `fgets` limita e termina com `'\0'`.
9. **Compilar dois arquivos.** `gcc -c main.c`, `gcc -c util.c`, `gcc -o app main.o util.o`.
10. **Entrar e sair de função.** `call` na chamada e `ret` no retorno.

## Perguntas-relâmpago

1. **Por que C é "sempre por valor"?**
   Porque a função recebe cópias dos argumentos; para alterar o original, é preciso passar o endereço.

2. **O que há em um quadro de pilha?**
   Argumentos, endereço de retorno, registradores salvos e variáveis locais.

3. **Por que a recursão consome mais memória?**
   Porque mantém vários quadros ativos ao mesmo tempo, um por chamada.

4. **O que o ligador resolve?**
   Referências entre objetos e bibliotecas, produzindo um executável com todos os símbolos resolvidos.

5. **Como evitar buffer overflow na leitura?**
   Usando funções com limite de tamanho, como `fgets(buf, sizeof(buf), stdin)`.
