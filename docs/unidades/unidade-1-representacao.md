# Unidade 1 — O mesmo byte, três leituras

!!! abstract "Em 30 segundos"
    Um padrão de bits não tem significado até você escolher como lê-lo. Nesta unidade você aprende as três leituras que sustentam tudo: **sem sinal**, **complemento de dois** e **ponto flutuante** — e por que operações com bits finitos podem "dar a volta".

## Bytes, endereços e o tamanho da palavra

A memória é um vetor de **bytes** (8 bits), e cada byte tem um **endereço** único. Programas não manipulam bits soltos: trabalham com bytes endereçáveis.

O tamanho da **palavra** (*word size*) define o alcance dos endereços: com \(w\) bits, existem \(2^w\) endereços, de \(0\) a \(2^w-1\). Numa máquina de 32 bits isso dá 4 GB; de 64 bits, 16 EB.

Para escrever padrões de bits sem sofrimento, usa-se **hexadecimal**: cada dígito vale exatamente 4 bits. `1010 1111` vira `0xAF` na hora. Em C, o prefixo é `0x`.

## Inteiros sem sinal

Lendo todos os bits como magnitude pura:

\[ B2U_w(\vec{x}) = \sum_{i=0}^{w-1} x_i\,2^i \]

O menor valor é 0; o maior é \(UMax_w = 2^w - 1\) (todos os bits em 1). Cada valor tem **exatamente uma** representação.

## Complemento de dois

Para representar negativos, o bit mais significativo passa a pesar **negativo**:

\[ B2T_w(\vec{x}) = -x_{w-1}\,2^{w-1} + \sum_{i=0}^{w-2} x_i\,2^i \]

Consequências que você deve saber de cor:

- bit de sinal 0 → valor não negativo; 1 → negativo;
- faixa **assimétrica**: \(TMin = -2^{w-1}\), \(TMax = 2^{w-1}-1\);
- todos os bits em 1 valem \(-1\);
- 8 bits: \(-128\) a \(127\).

| Tipo típico | Faixa |
|---|---|
| `char` (8 bits) | −128 a 127 |
| `unsigned char` | 0 a 255 |
| `short` (16 bits) | −32.768 a 32.767 |
| `int` (32 bits) | −2.147.483.648 a 2.147.483.647 |
| `unsigned` (32 bits) | 0 a 4.294.967.295 |

## Overflow: a aritmética é circular

Com bits finitos, o resultado "não cabe" e dá a volta (módulo \(2^w\)):

- `unsigned char 255 + 1` → `0`;
- `signed char 127 + 1` → `-128`.

É isso que explica o clássico `200 * 300 * 400 * 500 = -884901888`: o valor real (12 bilhões) não cabe em 32 bits e o padrão restante é interpretado como negativo.

!!! danger "A pegadinha de signed × unsigned"
    Em C, ao comparar `signed` com `unsigned`, o valor com sinal é **convertido** para sem sinal. Por isso `-1 < 0U` é **falso**: `-1` vira \(2^{32}-1\).

## Operadores bit a bit

| Operador | Efeito |
|---|---|
| `&` | 1 só se ambos forem 1 |
| `\|` | 1 se algum for 1 |
| `~` | inverte todos os bits |
| `^` | 1 se forem diferentes |

O uso mais comum é **mascaramento**:

```c
x & 0xFF        // isola o byte menos significativo
x | (1u << 4)   // liga o bit 4
x & ~(1u << 4)  // desliga o bit 4
x ^ (1u << 4)   // inverte o bit 4
```

Não confunda com os **lógicos** `&&`, `||` e `!`, que tratam "diferente de zero" como verdadeiro, devolvem 0/1 e fazem **curto-circuito** — por isso `p && *p` é seguro mesmo com `p` nulo.

## Deslocamentos

- `x << k`: multiplica por \(2^k\), preenchendo com zeros.
- `x >> k`: divide por \(2^k\). Em `unsigned`, entra zero (**lógico**); em `signed`, costuma entrar uma cópia do bit de sinal (**aritmético**).

Cuidado com precedência: `1 << 2 + 3` é `1 << 5` = 32, não 7. Use parênteses.

## Caracteres e ordem de bytes

`char` é um byte; strings são vetores de `char` terminados em `'\0'`. Na tabela ASCII, `'A'` = 65, `'a'` = 97, `'0'` = 48 — e letras são contíguas (`'a' + 1 == 'b'`).

Objetos de vários bytes levantam a questão da **ordem de bytes**:

| Valor `0x01234567` | `0x100` | `0x101` | `0x102` | `0x103` |
|---|---|---|---|---|
| Big endian | `01` | `23` | `45` | `67` |
| Little endian | `67` | `45` | `23` | `01` |

Intel/AMD e ARM usam little endian; protocolos de rede usam big endian.

