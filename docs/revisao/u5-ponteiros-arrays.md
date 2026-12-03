# Unidade 5 — Ponteiros e arrays (revisão)

## Explicando sem pressa

Um array é uma **fileira de casas** na memória: todas do mesmo tamanho e uma ao lado da outra. O nome do array aponta para a primeira casa. Quando você escreve `v[i]`, o compilador calcula "saia `i` casas a partir do início e pegue o conteúdo". É só isso.

Um ponteiro é uma variável que guarda um **endereço**. Se o array é a fileira, o ponteiro é um papel com o endereço da primeira casa. A aritmética de ponteiros anda de casa em casa — mas o tamanho de cada passo depende do tipo: em `int`, anda 4 bytes; em `double`, 8.

Essa ligação explica a equivalência central da unidade: `v[i]` e `*(v + i)` são a mesma coisa escrita de dois jeitos.

## Conceitos essenciais

**Arrays.** Índices de 0 a N−1, elementos contíguos. C **não verifica limites**: acessar `v[N]` compila e pode corromper memória. Arrays não podem ser copiados com `=`.

**Matrizes.** `int m[3][2]` é um array de arrays. Na memória, os elementos ficam em ordem de linhas: toda a linha 0, depois a linha 1. Por isso percorrer por linhas é mais eficiente.

**Strings.** São arrays de `char` terminados por `'\0'`. O terminador é o que permite saber onde o texto acaba. `<string.h>` oferece `strlen`, `strcpy`, `strcat` e `strcmp`; `=` e `==` não comparam conteúdo.

**Ponteiros.** `&` obtém o endereço; `*` acessa o conteúdo. Um ponteiro não inicializado é perigoso; use um endereço válido ou `NULL`. `void *` é genérico e exige cast.

**Aritmética de ponteiros.** `p + 1` avança um **elemento**, não um byte. Para `int *`, são 4 bytes; para `double *`, 8. Somar ou subtrair inteiros é a base para percorrer arrays.

**Layout.** Para `T A[N]`, o elemento `A[i]` está em `base + sizeof(T) * i`. A instrução `movl (%rdx,%rcx,4), %eax` faz exatamente esse cálculo para inteiros.

**Array × lista.** Array dá acesso direto O(1) e boa localidade, mas crescer exige copiar. Lista encadeada insere barato, mas acessar o i-ésimo exige percorrer. Não há estrutura "melhor"; há a adequada ao uso.

## Erros comuns

- Achar que `p + 1` anda um byte.
- Passar um array para uma função e achar que ele foi copiado.
- Usar `==` para comparar strings.
- Acessar fora dos limites e esperar um erro.
- Esquecer o `'\0'` ao manipular strings manualmente.

## O que as questões cobram

1. **Maior elemento de um vetor.** Ler os 10 valores e comparar com uma variável `maior`.
2. **Por que `v[i] ≡ *(v+i)`.** Porque `v` aponta para o início e `+i` avança `i` elementos.
3. **Aritmética de ponteiros.** `int *p` em 1000, `p+3 = 1012`; `double *p`, `p+3 = 1024`.
4. **Soma por linha de uma matriz.** Laço externo nas linhas, interno nas colunas.
5. **Contar caracteres sem `strlen`.** Percorrer até encontrar `'\0'`.
6. **Inverter uma string.** Começar do último caractere ou trocar pontas.
7. **Acessar `v[10]` em vetor de 10.** Comportamento indefinido; não há verificação.
8. **Função `dobra(int *v, int n)`.** Percorrer e multiplicar cada elemento por 2.
9. **Endereço de `v[3]`.** Base + 12, com `int` de 4 bytes.
10. **`movl (%rdx,%rcx,4), %eax`.** Lê `base + 4*i`, ou seja, `v[i]`.

## Perguntas-relâmpago

1. **Por que o nome do array "é um ponteiro"?**
   Porque ele representa o endereço do primeiro elemento; não é uma cópia do bloco.

2. **O que muda entre `int *` e `double *` na aritmética?**
   O tamanho do passo: 4 bytes contra 8 bytes por elemento.

3. **Como strings guardam o fim do texto?**
   Com o byte nulo `'\0'`, que não é impresso.

4. **Por que crescer um array é caro?**
   Porque é preciso alocar um bloco maior, copiar tudo e liberar o antigo.

5. **O que acontece ao acessar índice inválido?**
   Nada é verificado; o programa pode ler lixo, corromper dados ou quebrar.
