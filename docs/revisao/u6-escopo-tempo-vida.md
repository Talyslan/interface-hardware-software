# Unidade 6 — Escopo e tempo de vida (revisão)

## Explicando sem pressa

Toda variável tem duas histórias independentes: **onde ela pode ser usada** (escopo) e **por quanto tempo ela existe** (tempo de vida). Uma variável pode ser visível só dentro de uma função e, ainda assim, continuar existindo entre chamadas — é o caso das `static` locais.

Essas histórias estão ligadas às regiões da memória. Variáveis locais comuns vivem na **pilha** e morrem quando a função retorna. Globais e `static` vivem nos **dados estáticos** e duram o programa inteiro. Blocos de `malloc` vivem no **heap** e duram até você chamar `free`.

## Conceitos essenciais

**Escopo global e local.** Global é declarada fora de funções e visível em todo o arquivo. Local é declarada dentro de um bloco e visível só ali.

**Sombreamento.** Quando um nome interno repete um externo, o interno oculta o outro. Não é erro, mas confunde; evite reutilizar nomes.

**Classes de armazenamento.** `auto` é o padrão das locais. `static` dá duração estática: numa local, o valor sobrevive entre chamadas. `register` é apenas uma sugestão. `extern` indica que a definição está em outro arquivo.

**Regiões.** Pilha (locais e quadros, cresce para baixo), heap (alocação dinâmica, cresce para cima), dados estáticos (globais e `static`) e código (instruções). Pilha e heap crescem em sentidos opostos para compartilhar o espaço livre.

**Alocação dinâmica.** `malloc(n)` reserva `n` bytes sem zerar; `calloc` zera; `realloc` redimensiona; `free` devolve. O retorno de `malloc` é `void *`, um ponteiro genérico. Sempre teste se veio `NULL`.

**Vazamento e ponteiro pendurado.** Se você perde a referência de um bloco sem liberar, ele fica ocupado e inacessível: vazamento. Se usa um ponteiro depois do `free`, o comportamento é indefinido. Regra prática: um `malloc`, um `free`.

## Erros comuns

- Achar que `static` local vira global: o escopo continua local.
- Achar que a pilha libera o heap ao sair da função.
- Usar `malloc` sem testar `NULL`.
- Esquecer o `free` em todos os caminhos de saída.
- Liberar duas vezes o mesmo bloco.

## O que as questões cobram

1. **Escopo × tempo de vida.** Escopo é visibilidade no código; tempo de vida é existência na memória.
2. **Sombreamento com três `x`.** Imprime 3 no bloco interno e 2 depois; a global fica oculta.
3. **Por que evitar globais.** Qualquer função altera, dificulta rastrear e cria acoplamento.
4. **O que `static` faz numa local.** Inicializa uma vez e preserva o valor entre chamadas.
5. **Onde cada variável vive.** Local na pilha; global em dados estáticos; `malloc` no heap.
6. **Vetor dinâmico de `double`.** `malloc(n * sizeof(double))`, usar e `free`.
7. **O que é vazamento.** Bloco alocado e inacessível por falta de `free`.
8. **Por que `malloc` retorna `void *`.** Porque não conhece o tipo; o ponteiro é genérico.
9. **Por que testar `NULL`.** Porque a alocação pode falhar e o uso do ponteiro inválido é indefinido.
10. **Por que pilha e heap crescem em sentidos opostos.** Para aproveitar o mesmo espaço livre entre as duas regiões.

## Perguntas-relâmpago

1. **Uma variável `static` local é global?**
   Não. O nome só é visível na função, mas o valor dura o programa inteiro.

2. **Quem libera a memória da pilha?**
   O próprio mecanismo de chamada, ao retornar da função.

3. **`malloc` zera a memória?**
   Não. Para memória zerada, use `calloc`.

4. **O que é ponteiro pendurado?**
   Um ponteiro que aponta para memória já liberada; usá-lo é comportamento indefinido.

5. **Por que a alocação dinâmica existe?**
   Porque há casos em que o tamanho só é conhecido durante a execução.
