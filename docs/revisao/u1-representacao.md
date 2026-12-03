# Unidade 1 — Representação de dados (revisão)

## Explicando sem pressa

Um byte é só um padrão de oito bits. Para extrair significado dele, escolhemos uma **interpretação**. Nesta unidade estudamos três: inteiro sem sinal, inteiro com sinal (complemento de dois) e ponto flutuante. A escolha muda completamente o valor lido — e é por isso que o tipo, em C, faz parte do dado.

A memória é um vetor de bytes, e cada byte tem um endereço. O tamanho da **palavra** da máquina define o alcance dos endereços: com \(w\) bits, existem \(2^w\) endereços. Em 32 bits, 4 GB; em 64 bits, um espaço enorme.

Hexadecimal é só uma forma compacta de escrever bits: cada dígito vale exatamente quatro bits. Por isso `1010 1111` vira `0xAF` sem cálculo.

## Conceitos essenciais

**Inteiros sem sinal.** Todos os bits contribuem positivamente:

\[
B2U_w(\vec{x}) = \sum_{i=0}^{w-1} x_i\,2^i
\]

O maior valor é \(2^w-1\), e cada valor tem uma única representação.

**Complemento de dois.** Para representar negativos, o bit mais significativo passa a ter peso negativo:

\[
B2T_w(\vec{x}) = -x_{w-1}2^{w-1} + \sum_{i=0}^{w-2} x_i\,2^i
\]

Uma forma intuitiva de entender: é como um relógio. Em 8 bits, depois de 127 vem −128, porque a contagem "dá a volta". A faixa fica de −128 a 127, assimétrica porque o zero ocupa uma das representações positivas. O padrão de todos os bits em 1 vale −1.

**Overflow.** Como o número de bits é finito, o resultado pode não caber. A aritmética é módulo \(2^w\): `unsigned char 255 + 1` vira 0 e `signed char 127 + 1` vira −128.

**Signed × unsigned.** Em C, comparar um valor com sinal e outro sem sinal converte o primeiro para unsigned. Por isso `-1 < 0U` é falso: −1 vira \(2^{32}-1\).

**Operadores bit a bit.** `&` mantém só os bits 1 nos dois operandos; `|` mantém os que são 1 em qualquer um; `^` mantém os diferentes; `~` inverte. Máscaras permitem isolar, ligar, desligar ou inverter bits específicos.

**Lógicos × bit a bit.** `&&` e `||` trabalham com a ideia de verdadeiro/falso, devolvem 0 ou 1 e fazem curto-circuito. `&` e `|` operam bit a bit. Não são intercambiáveis.

**Deslocamentos.** `x << k` multiplica por \(2^k\). `x >> k` divide por \(2^k\); em unsigned entra zero, em signed costuma entrar o bit de sinal (deslocamento aritmético). Cuidado com precedência: `1 << 2 + 3` é `1 << 5`, não `(1 << 2) + 3`.

**Caracteres e endianness.** ASCII associa letras a números (`'A'` = 65). Strings são vetores de `char` terminados em `'\0'`. Em objetos de vários bytes, little endian guarda primeiro o byte menos significativo; big endian, o mais significativo.

**IEEE 754.** Um real é \((-1)^s \times M \times 2^E\). O `float` tem 1 bit de sinal, 8 de expoente e 23 de fração; o `double`, 1, 11 e 52. O expoente usa bias 127 (float) ou 1023 (double), e a mantissa normalizada tem um **1 implícito**. Expoente todo zero trata números muito pequenos; todo um representa infinito ou NaN.

Muitos decimais não têm representação binária exata, então `0.1 + 0.2` não é exatamente `0.3`. Nunca compare floats com `==`.

## Erros comuns

- Achar que o bit de sinal "é só um flag": ele tem peso negativo, não é decorativo.
- Trocar `|` por `||` em máscaras: o resultado deixa de ser bit a bit.
- Achar que `>>` em negativo sempre entra zero; o esperado é deslocamento aritmético.
- Comparar floats com `==` e esperar exatidão.
- Esquecer o bias ao montar o expoente do IEEE 754.

## O que as questões cobram

1. **Converter 45 para binário e hexadecimal.** `101101` e `0x2D`.
2. **Representar −6 em 8 bits.** `11111010`, obtido invertendo `00000110` e somando 1.
3. **Explicar 255 + 1 em `unsigned char`.** A conta é módulo 256; o resultado é 0.
4. **Calcular máscaras.** `0x6A & 0x0F = 0x0A`, `| = 0x6F`, `^ 0xFF = 0x95`.
5. **Ligar e desligar o bit 3.** `x |= 1u << 3` liga; `x &= ~(1u << 3)` desliga.
6. **Por que `-1 < 0U` é falso.** O −1 é convertido para \(2^{32}-1\), que não é menor que zero.
7. **Calcular shifts.** `1 << 4 = 16`, `0x80 >> 3 = 16`, `-16 >> 2 = -4`.
8. **Ordem little endian de `0x0A0B0C0D`.** `0D 0C 0B 0A`.
9. **Por que `0.1 + 0.2 != 0.3`.** Os dois decimais são arredondados; a soma não cai exatamente em 0,3.
10. **Campos e bias do float.** 8 bits de expoente, 23 de fração, bias 127.

## Perguntas-relâmpago

1. **Por que o complemento de dois é assimétrico?**
   Porque o zero precisa de uma representação; sobra um valor negativo a mais, \(TMin = -2^{w-1}\).

2. **O que acontece ao somar 1 em 127?**
   O resultado "dá a volta" e vira −128, porque a aritmética é módulo \(2^8\).

3. **Qual a diferença entre `&` e `&&`?**
   `&` compara bit a bit; `&&` interpreta os valores como verdadeiro/falso e faz curto-circuito.

4. **Como o IEEE 754 guarda o 1 da mantissa?**
   Ele é implícito em números normalizados; a fração guarda só os bits depois da vírgula.

5. **Por que comparar floats com tolerância?**
   Porque a representação é aproximada; pequenas diferenças de arredondamento são normais.
