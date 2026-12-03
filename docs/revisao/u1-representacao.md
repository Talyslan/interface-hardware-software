# Unidade 1 — Representação de dados (revisão)

## Ideia central
Tudo é bit; o **tipo** dá o contexto. Três leituras do mesmo padrão: **sem sinal**, **complemento de dois** e **ponto flutuante**. Como o número de bits é finito, operações podem **estourar** (overflow).

## Bytes, endereços e bases
- Memória = vetor de **bytes** (8 bits), cada um com um **endereço**.
- **Palavra** de w bits → espaço de endereços de 0 a \(2^w-1\) (32 bits = 4 GB; 64 bits = 16 EB).
- Hexadecimal: cada dígito = 4 bits (conversão imediata). `0x` em C.

## Inteiros
Sem sinal: \(B2U_w = \sum x_i 2^i\); faixa \(0\) a \(UMax = 2^w-1\).

Complemento de dois: o bit mais significativo pesa **negativo**:
\[ B2T_w = -x_{w-1}2^{w-1} + \sum_{i=0}^{w-2} x_i 2^i \]
Faixa assimétrica: \(TMin = -2^{w-1}\), \(TMax = 2^{w-1}-1\) (8 bits: −128 a 127). Todos os bits em 1 = −1.

**Overflow** é circular (módulo \(2^n\)): `unsigned char 255+1 → 0`; `signed char 127+1 → -128`.

**Signed × unsigned**: na comparação, o signed é convertido para unsigned → `-1 < 0U` é **falso** (−1 vira \(2^{32}-1\)).

## Operadores bit a bit
`&` (E), `|` (OU), `~` (NÃO), `^` (XOR). Uso típico: **mascaramento**.
- extrair byte baixo: `x & 0xFF`
- ligar bit 4: `x | (1u << 4)`
- desligar: `x & ~0xFFu`
- inverter bit 0: `x ^ 1u`

**Lógicos** `&&`, `||`, `!` retornam 0/1 e fazem **curto-circuito** (`p && *p` é seguro).

## Deslocamentos
- `x << k` = multiplicar por \(2^k\) (preenche com zeros).
- `x >> k`: **lógico** (unsigned, zeros) ou **aritmético** (signed, copia o bit de sinal) = dividir por \(2^k\).
- **Precedência**: `+` antes de `<<`; `1 << 2 + 3` = `1 << 5` = 32. Use parênteses.

## Caracteres e endianness
`char` = 1 byte; ASCII: `'A'=65`, `'a'=97`, `'0'=48`; string termina em `'\0'`.
**Little endian**: byte menos significativo primeiro (Intel/ARM). **Big endian**: mais significativo primeiro (redes, algumas IBM). Para `0x01234567`: LE = `67 45 23 01`; BE = `01 23 45 67`.

## IEEE 754
\(V = (-1)^s \times M \times 2^E\). Campos:
| Formato | Sinal | Expoente | Fração |
|---|---|---|---|
| float | 1 | 8 | 23 |
| double | 1 | 11 | 52 |

- **Normalizado**: \(E = e - Bias\), Bias = 127 (float) / 1023 (double); mantissa \(M = 1,f\) (**1 implícito**).
- **Denormalizado** (`exp`=0): \(M = 0,f\), números perto de zero.
- **Especiais** (`exp`=1): fração 0 → ±∞; fração ≠ 0 → **NaN**.

Exemplo 6,5: \(110{,}1_2 = 1{,}101_2 \times 2^2\) → s=0, e=129, fração `101` + zeros.

Ponto flutuante é **aproximado**: `0.1 + 0.2 != 0.3`; nunca compare com `==`; soma não é associativa.

## Pegadinhas de prova
- `UMax` e `TMax` não são o mesmo número.
- Shift à direita de negativo é **aritmético** (depende do compilador/implementação, mas o esperado é preservar sinal).
- `~` de `unsigned char` promove para `int` — cuidado com casts.
- IEEE 754 não representa todos os decimais exatamente.

## O que as questões cobram

- **Q1–Q3:** conversão de bases, negativo em complemento de dois e overflow de `unsigned`.
- **Q4–Q5:** prever resultados de `&`, `|` e `^`; escrever máscaras para ligar/desligar um bit.
- **Q6:** explicar a conversão `signed` → `unsigned` em `-1 < 0U`.
- **Q7:** shifts com e sem sinal (inclusive negativo).
- **Q8:** ordem dos bytes em little endian.
- **Q9:** por que `0.1 + 0.2 != 0.3`.
- **Q10:** campos e bias do IEEE 754.

## Perguntas-relâmpago
1. −6 em 8 bits? (`11111010`) 2. Por que `-1 < 0U` é falso? 3. `1 << 2 + 3`? (32) 4. Campos e bias do float? 5. Por que `0.1+0.2 != 0.3`?
