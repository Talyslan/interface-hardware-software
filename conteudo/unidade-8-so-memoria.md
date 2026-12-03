# Unidade 8 — Memória em camadas e o SO

!!! abstract "Em 30 segundos"
    Não existe memória rápida, grande e barata ao mesmo tempo. A saída é uma **hierarquia**: níveis pequenos e velozes guardam o que os grandes e lentos provavelmente serão solicitados a entregar. Quem faz essa aposta funcionar é a **localidade**.

## O abismo entre CPU e memória

Processadores ficaram muito mais rápidos que a DRAM. Sem ajuda, a CPU passaria a maior parte do tempo esperando.

| Tecnologia | Onde aparece | Perfil |
|---|---|---|
| SRAM | registradores e caches | muito rápida, cara, pequena |
| DRAM | memória principal | rápida, capacidade média |
| SSD/disco | armazenamento | lento, enorme, barato |

## Localidade: a aposta que dá certo

- **Temporal:** o que foi usado agora tende a ser usado de novo logo (o acumulador de um laço, o corpo do laço).
- **Espacial:** acessar um endereço torna provável acessar os vizinhos (percorrer um vetor em ordem).

Percorrer `v[0], v[1], ...` é **stride-1** — a melhor localidade possível. Saltos maiores pioram o aproveitamento.

## A hierarquia e as caches

```
registradores → L1 → L2 → L3 → DRAM → SSD/disco → rede
```

Cada nível é cache do seguinte. Os dados sobem e descem em **blocos**.

- **Hit:** o dado está na cache.
- **Miss:** não está; busca o bloco no nível abaixo e o guarda, podendo remover outro (política **LRU**).

As caches exploram as duas localidades: reuso (temporal) e vizinhança trazida pelo bloco (espacial). Tudo é automático no hardware — mas o **padrão de acesso** é escolha do programador.

## O mesmo algoritmo, desempenhos opostos

Matrizes em C são **row-major**. Some por linhas:

```c
for (int i = 0; i < M; i++)
    for (int j = 0; j < N; j++)
        s += a[i][j];        // stride-1
```

Agora por colunas:

```c
for (int j = 0; j < N; j++)
    for (int i = 0; i < M; i++)
        s += a[i][j];        // stride-N
```

O resultado é idêntico, mas a segunda versão erra a cache quase sempre. Uma troca de laços pode custar (ou economizar) um fator enorme de tempo.

## Memória virtual

A MMU traduz **endereços virtuais** em físicos, com ajuda do SO. Três papéis:

1. **Cache de páginas:** o espaço de cada processo é dividido em páginas (tipicamente 4 KB) mantidas no disco; a DRAM funciona como cache. Página ausente gera **page fault**, e o SO a traz.
2. **Gerência:** cada processo enxerga um espaço de endereços próprio, contínuo e privado.
3. **Proteção:** como todo acesso passa pela tradução, o SO impede que um processo leia ou escreva a memória de outro.

## Fechando o ciclo com o SO

As três abstrações da Unidade 0 voltam aqui: **processo** (ilusão de CPU e memória exclusivas), **memória virtual** (espaço privado e uniforme) e **arquivo** (E/S como sequência de bytes). Do bit à aplicação, é essa a interface hardware/software.

## O que mais cai em prova

- Definir e reconhecer localidade temporal e espacial.
- hit/miss e o papel do bloco.
- Por que a ordem dos laços muda o desempenho (row-major).
- Os três papéis da memória virtual.
- Page fault e proteção entre processos.

## Exercícios

**1.** Por que a memória é organizada em hierarquia?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque velocidade, capacidade e custo não crescem juntos. A hierarquia combina níveis rápidos e caros (perto da CPU) com níveis lentos e baratos, usando os primeiros como cache dos segundos. Assim o custo médio por byte cai sem perder muito desempenho.

</details>

**2.** Dê um exemplo de localidade temporal e outro de espacial.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

**Temporal:** somar `s += v[i]` num laço reusa a variável `s` a cada iteração.
**Espacial:** percorrer `v[0], v[1], v[2]...` acessa endereços vizinhos, que chegam juntos no mesmo bloco de cache.

</details>

**3.** O que são hit e miss? Por que o hit é mais rápido?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

**Hit:** o dado já está na cache, e a leitura ocorre em poucos ciclos. **Miss:** o dado não está; é preciso buscar o bloco no nível inferior (mais lento) e copiá-lo. O hit evita esse acesso longo.

</details>

**4.** Por que stride-1 tem melhor localidade que stride-N?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque stride-1 usa cada byte do bloco trazido para a cache antes de descartá-lo. Com stride-N, cada acesso cai num bloco diferente; o bloco anterior é descartado quase sem uso, gerando misses repetidos.

</details>

**5.** Por que `soma_linhas` pode ser muito mais rápida que `soma_colunas`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque C armazena matrizes em ordem de linhas. `soma_linhas` percorre a memória sequencialmente (stride-1); `soma_colunas` salta `N` elementos a cada acesso, trocando de bloco a cada iteração. O resultado é o mesmo; a diferença está nos hits de cache.

</details>

**6.** Cite os níveis típicos de cache e diga qual é o mais rápido e o mais lento.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Registradores, L1, L2, L3, DRAM e disco. O mais rápido é o registrador (acesso praticamente imediato); o mais lento é o disco (milhões de ciclos).

</details>

**7.** O que é uma página e o que acontece num page fault?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Página é um bloco do espaço de endereços virtual (tipicamente 4 KB). Um **page fault** ocorre quando a página acessada não está na DRAM: o SO a busca no disco, atualiza a tabela de páginas e retoma a instrução.

</details>

**8.** Quais são os três papéis da memória virtual?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

**Cache** de páginas do disco, **gerência** de um espaço de endereços privado por processo e **proteção** contra acessos indevidos entre processos (e ao kernel).

</details>

**9.** Como a memória virtual ajuda na proteção?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Toda acesso passa pela tradução de endereço, que verifica permissões. O SO pode marcar páginas como somente leitura ou invisíveis para um processo, impedindo que ele leia/escreva a memória de outro ou do kernel.

</details>

**10.** Relacione processo, memória virtual e arquivo com o que cada um esconde.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

**Processo:** esconde o compartilhamento da CPU e dá a ilusão de execução exclusiva.
**Memória virtual:** esconde a fragmentação e o tamanho real da memória física.
**Arquivo:** esconde as particularidades de cada dispositivo, unificando a E/S como sequência de bytes.

</details>
