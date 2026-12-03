# Unidade 9 — Otimização de desempenho (revisão)

## Ideia central
Correção vem primeiro. Otimizar é **medir**, achar o **gargalo** e só então transformar — sempre preservando o comportamento.

## Níveis de otimização
| Nível | Efeito |
|---|---|
| `-O0` | sem otimização (padrão) |
| `-O1` | básicas, já melhora bastante |
| `-O2` | padrão da indústria |
| `-O3` | mais agressivo, pode aumentar o código |

Só ligar `-O2` pode dobrar a velocidade sem esforço.

## Limite do compilador: aliasing
```c
void twiddle1(long *xp, long *yp) { *xp += *yp; *xp += *yp; }
void twiddle2(long *xp, long *yp) { *xp += 2 * *yp; }
```
Se `xp == yp`, `twiddle1` quadruplica e `twiddle2` triplica. Como o compilador **não sabe** se os ponteiros se sobrepõem (*memory aliasing*), não pode trocar um pelo outro. O programador precisa escrever código otimizável.

## Meça antes
- Use **profiler** para achar o gargalo; intuição costuma errar.
- **Lei de Amdahl**: acelerar parte pequena rende pouco.
- Métrica de laços no CSAPP: **CPE** (ciclos por elemento).

## Code motion
Mover cálculo **invariante** para fora do laço.
```c
// O(n²): strlen a cada iteração
for (int i = 0; i < strlen(s); i++) ...
// O(n): calcula uma vez
int len = strlen(s);
for (int i = 0; i < len; i++) ...
```
Para ~1 milhão de caracteres: minutos × milissegundos (ganho > 500.000×). O compilador muitas vezes não pode fazer isso sozinho (não sabe se `strlen` tem efeito colateral).

## Acumulador local
```c
for (...) *dest = *dest OP data[i];   // 2 acessos à memória por volta
acc = IDENT;
for (...) acc = acc OP data[i];       // acumula em registrador
*dest = acc;                          // escreve uma vez
```
Ganho típico de **2× a 5×**.

## ILP e paralelismo
Processadores modernos executam várias instruções em paralelo/fora de ordem (**ILP**).
- **Loop unrolling**: mais trabalho por iteração, menos custo de controle.
- **Múltiplos acumuladores**: quebram a **cadeia de dependências**; duas somas independentes rodam em paralelo.
```c
data_t acc0 = IDENT, acc1 = IDENT;
for (i = 0; i < n; i += 2) {
    acc0 = acc0 OP data[i];
    acc1 = acc1 OP data[i+1];
}
result = acc0 OP acc1;
```
Ganho satura: 2 acumuladores ≈ 2×; 4 rende menos que 4× (limites do hardware e combinação final).

## Localidade também é otimização
Percorrer matriz por linhas (stride-1) em vez de colunas pode ser várias vezes mais rápido sem mudar o algoritmo (Unidade 8).

## Pegadinhas de prova
- Otimizar sem medir costuma acelerar o que não importa.
- `-O2` não corrige código com comportamento indefinido (ex.: overflow com sinal).
- Unrolling e múltiplos acumuladores não mudam o resultado, só a ordem das operações — cuidado com ponto flutuante (não associativo).
- Ganho de ILP não é linear.

## O que as questões cobram

- **Q1:** efeito prático de `-O0` × `-O2`.
- **Q2:** aliasing impedindo a troca de `f` por `g`.
- **Q3–Q4:** identificar O(n²) e aplicar code motion.
- **Q5:** por que acumular em registrador é mais rápido.
- **Q6:** medir/profiler e Lei de Amdahl.
- **Q7–Q8:** loop unrolling e múltiplos acumuladores (ILP).
- **Q9:** localidade como otimização.
- **Q10:** quando otimizar prejudica legibilidade/manutenção.

## Perguntas-relâmpago
1. Por que `twiddle1` ≠ `twiddle2`? 2. O que é CPE? 3. Por que `lower1` é O(n²)? 4. O que é code motion? 5. Como dois acumuladores aceleram?
