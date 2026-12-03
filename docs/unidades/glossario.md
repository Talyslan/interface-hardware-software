# Glossário

Termos usados ao longo do material, em linguagem direta. Cada unidade também tem seu glossário específico.

**Abstração** — esconder detalhes de um nível inferior para permitir raciocinar em um nível mais alto.

**Alinhamento** — exigência de que um dado de \(K\) bytes comece em endereço múltiplo de \(K\).

**Arquivo** — abstração do SO que trata dispositivos de E/S como sequência de bytes.

**Array (vetor)** — bloco contíguo de elementos do mesmo tipo, acessados por índice.

**ASCII** — tabela que associa caracteres a valores inteiros de um byte.

**Assembly** — representação legível das instruções de máquina.

**Buffer overflow** — escrita além dos limites de um array, capaz de corromper a pilha.

**Byte** — grupo de 8 bits; unidade básica de endereçamento.

**Cache** — memória pequena e rápida que guarda cópias de dados prováveis.

**Call / ret** — instruções que empilham o endereço de retorno e o desempilham ao voltar.

**Code motion** — mover um cálculo invariante para fora de um laço.

**Compilador** — traduz código-fonte para código de nível mais baixo.

**Complemento de dois** — codificação padrão de inteiros com sinal; o bit mais significativo pesa negativo.

**CPE** — ciclos por elemento; métrica de desempenho de laços.

**Código de condição (flag)** — bit que registra uma propriedade do último resultado (`ZF`, `SF`, `CF`, `OF`).

**Endianness** — ordem dos bytes de um objeto multibyte na memória.

**Escopo** — região do código onde um nome é visível.

**Estrutura (struct)** — tipo que agrupa campos, possivelmente de tipos diferentes.

**Enum** — tipo cujos valores são constantes nomeadas, representadas por inteiros.

**Heap** — região de memória alocada dinamicamente (`malloc`/`free`).

**Hierarquia de memória** — organização em níveis de velocidade, tamanho e custo.

**Hit / miss** — acerto (dado na cache) / falha (dado ausente).

**ILP** — paralelismo em nível de instrução.

**ISA** — contrato que define instruções e estado visível ao programador.

**Ligador (linker)** — combina objetos e bibliotecas em um executável.

**Localidade** — tendência de reusar dados recentes (temporal) ou vizinhos (espacial).

**Máscara** — padrão de bits usado para selecionar, ligar ou desligar bits.

**Memória virtual** — espaço de endereços privado por processo, traduzido para endereços físicos.

**Montador (assembler)** — traduz assembly em código-objeto.

**Overflow** — resultado que excede a faixa representável e "dá a volta".

**Padding** — bytes de preenchimento inseridos para satisfazer alinhamento.

**Página** — bloco do espaço virtual (tipicamente 4 KB) movido entre disco e DRAM.

**Pilha (stack)** — região LIFO com quadros de função; cresce para endereços menores.

**Ponteiro** — variável que armazena um endereço.

**Processo** — abstração de um programa em execução.

**Quadro de pilha (stack frame)** — dados de uma chamada: argumentos, retorno, registradores salvos e locais.

**Recursão** — função que chama a si mesma, com caso-base e passo recursivo.

**Registrador** — armazenamento interno da CPU, de acesso imediato.

**Stride** — passo entre acessos consecutivos; stride-1 é o mais amigável à cache.

**Tempo de vida** — período em que o objeto existe na memória.

**Tipo** — interpretação aplicada a um padrão de bits.

**Union** — tipo cujos campos compartilham o mesmo espaço de memória.

**Variável** — região de memória nomeada e tipada.

**Vazamento (memory leak)** — bloco do heap inacessível que não foi liberado.

**Von Neumann** — arquitetura com memória única para dados e instruções.
