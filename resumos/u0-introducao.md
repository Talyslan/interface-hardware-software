# Unidade 0 — Introdução, abstração e ferramentas (revisão)

## Explicando sem pressa

Programar em C é escrever instruções para uma máquina que **não entende C**. Entre o seu arquivo `.c` e o processador existe uma cadeia de traduções. Cada etapa faz uma transformação específica e entrega um arquivo diferente para a próxima. Entender essa cadeia evita tratar o compilador como mágica.

A ideia que amarra o curso inteiro é simples: **bits sozinhos não significam nada**. O mesmo byte pode ser o número 65, a letra `'A'` ou parte de uma instrução. Quem decide é o contexto — em C, o **tipo**. Por isso dizemos que informação é bits **mais** contexto.

Outra ideia central é a **abstração**: cada camada esconde os detalhes da camada de baixo. Você usa `printf` sem saber como a biblioteca fala com o sistema operacional, que por sua vez esconde o disco e a tela. O curso desce essas camadas para mostrar o que existe embaixo.

## Conceitos essenciais

**As quatro fases da tradução.** O comando `gcc` orquestra tudo:

1. **Pré-processamento** (`cpp`): resolve linhas que começam com `#`. O `#include` cola o conteúdo do cabeçalho; o `#define` substitui texto. O resultado ainda é C (`ola.i`).
2. **Compilação** (`cc1`): traduz C para **assembly**, uma representação legível das instruções (`ola.s`).
3. **Montagem** (`as`): converte o assembly em instruções binárias, gerando um objeto realocável (`ola.o`). "Realocável" porque ainda há endereços e símbolos pendentes.
4. **Ligação** (`ld`): junta o seu objeto às bibliotecas (como a que contém `printf`) e resolve os símbolos, produzindo o executável.

Depois disso entra o **carregador** do sistema operacional: ele copia o executável para a memória e começa a execução.

**Compilar, interpretar ou os dois.** Linguagens compiladas (C) traduzem o programa inteiro antes de rodar — execução rápida, erro pego cedo. Linguagens interpretadas executam o fonte sentença por sentença — flexíveis, porém lentas. Sistemas híbridos (Java, Python) compilam para um **bytecode** e o executam numa máquina virtual; o **JIT** compila em tempo de execução os trechos mais usados.

**O ciclo da CPU.** O processador repete: busca a instrução apontada pelo **PC**, decodifica, executa e atualiza o PC. As operações básicas são carregar, armazenar, operar e saltar. O conjunto de instruções que ele entende é a **ISA**.

**Von Neumann.** Memória única para dados e instruções, ligada a uma CPU que as busca. Isso explica por que linguagens imperativas são naturais: variáveis imitam posições de memória, atribuições movem dados e laços aproveitam instruções vizinhas. A ligação CPU–memória é o **gargalo**.

**Hierarquia e caches.** Memória rápida é pequena e cara; memória grande é lenta. A solução é empilhar níveis, cada um servindo de cache para o de baixo. Isso funciona porque programas têm **localidade**: reusam dados recentes (temporal) e acessam vizinhos (espacial).

**O sistema operacional.** Ele oferece três ilusões: **processo** (programa com CPU e memória "só para si"), **memória virtual** (espaço de endereços privado) e **arquivo** (todo dispositivo como sequência de bytes).

**Paradigmas e critérios.** Linguagens se agrupam em imperativas, orientadas a objetos, funcionais e lógicas. Sebesta avalia legibilidade, facilidade de escrita, confiabilidade e custo — critérios que frequentemente conflitam.

## Erros comuns

- Dizer que o pré-processador "compila" ou "entende C". Ele só manipula texto.
- Confundir o arquivo `.o` com o executável: ainda faltam símbolos e bibliotecas.
- Achar que interpretação pura gera código de máquina. Ela não gera.
- Achar que cache "deixa a memória maior". Ela guarda cópias para evitar acessos lentos.
- Usar a Lei de Amdahl esquecendo que só a fração acelerada melhora.

## O que as questões cobram

1. **Quais são as fases e os produtos?** `cpp` gera `.i`; `cc1`, `.s`; `as`, `.o`; `ld`, o executável.
2. **O que é "bits + contexto"?** O mesmo padrão de bits muda de sentido conforme o tipo: `0x41` é 65 ou `'A'`.
3. **O que o PC faz e como um `Jump` o altera?** O PC guarda o endereço da próxima instrução; o salto sobrescreve esse valor com o destino.
4. **Por que existe hierarquia?** Porque não há memória rápida, grande e barata ao mesmo tempo; a localidade compensa os níveis lentos.
5. **Quais abstrações o SO oferece?** Processo, memória virtual e arquivo; cada uma esconde multiplexação, memória física e dispositivos.
6. **Como achar a chamada de `printf` no assembly?** Compile com `gcc -S` e procure `call printf@PLT` ou `call puts@PLT`.
7. **Como comparar os métodos de execução?** Compilado = rápido e específico; interpretado = flexível e lento; híbrido = bytecode + VM/JIT.
8. **Por que von Neumann combina com imperativo?** Porque o estilo espelha o hardware: variáveis, atribuição e repetição.
9. **Quais são os critérios de avaliação?** Legibilidade, escrita, confiabilidade e custo; exemplo de conflito é checar limites de vetor.
10. **Como aplicar Amdahl?** Se metade do tempo fica 4× mais rápida, o ganho é \(1/(0{,}5+0{,}125)=1{,}6\times\).

## Perguntas-relâmpago

1. **O pré-processador entende C?**
   Não. Ele apenas trata diretivas e substitui texto antes da compilação.

2. **Qual a vantagem do assembly?**
   É legível para humanos e serve como saída comum de compiladores de linguagens diferentes.

3. **O que é a ISA?**
   O contrato que define quais instruções existem e qual é o efeito delas no estado da máquina.

4. **Por que caches funcionam?**
   Porque programas têm localidade: reusam os mesmos dados e acessam endereços próximos.

5. **Programa e processo são a mesma coisa?**
   Não. Programa é o arquivo; processo é o programa em execução, com memória e estado próprios.