## Ponto flutuante (IEEE 754)

A forma geral é \(V = (-1)^s \times M \times 2^E\):

| Formato | Sinal | Expoente | Fração |
|---|---|---|---|
| `float` | 1 | 8 | 23 |
| `double` | 1 | 11 | 52 |

- **Normalizado** (`exp` entre 0 e o máximo): \(E = e - Bias\), com \(Bias = 127\) (`float`) ou 1023 (`double`); a mantissa tem **1 implícito**: \(M = 1,f\).
- **Denormalizado** (`exp` = 0): \(M = 0,f\); cobre valores muito próximos de zero.
- **Especiais** (`exp` todo 1): fração 0 → ±∞; fração ≠ 0 → **NaN**.

Exemplo, `6,5`: \(110{,}1_2 = 1{,}101_2 \times 2^2\). Logo \(s=0\), \(e = 2 + 127 = 129\) (`10000001`) e a fração guardada é `101` seguida de zeros.

!!! warning "Ponto flutuante é aproximado"
    Muitos decimais não têm representação binária exata, então `0.1 + 0.2 != 0.3`. Nunca compare floats com `==`; compare a diferença com uma tolerância. A soma também não é associativa — o que já derrubou sistemas reais.

## O que mais cai em prova

- Converter entre binário, decimal e hexadecimal.
- Escrever negativos em complemento de dois e prever overflow.
- Distinguir `&` de `&&` e prever resultados de máscaras.
- Saber o efeito de `<<` e `>>`, inclusive com negativos.
- Identificar campos, bias e casos especiais do IEEE 754.

## Exercícios

**1.** Converta 45 para binário e hexadecimal.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

\(45 = 32 + 8 + 4 + 1 = 101101_2\). Agrupando de 4 em 4: `0010 1101` = **0x2D**.

</details>

**2.** Represente −6 em complemento de dois com 8 bits.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

\(+6 = 00000110\). Invertendo: `11111001`; somando 1: **`11111010`** (0xFA). Conferindo: \(-128 + 64 + 32 + 16 + 8 + 2 = -6\).

</details>

**3.** Por que `unsigned char x = 255; x = x + 1;` resulta em 0?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque 256 não cabe em 8 bits. A aritmética é módulo \(2^8\): `256 mod 256 = 0`. Os bits que "sobram" são descartados. O mesmo raciocínio vale para qualquer tipo: o resultado dá a volta na faixa.

</details>

**4.** Calcule `0x6A & 0x0F`, `0x6A | 0x0F` e `0x6A ^ 0xFF`.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

`0x6A = 0110 1010`.

- `& 0x0F` (`0000 1111`) → `0000 1010` = **0x0A** (isola o nibble baixo).
- `| 0x0F` → `0110 1111` = **0x6F**.
- `^ 0xFF` → `1001 0101` = **0x95** (inverte todos os bits do byte).

</details>

**5.** Escreva expressões para ligar e para desligar o bit 3 de `x`, sem alterar os demais.

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

```c
x |=  (1u << 3);   // liga
x &= ~(1u << 3);   // desliga
```

`1u << 3` cria a máscara `00001000`; o OU liga e o E com a negação desliga.

</details>

**6.** Por que `-1 < 0U` é falso em C?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Na comparação, o `int` −1 é convertido para `unsigned`: seus 32 bits viram \(2^{32}-1 = 4.294.967.295\). A comparação passa a ser `4294967295 < 0`, que é falsa.

</details>

**7.** Calcule `1 << 4`, `0x80 >> 3` (lógico) e `-16 >> 2` (aritmético).

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

- `1 << 4` = **16**.
- `0x80 >> 3` = `128 >> 3` = **16** (0x10).
- `-16 >> 2` = **−4**: o shift aritmético preserva o sinal e equivale a dividir por 4.

</details>

**8.** Uma máquina little endian guarda o `int` `0x0A0B0C0D`. Em que ordem os bytes aparecem?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Do menor endereço para o maior: **`0D 0C 0B 0A`**. Little endian coloca primeiro o byte **menos** significativo.

</details>

**9.** Por que `0.1 + 0.2 == 0.3` é falso?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

Porque 0,1 e 0,2 não têm representação binária finita exata; são arredondados. A soma dos dois arredondamentos resulta em algo como `0.30000000000000004`, que não é bit a bit igual a 0,3. Compare com tolerância: `fabs(a - b) < 1e-9`.

</details>

**10.** No `float`, quantos bits têm expoente e fração? Qual o bias?

<details class="resposta" markdown="1">
<summary>Ver resposta</summary>

**8 bits de expoente**, **23 de fração** (mais 1 de sinal = 32). O bias é \(2^{8-1}-1 = \) **127**. No `double`: 11 bits de expoente, 52 de fração e bias 1023.

</details>
