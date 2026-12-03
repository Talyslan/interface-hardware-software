# Unidade 9 — Fazer o programa voar (com método)

!!! abstract "Em 30 segundos"
    Otimização começa com **medição**, não com palpite. O compilador ajuda, mas tem limites; o programador remove trabalho repetido, melhora acessos à memória e explora o paralelismo do processador.

## O que o compilador já faz

| Nível | Efeito |
|---|---|
| `-O0` | sem otimização (padrão) |
| `-O1` | básicas |
| `-O2` | padrão da indústria |
| `-O3` | mais agressivo; pode aumentar o código |

Só ligar `-O2` costuma dobrar a velocidade sem esforço. Mas o compilador só faz transformações **seguras** — e é aí que ele trava.

```c
void f(long *xp, long *yp) { *xp += *yp; *xp += *yp; }
void g(long *xp, long *yp) { *xp += 2 * *yp; }
```

Se `xp == yp`, `f` quadruplica e `g` triplica. Como o compilador não sabe se os ponteiros se sobrepõem (*aliasing*), não pode trocar uma pela outra. Cabe a você escrever código otimizável.

## Meça, depois mexa

Um **profiler** mostra onde o tempo realmente vai — e quase nunca é onde você imagina. Pela Lei de Amdahl, acelerar uma parte pequena rende pouco; concentre-se no **gargalo**. Para laços, o CSAPP usa **CPE** (ciclos por elemento).

## Code motion: tire o cálculo do laço

```c
// O(n²): strlen percorre a string a cada iteração
for (int i = 0; i < strlen(s); i++) ...

// O(n): calcula uma vez
int len = strlen(s);
for (int i = 0; i < len; i++) ...
```

Numa string de ~1 milhão de caracteres, a diferença passa de minutos para milissegundos. O compilador muitas vezes não pode fazer isso sozinho porque não sabe se `strlen` tem efeitos colaterais.

## Acumulador local

```c
// dois acessos à memória por iteração
for (...) *dest = *dest + data[i];

// acumula em registrador e escreve uma vez
int acc = 0;
for (...) acc += data[i];
*dest = acc;
```

Ganho típico de 2× a 5×.

## Explorando o paralelismo

Processadores modernos executam várias instruções ao mesmo tempo (**ILP**).

- **Loop unrolling:** processar mais de um elemento por iteração reduz o custo do controle.
- **Múltiplos acumuladores:** quebram a cadeia de dependências e permitem calcular somas independentes em paralelo.

```c
int a0 = 0, a1 = 0;
for (int i = 0; i < n; i += 2) {
    a0 += v[i];
    a1 += v[i+1];
}
int total = a0 + a1;
```

Dois acumuladores costumam dar perto de 2×; quatro rendem menos que 4× porque o hardware tem limites e a combinação final custa.

## Localidade é otimização

Percorrer matrizes por linhas (stride-1) em vez de colunas pode acelerar várias vezes sem mudar o algoritmo. Desempenho é, em boa parte, usar bem registradores, caches e o pipeline.

## O que mais cai em prova

- O que `-O` faz e por que `-O2` é comum.
- Aliasing impedindo otimizações.
- Identificar O(n²) por cálculo invariante no laço.
- Code motion e acumulador local.
- Relação entre ILP, unrolling e múltiplos acumuladores.

## Exercícios

**1.** Qual a diferença entre `-O0` e `-O2`? Por que usar otimização?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

`-O0` traduz sem otimizar; `-O2` aplica transformações seguras que reduzem instruções, melhoram laços e uso de registradores. Usar `-O2` costuma dobrar o desempenho sem alterar o código-fonte (mas pode dificultar depuração).

</details>

**2.** O que é *memory aliasing* e por que ele bloqueia otimizações?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

É quando dois ponteiros podem apontar para o mesmo endereço. O compilador não pode assumir independência entre eles; se `xp` e `yp` se sobrepõem, `*xp += *yp` duas vezes não equivale a `*xp += 2 * *yp`. Na dúvida, ele mantém a versão mais lenta e segura.

</details>

**3.** Por que `lower1` (com `strlen` no laço) é O(n²) e como `lower2` vira O(n)?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

`strlen` percorre a string inteira, e `lower1` a chama a cada iteração: \(n\) iterações × \(n\) caracteres = O(n²). `lower2` calcula o comprimento uma vez, antes do laço, e usa o valor guardado: O(n).

</details>

**4.** O que é code motion? Dê um exemplo próprio.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

É mover para fora do laço um cálculo cujo resultado não muda entre iterações. Exemplo: calcular `altura * altura` uma vez e usar a variável dentro do laço, em vez de recalcular a cada aluno.

</details>

**5.** Por que acumular em variável local é mais rápido que através de ponteiro?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque a variável local fica num registrador: não há leitura nem escrita na memória a cada iteração. Com ponteiro, o compilador precisa recarregar e armazenar `*dest` toda vez (ainda mais por causa do possível aliasing).

</details>

**6.** Por que medir antes de otimizar? Relacione com Amdahl.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque otimizar a parte errada consome tempo sem ganho. Amdahl mostra que o ganho total é limitado pela fração acelerada: se o gargalo é 10% do tempo, mesmo torná-lo infinitamente rápido dá no máximo ~1,1×.

</details>

**7.** O que é loop unrolling e o que ele reduz?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

É processar vários elementos por iteração. Reduz o número de testes e incrementos do laço e cria mais instruções independentes para o processador escalonar, melhorando o ILP. Em troca, aumenta o tamanho do código.

</details>

**8.** Como dois acumuladores aceleram uma soma?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

A soma simples forma uma cadeia: cada resultado depende do anterior. Com dois acumuladores independentes, existem duas cadeias que o processador executa em paralelo, reduzindo o tempo total (até perto de 2×), limitado pelo hardware e pela soma final.

</details>

**9.** Como a localidade se relaciona com otimização?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Acessar a memória em ordem (stride-1) aproveita os blocos trazidos para a cache e reduz misses. Trocar a ordem dos laços de uma matriz pode acelerar o programa várias vezes sem mudar o algoritmo.

</details>

**10.** Quando otimizar pode prejudicar o código?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Quando sacrifica legibilidade, aumenta a complexidade ou introduz bugs sutis (aliasing, ordem de operações em ponto flutuante) sem ganho relevante. Otimize apenas o gargalo medido, documente o porquê e mantenha testes que garantam o comportamento.

</details>
