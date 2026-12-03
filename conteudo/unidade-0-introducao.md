# Unidade 0 — Do texto ao processo

!!! abstract "Em 30 segundos"
    Um arquivo `.c` não é executado: ele é **traduzido** em etapas, **ligado** a bibliotecas, **carregado** na memória e só então executado pela CPU. Cada camada esconde a de baixo — e é isso que chamamos de abstração.

## A linha de produção de um executável

Quando você digita `gcc -o ola ola.c`, quatro ferramentas trabalham em sequência:

| Etapa | Ferramenta | O que acontece | Resultado |
|---|---|---|---|
| Pré-processamento | `cpp` | resolve `#include`, `#define` e comentários | `ola.i` (ainda C) |
| Compilação | `cc1` | traduz C para assembly | `ola.s` (texto) |
| Montagem | `as` | converte assembly em instruções binárias | `ola.o` (objeto) |
| Ligação | `ld` | junta objetos e bibliotecas, resolve símbolos | `ola` (executável) |

O assembly é a **linguagem franca** entre compiladores: linguagens diferentes chegam ao mesmo tipo de saída. Já o `.o` é binário e contém referências pendentes (por exemplo, para `printf`), que o ligador resolve.

Cada etapa pode ser vista isoladamente:

```bash
gcc -E ola.c -o ola.i   # só pré-processa
gcc -S ola.c            # gera ola.s
gcc -c ola.c            # gera ola.o
gcc -o ola ola.c        # tudo de uma vez
```

Falta ainda o **carregador** (*loader*): ao rodar `./ola`, o sistema operacional copia o executável para a memória, monta o espaço de endereços e entrega o controle ao processo.

## Bits só viram informação com contexto

Um byte isolado é só um número entre 0 e 255. O que ele *significa* depende da interpretação:

- `0x41` pode ser o inteiro **65**, o caractere **'A'** ou parte de uma instrução.
- Quatro bytes podem ser um `int`, um `float`, um endereço ou código de máquina.

Daí a ideia que atravessa o curso: **informação = bits + contexto**. Em C, o **tipo** é o contrato que diz como ler e operar esses bits. Arquivos só de texto usam a tabela ASCII; todo o resto é binário.

!!! warning "Por que isso importa"
    Ler os mesmos bytes com o tipo errado não gera erro de compilação — gera resultado sem sentido. Grande parte dos bugs difíceis nasce exatamente aí.

## Compilar, interpretar ou os dois

Há três formas de executar uma linguagem:

- **Compilação** (C, C++, Ada): o programa inteiro vira código de máquina antes de rodar. Execução rápida; erros aparecem cedo.
- **Interpretação pura** (scripts): um interpretador lê e executa o fonte sentença por sentença. Depuração fácil, execução lenta (10–100×).
- **Híbridos** (Java, Python, .NET): compilam para um **bytecode**, executado por uma máquina virtual. O **JIT** vai além: compila em tempo de execução os trechos mais usados.

O `cpp`, visto acima, não “entende” C: ele apenas manipula texto antes da compilação.

## O relógio da CPU

Depois de carregado, o programa é uma sequência de instruções na memória. A CPU repete, sem parar:

1. **buscar** a instrução apontada pelo **PC** (contador de programa);
2. **decodificar** o que ela manda fazer;
3. **executar** a operação;
4. **atualizar** o PC para a próxima instrução.

As operações básicas são poucas: `Load` (memória → registrador), `Store` (registrador → memória), `Operate` (ALU) e `Jump` (muda o PC). O conjunto aceito pela CPU é a **ISA**.

Esse desenho — uma memória única com dados e instruções, ligada a uma CPU que as busca — é a **arquitetura de von Neumann**. Ela explica por que as linguagens imperativas dominam: variáveis imitam células de memória, atribuição move dados e laços funcionam bem porque instruções vizinhas ficam próximas. O limite de velocidade dessa ligação é o **gargalo de von Neumann**.

## Por que existem caches

Memória rápida é pequena e cara; memória grande é lenta. A solução é uma **hierarquia** em que cada nível funciona como cache do nível seguinte:

```
registradores → L1 → L2 → L3 → DRAM → SSD/disco → rede
```

Isso só compensa porque programas têm **localidade**: tendem a reusar os mesmos dados (localidade **temporal**) e a acessar endereços vizinhos (localidade **espacial**). Guardar o que acabou de ser usado, e o bloco ao redor, acerta a maioria dos acessos.

## O SO entra em cena

Nem o shell nem o seu programa falam com o hardware diretamente. O **sistema operacional** intermedeia e oferece três abstrações:

| Abstração | Ilusão que cria |
|---|---|
| **Processo** | “o computador é só seu”: CPU, memória e dispositivos dedicados |
| **Memória virtual** | espaço de endereços próprio, contínuo e privado |
| **Arquivo** | todo dispositivo de E/S é uma sequência de bytes |

## Linguagens: estilos e critérios

Linguagens costumam ser agrupadas por **paradigma**: imperativo (C, Pascal), orientado a objetos (Java, C++), funcional (Lisp, Haskell) e lógico (Prolog). Uma mesma linguagem pode misturar estilos — e o método de implementação (compilação/interpretação) é independente do paradigma.

