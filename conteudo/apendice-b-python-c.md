# Apêndice B — De Python para C sem traumas

!!! abstract "Em 30 segundos"
    Python e C resolvem problemas diferentes: um prioriza velocidade de escrita; o outro, controle sobre a máquina. Entender as diferenças evita a maioria dos tropeços de quem vem do Python.

## Execução: bytecode × código de máquina

- **Python** compila para **bytecode** e interpreta numa máquina virtual. Roda direto, mas cada operação custa mais.
- **C** é compilado para código de máquina nativo. Exige compilar e gera binário por plataforma, em troca de velocidade.

Em C, erros de tipo aparecem na compilação; em Python, só quando a linha executa.

## Dois eixos de tipagem

| Eixo | Python | C |
|---|---|---|
| Quando o tipo é definido | dinâmica | estática |
| Rigidez nas misturas | forte | fraca |

- **Dinâmica × estática:** em Python o tipo pertence ao valor; em C, à variável, e não muda.
- **Forte × fraca:** Python recusa `"5" + 3`; C converte muita coisa sozinho (`'A' + 1` vira 66).

## Inteiros e divisão

Python tem inteiros ilimitados; C tem tamanho fixo e **estoura**:

```c
int x = 2000000000;
printf("%d\n", x + x);   // -294967296
```

E a divisão engana:

| Expressão | Python | C |
|---|---|---|
| `7 / 2` | 3.5 | 3 |
| `7 // 2` | 3 | 3 |
| `7 / 2.0` | 3.5 | 3.5 |

Média de inteiros em C precisa de `/ 3.0` ou de um cast.

## Sintaxe e E/S

```c
int maior(int a, int b) {
    if (a > b) return a;
    else       return b;
}
```

C declara tipos, usa chaves e `;`; a indentação é só estilo. A saída usa especificadores (`%d`, `%s`, `%f`) e o `scanf` exige `&`:

```c
int idade;
scanf("%d", &idade);
```

## Laços e coleções

O `for` de C é explícito: início, condição e passo. Não existe `for item in lista`.

A maior diferença prática está nas coleções:

- **Lista Python:** cresce, mistura tipos, conhece o tamanho, levanta `IndexError`.
- **Array C:** tamanho fixo, tipo único, sem verificação; crescer exige `malloc`/`realloc` e cópia.

## Memória

Python tem coletor de lixo; C exige disciplina:

```c
int *v = malloc(1000 * sizeof(int));
/* usa */
free(v);
```

Esquecer o `free` gera vazamento; usar depois dele gera comportamento indefinido.

## Quadro-resumo

| Dimensão | Python | C |
|---|---|---|
| Execução | bytecode + VM | máquina nativa |
| Velocidade | mais lenta | muito mais rápida |
| Tipagem | dinâmica e forte | estática e fraca |
| Inteiros | ilimitados | fixos |
| Blocos | indentação | `{ }` + `;` |
| Coleção | `list` | array |
| Memória | automática | manual |
| Ponteiros | escondidos | explícitos |

## O que mais cai em prova

- Dinâmica × estática e forte × fraca (eixos diferentes).
- Divisão inteira e overflow.
- Declaração de tipos e blocos.
- Lista × array e o perigo de índice inválido.
- Quem gerencia a memória em cada linguagem.

## Exercícios

**1.** O que significa dizer que Python é uma linguagem híbrida?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Que ela compila o fonte para **bytecode**, que é então interpretado por uma máquina virtual (a PVM). Não gera código de máquina nativo diretamente, mas também não interpreta o texto-fonte linha a linha.

</details>

**2.** Explique a diferença entre tipagem dinâmica e estática.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Na **dinâmica**, o tipo está ligado ao valor em tempo de execução; um mesmo nome pode apontar para tipos diferentes. Na **estática**, cada variável tem tipo fixo, verificado na compilação — como em C.

</details>

**3.** Explique tipagem forte e fraca.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Forte: a linguagem recusa operações entre tipos incompatíveis sem conversão explícita (Python recusa `"5" + 3`). Fraca: converte implicitamente com facilidade (C soma `'A' + 1` e obtém 66).

</details>

**4.** Por que `7 / 2` dá resultados diferentes nas duas linguagens?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Em Python 3, `/` sempre produz `float` (3.5). Em C, a divisão entre dois inteiros é inteira e trunca (3). Para obter 3.5 em C, use `7 / 2.0` ou um cast.

</details>

**5.** Por que `2000000000 + 2000000000` estoura em C e não em Python?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

O `int` de C tem 32 bits; a soma ultrapassa \(2^{31}-1\) e dá a volta, virando um valor negativo. Python usa inteiros de precisão arbitrária, que crescem conforme necessário.

</details>

**6.** Leia nome e idade nas duas linguagens.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Python:
```python
nome = input("Nome: ")
idade = int(input("Idade: "))
```

C:
```c
char nome[50];
int idade;
scanf("%49s", nome);
scanf("%d", &idade);
```

Em C, `%49s` limita a leitura para não estourar o buffer.

</details>

**7.** Como crescer uma coleção em cada linguagem?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Em Python, `lista.append(x)` cresce automaticamente. Em C, o array tem tamanho fixo; para crescer é preciso alocar um bloco maior (`malloc`/`realloc`), copiar os elementos e liberar o antigo (`free`).

</details>

**8.** O que acontece em C ao acessar `v[10]` num vetor de tamanho 10? E em Python?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Em Python, é levantado `IndexError`. Em C, é comportamento indefinido: pode ler lixo, corromper outra variável ou quebrar o programa — sem aviso.

</details>

**9.** Quem libera a memória em cada linguagem?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Python: o **coletor de lixo**, automaticamente. C: o **programador**, chamando `free` para cada `malloc`. Esquecer gera vazamento; liberar duas vezes ou usar depois do `free` gera erro.

</details>

**10.** Para cada cenário, qual linguagem tende a ser melhor escolha: (a) protótipo rápido de um script; (b) driver de dispositivo; (c) análise exploratória de dados?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

(a) **Python**, pela velocidade de escrita. (b) **C**, pelo controle de memória e acesso direto ao hardware. (c) **Python**, pelo ecossistema de bibliotecas e iteração rápida. O critério é o trade-off entre produtividade e controle.

</details>
