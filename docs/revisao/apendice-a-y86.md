# Apêndice A — Arquitetura de processador (Y86-64) (revisão)

## Ideia central
Abrir a "caixa-preta": como o hardware **implementa** uma ISA. A **Y86-64** é uma versão didática e simplificada do x86-64 (CSAPP cap. 4): menos tipos, instruções e modos de endereçamento — só palavras de 8 bytes.

## ISA × microarquitetura
- **ISA**: o que o programador vê (instruções, registradores, efeitos).
- **Microarquitetura**: como isso é construído em hardware (datapath, controle).

Definir uma ISA = estado + conjunto de instruções/codificação + convenções + exceções.

## Estado visível ao programador
| Componente | O que é |
|---|---|
| 15 registradores | `%rax`…`%r14`, 64 bits; `%rsp` é o ponteiro de pilha |
| Códigos de condição | `ZF`, `SF`, `OF` |
| PC | endereço da instrução atual |
| Memória | vetor de bytes (código + dados) |
| Stat | normal ou exceção |

## Instruções
`halt`, `nop`, `rrmovq`, `irmovq`, `rmmovq`, `mrmovq`, `OPq` (`addq`, `subq`, `andq`, `xorq`), `jXX`, `cmovXX`, `call`/`ret`, `pushq`/`popq`.

O `movq` do x86-64 foi dividido em quatro (`irmovq`, `rrmovq`, `mrmovq`, `rmmovq`) para tornar explícita a origem (imediato/registrador/memória) e o destino — simplifica o hardware.

## Seis etapas de execução
1. **Busca** (*fetch*): lê bytes no PC; calcula `valP`.
2. **Decodificação**: lê operandos (`valA`, `valB`).
3. **Execução**: ALU calcula `valE`; ajusta flags.
4. **Memória**: lê/escreve (`valM`).
5. **Escrita** (*write back*): grava registradores.
6. **Atualização do PC**.

Traço de `subq %rdx, %rbx` com `%rdx=9`, `%rbx=21`: busca `0x61 0x23` em `0x014` (`valP=0x016`); `valE=12`; `%rbx=12`; `PC=0x016`.

## SEQ
Implementação **sequencial**: uma instrução inteira por ciclo de clock. Correta, mas o relógio precisa ser lento o bastante para a pior etapa → desperdício de hardware.

## Pipelining
Linha de montagem: estágios independentes, várias instruções em andamento ao mesmo tempo, uma entra por ciclo.
- **Não** reduz a latência de uma instrução.
- Aumenta a **vazão** (instruções concluídas por segundo) — até ~5× com 5 estágios em regime.

**Riscos (hazards)**: dependência entre instruções no pipeline ou desvio que muda o fluxo. Soluções: *forwarding*, bolhas, previsão de desvio.

## Pegadinhas de prova
- Pipeline aumenta vazão, não velocidade individual.
- SEQ não é "errada"; é correta, porém ineficiente.
- `%rsp` é usado por `pushq`/`popq`, `call`/`ret`.
- Flags são ajustadas por operações aritméticas e por `cmp`, não por `mov`.

## O que as questões cobram

- **Q1:** listar os cinco componentes do estado visível.
- **Q2:** por que `movq` foi dividido em quatro instruções.
- **Q3–Q4:** as seis etapas e um traço de execução (`addq`).
- **Q5–Q6:** ISA × microarquitetura e o desperdício do SEQ.
- **Q7–Q8:** pipelining (vazão) e hazards.
- **Q9:** instruções que usam `%rsp`.
- **Q10:** vantagem de uma ISA didática.

## Perguntas-relâmpago
1. ISA × microarquitetura? 2. Cinco componentes do estado? 3. Seis etapas? 4. Por que SEQ desperdiça? 5. O que é hazard?