Para avaliar uma linguagem, Sebesta propõe quatro critérios: **legibilidade**, **facilidade de escrita**, **confiabilidade** e **custo**. Eles conflitam: Java verifica índices de vetor (mais confiável, mais lento); C não verifica (mais rápido, menos seguro).

Quando o assunto é desempenho, vale a **Lei de Amdahl**: acelerar uma fração \(\alpha\) do tempo por um fator \(k\) dá

\[ S = \frac{1}{(1-\alpha) + \alpha/k} \]

Ou seja: melhorar uma parte pequena quase não muda o total.

## O que mais cai em prova

- A ordem das fases e o **produto** de cada uma.
- A diferença entre compilação, interpretação pura e híbrido/JIT.
- O que o PC guarda e como um `Jump` o altera.
- As três abstrações do SO e o conceito de localidade.
- Amdahl: identificar \(\alpha\) e \(k\) antes de calcular.

## Exercícios

**1.** Descreva as quatro fases da tradução de um arquivo C, indicando ferramenta, entrada e saída.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

**Pré-processamento (`cpp`):** expande diretivas `#` e inclui cabeçalhos; `ola.c` → `ola.i`.
**Compilação (`cc1`):** traduz C para assembly; `ola.i` → `ola.s`.
**Montagem (`as`):** converte assembly em código de máquina; `ola.s` → `ola.o`.
**Ligação (`ld`):** combina objetos e bibliotecas, resolve símbolos; `ola.o` (+ `printf.o`) → `ola`.

Depois, o **carregador** do SO leva o executável para a memória e inicia o processo.

</details>

**2.** Explique “informação = bits + contexto” com um exemplo que não esteja no texto.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Os quatro bytes `00 00 80 3F` podem ser lidos como o `float` **1.0** — ou como o inteiro **1.065.353.216**, dependendo do tipo usado. Nenhum bit mudou; só a interpretação. É por isso que o tipo, em C, faz parte do significado do dado.

</details>

**3.** Qual é o papel do PC? O que acontece com ele depois de uma instrução `Jump`?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

O PC (contador de programa) guarda o **endereço da próxima instrução**. Normalmente ele avança para a instrução seguinte; num `Jump`, ele é **sobrescrito pelo endereço de destino**, e a execução continua lá — não na linha seguinte.

</details>

**4.** Por que a memória é organizada em hierarquia? Defina localidade temporal e espacial.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque não existe memória simultaneamente rápida, grande e barata. A hierarquia usa níveis pequenos e rápidos como cache dos grandes e lentos.

**Temporal:** um dado usado agora tende a ser usado de novo em breve (ex.: a variável acumuladora de um laço).
**Espacial:** acessar um endereço torna provável acessar os vizinhos (ex.: percorrer um vetor em ordem).

</details>

**5.** Cite as três abstrações fundamentais do SO e o que cada uma esconde.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

**Processo:** esconde a multiplexação da CPU e dá a ilusão de execução exclusiva.
**Memória virtual:** esconde a memória física e dá a cada processo um espaço de endereços próprio.
**Arquivo:** esconde as diferenças entre dispositivos de E/S, tratando todos como sequência de bytes.

</details>

**6.** Rode `gcc -S ola.c` e identifique a chamada responsável por imprimir a mensagem.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

No assembly, procure uma instrução `call` perto do fim da `main`. Dependendo do compilador e do nível de otimização, aparece `call printf@PLT` ou `call puts@PLT` — o GCC pode trocar `printf` de string constante por `puts`. Ambas são a chamada de biblioteca que escreve na tela.

</details>

**7.** Compare compilação, interpretação pura e sistemas híbridos, com um exemplo de cada.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

**Compilação (C):** tradução total para máquina antes da execução; rápido, mas exige compilar e o binário é específico da plataforma.
**Interpretação pura (shell/JS clássico):** o interpretador executa o fonte diretamente; flexível, porém lento.
**Híbrido (Java, Python):** gera bytecode para uma máquina virtual; mais rápido que interpretação pura, mais portátil que binário nativo. Com JIT, trechos quentes viram código de máquina.

</details>

**8.** O que é a arquitetura de von Neumann e por que ela combina com linguagens imperativas?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

É o modelo com **memória única** para dados e instruções, ligada a uma CPU que busca e executa. Variáveis correspondem a posições de memória, atribuições movem dados e a repetição é eficiente porque o fluxo segue instruções contíguas. Por isso o estilo imperativo “encaixa” naturalmente no hardware.

</details>

**9.** Liste os quatro critérios de Sebesta e dê um exemplo de conflito entre dois.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

**Legibilidade, facilidade de escrita, confiabilidade e custo.**

Exemplo: verificação de limites de vetor. Java checa todo acesso (ganha em **confiabilidade**), mas paga tempo de execução (perde em **custo**). C não checa: ganha velocidade e perde segurança.

</details>

**10.** Uma parte do programa consome 50% do tempo. Se ela for 4× mais rápida, qual é o ganho total?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Com \(\alpha = 0{,}5\) e \(k = 4\):

\[ S = \frac{1}{(1-0{,}5) + 0{,}5/4} = \frac{1}{0{,}5 + 0{,}125} = 1{,}6 \]

O programa inteiro fica **1,6× mais rápido** — mesmo acelerando 4× metade dele. O resto do tempo não mudou.

</details>
