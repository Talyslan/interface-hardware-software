# Apêndice A — Por dentro do processador (Y86-64)

!!! abstract "Em 30 segundos"
    Até aqui a CPU foi uma caixa-preta. Agora você vê o **estado** que ela mantém, as **instruções** que entende e as **etapas** que executa — e como o pipeline sobrepõe instruções para aumentar a vazão.

## ISA × microarquitetura

- **ISA:** o contrato visível ao programador — instruções, registradores e efeitos.
- **Microarquitetura:** como esse contrato é implementado em hardware.

A **Y86-64** é uma ISA didática derivada do x86-64: menos instruções, menos modos de endereçamento e palavras de 8 bytes. Simples de projetar, suficiente para programas com inteiros.

## O estado visível

| Componente | Papel |
|---|---|
| 15 registradores | `%rax`…`%r14`, 64 bits; `%rsp` é o ponteiro de pilha |
| Flags | `ZF` (zero), `SF` (sinal), `OF` (overflow) |
| PC | endereço da instrução atual |
| Memória | vetor de bytes com código e dados |
| Stat | indica execução normal ou exceção |

## Instruções

`halt`, `nop`, `rrmovq`, `irmovq`, `rmmovq`, `mrmovq`, `OPq` (`addq`, `subq`, `andq`, `xorq`), `jXX`, `cmovXX`, `call`/`ret`, `pushq`/`popq`.

O `movq` do x86-64 aparece dividido em quatro formas: `i` (imediato), `r` (registrador) e `m` (memória) deixam explícito de onde vem e para onde vai o dado — o que simplifica o decodificador.

## As seis etapas de uma instrução

1. **Busca:** lê os bytes no PC e calcula `valP`.
2. **Decodificação:** lê os registradores (`valA`, `valB`).
3. **Execução:** a ALU calcula `valE` e ajusta as flags.
4. **Memória:** lê ou escreve (`valM`).
5. **Escrita:** grava o resultado nos registradores.
6. **Atualização do PC.**

Exemplo, `subq %rdx, %rbx` com 9 e 21: busca em `0x014` (`0x61 0x23`), `valP = 0x016`; executa `21 − 9 = 12`; grava 12 em `%rbx`; PC vira `0x016`.

## SEQ: uma instrução por ciclo

A implementação **sequencial** executa todas as etapas em um único ciclo. É correta, mas o relógio precisa acomodar a etapa mais lenta — enquanto isso, o resto do hardware fica ocioso.

## Pipelining: a linha de montagem

Em vez de esperar uma instrução terminar, divida o trabalho em estágios e mantenha várias instruções em andamento, cada uma em um estágio:

```
sem pipeline:  [I1 6 etapas][I2 6 etapas]...
com pipeline:  [I1 F][I1 D][I1 E]...
                     [I2 F][I2 D]...
```

O pipeline **não** reduz a latência de uma instrução; aumenta a **vazão** (quantas terminam por ciclo). Em regime, com 5 estágios, chega perto de 1 instrução por ciclo.

!!! warning "Riscos (hazards)"
    Dependências entre instruções e desvios podem quebrar o pipeline. As soluções incluem *forwarding*, bolhas e previsão de desvio — o grande desafio do projeto.

## O que mais cai em prova

- ISA × microarquitetura.
- Componentes do estado e o papel de cada flag.
- As seis etapas, na ordem.
- Por que SEQ desperdiça e o que o pipeline melhora.
- O que é um hazard.

## Exercícios

**1.** Cite os cinco componentes do estado visível.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

**Registradores** (15, incluindo `%rsp`), **códigos de condição** (`ZF`, `SF`, `OF`), **PC**, **memória** e **Stat** (status/exceção).

</details>

**2.** Por que a Y86-64 divide `movq` em quatro instruções?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Para tornar explícita a combinação origem/destino: imediato→registrador (`irmovq`), registrador→registrador (`rrmovq`), memória→registrador (`mrmovq`) e registrador→memória (`rmmovq`). Isso simplifica a decodificação e o datapath.

</details>

**3.** Liste as seis etapas e o que cada uma faz.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

**Busca** (lê a instrução e calcula `valP`), **decodificação** (lê operandos), **execução** (ALU calcula `valE` e flags), **memória** (leitura/escrita), **escrita** (grava registradores) e **atualização do PC**.

</details>

**4.** Faça o traço de `addq %rax, %rcx` com `%rax = 4` e `%rcx = 10`.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Busca: instrução de 2 bytes; `valP = PC + 2`.
Decodificação: `valA = 4` (`%rax`), `valB = 10` (`%rcx`).
Execução: `valE = 14`; flags indicam resultado não zero, não negativo, sem overflow (`ZF=0, SF=0, OF=0`).
Memória: nada.
Escrita: `%rcx = 14`.
PC: `valP`.

</details>

**5.** Qual a diferença entre ISA e microarquitetura?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

A ISA é o que o programador vê (instruções, registradores, efeitos). A microarquitetura é como isso é construído: datapath, controle, estágios, pipeline. Duas máquinas podem implementar a mesma ISA com microarquiteturas diferentes.

</details>

**6.** Por que a implementação SEQ desperdiça hardware?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque cada etapa usa uma parte do hardware em um momento diferente; com uma instrução por ciclo, só uma etapa trabalha por vez e o relógio fica limitado pela etapa mais lenta. As demais unidades ficam ociosas.

</details>

**7.** Explique pipelining com a analogia da linha de montagem. O que aumenta?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Como numa fábrica, cada estação faz uma parte e vários produtos ficam em estações diferentes ao mesmo tempo. A **vazão** (instruções concluídas por ciclo) aumenta; a latência de cada instrução continua a mesma.

</details>

**8.** O que é um hazard? Dê um exemplo.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

É uma situação em que a próxima instrução depende de um resultado ainda não produzido. Exemplo: `addq %rax, %rbx` seguido de `rrmovq %rbx, %rcx` — a segunda precisa do novo `%rbx`. Soluções: forwarding, bolhas ou previsão.

</details>

**9.** Que instruções usam `%rsp`? Por quê?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

`pushq`, `popq`, `call` e `ret` (e implicitamente a pilha). `%rsp` guarda o topo da pilha, que cresce para endereços menores; essas instruções ajustam o ponteiro ao empilhar/desempilhar.

</details>

**10.** Por que uma ISA didática como a Y86-64 é útil para aprender?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque elimina detalhes acidentais do x86-64 (codificação complexa, muitos modos) e deixa visíveis os conceitos essenciais: estado, etapas, datapath e pipeline. O que se aprende transfere para ISAs reais.

</details>
