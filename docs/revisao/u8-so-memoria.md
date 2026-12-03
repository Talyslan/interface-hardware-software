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

## O que as questões cobram

- **Q1–Q3:** justificar a hierarquia, dar exemplos de localidade e definir hit/miss.
- **Q4–Q5:** explicar stride-1 × stride-N e por que a ordem dos laços muda o tempo.
- **Q6:** ordenar os níveis de cache por velocidade.
- **Q7:** página e page fault.
- **Q8–Q9:** os três papéis da memória virtual e como ela protege processos.
- **Q10:** relacionar processo, memória virtual e arquivo.

## Perguntas-relâmpago
1. Localidade temporal × espacial? 2. Hit × miss? 3. Por que por linhas é mais rápido? 4. Três papéis da memória virtual? 5. O que é page fault?
