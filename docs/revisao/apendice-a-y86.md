# Apêndice A — Arquitetura de processador (Y86-64) (revisão)

## Explicando sem pressa

Até agora tratamos a CPU como uma caixa que "executa instruções". Este apêndice abre a caixa: mostra o que ela precisa guardar entre uma instrução e outra, como decodifica comandos e como organiza o trabalho em etapas.

A **ISA** é o contrato: quais instruções existem e o que elas fazem. A **microarquitetura** é a implementação: como o hardware realiza esse contrato. Duas máquinas podem entender a mesma ISA com implementações diferentes.

A Y86-64 é uma versão didática do x86-64. Ela reduz o conjunto de instruções e simplifica a codificação para que o foco fique nos conceitos: estado, etapas e pipeline.

## Conceitos essenciais

**Estado visível.** Quinze registradores de 64 bits (incluindo `%rsp`), as flags `ZF`, `SF` e `OF`, o PC, a memória e o status (`Stat`), que indica execução normal ou exceção.

**Instruções.** Movimentação (`irmovq`, `rrmovq`, `mrmovq`, `rmmovq`), operações (`addq`, `subq`, `andq`, `xorq`), saltos (`jXX`), movimentação condicional (`cmovXX`), chamada e retorno (`call`, `ret`), pilha (`pushq`, `popq`) e controle (`halt`, `nop`).

**Seis etapas.** Busca (lê a instrução e calcula o próximo PC), decodificação (lê os registradores), execução (a ALU calcula e ajusta flags), memória (leitura ou escrita), escrita (grava registradores) e atualização do PC.

**SEQ.** A implementação sequencial executa todas as etapas em um único ciclo. É correta, mas o relógio precisa ser lento o suficiente para a etapa mais demorada; o resto do hardware fica ocioso.

**Pipelining.** Em vez de esperar uma instrução terminar, o hardware mantém várias em estágios diferentes, como uma linha de montagem. Isso aumenta a **vazão** (instruções concluídas por ciclo), mas não diminui a latência de uma instrução isolada.

**Hazards.** Dependências entre instruções e desvios podem quebrar o pipeline. As soluções incluem forwarding, bolhas e previsão de desvio.

## Erros comuns

- Dizer que pipeline deixa uma instrução individual mais rápida.
- Confundir ISA com microarquitetura.
- Achar que SEQ é errada; ela é correta, apenas ineficiente.
- Esquecer que `%rsp` é usado implicitamente por `push`, `pop`, `call` e `ret`.
- Achar que flags são atualizadas por qualquer instrução; movimentações normalmente não as alteram.

## O que as questões cobram

1. **Componentes do estado.** Registradores, flags, PC, memória e status.
2. **Por que dividir `movq` em quatro.** Para explicitar origem e destino (imediato, registrador ou memória) e simplificar o hardware.
3. **As seis etapas.** Busca, decodificação, execução, memória, escrita e atualização do PC.
4. **Traço de `addq %rax, %rcx`.** Lê 4 e 10, calcula 14, grava em `%rcx` e avança o PC.
5. **ISA × microarquitetura.** Contrato visível versus implementação em hardware.
6. **Por que SEQ desperdiça.** Só uma etapa trabalha por ciclo.
7. **O que o pipeline melhora.** A vazão, não a latência individual.
8. **O que é hazard.** Dependência que impede a próxima instrução de avançar; resolvida com forwarding ou bolhas.
9. **Instruções que usam `%rsp`.** `pushq`, `popq`, `call` e `ret`.
10. **Por que uma ISA didática.** Remove detalhes acidentais e deixa os conceitos visíveis.

## Perguntas-relâmpago

1. **O que é o PC?**
   O registrador que guarda o endereço da instrução atual/próxima.

2. **Quais flags existem?**
   `ZF` (zero), `SF` (sinal) e `OF` (overflow), além do status de exceção.

3. **O que acontece na etapa de escrita?**
   O resultado é gravado de volta nos registradores.

4. **O que é uma bolha no pipeline?**
   Um ciclo sem instrução útil, inserido para resolver uma dependência.

5. **Pipeline reduz a latência?**
   Não; ele aumenta a vazão sobrepondo instruções.
