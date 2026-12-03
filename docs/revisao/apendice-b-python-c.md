# Apêndice B — Python e C: comparativo (revisão)

## Ideia central
Python e C ocupam cantos opostos: Python prioriza **produtividade**; C prioriza **controle e desempenho**. Saber C revela o que Python esconde (memória, tipos, processador).

## Execução
- **C**: compilada para código de máquina; roda direto na CPU; rápido; exige compilar e é específico por arquitetura.
- **Python**: híbrido — compila para **bytecode** e interpreta na **PVM**; roda o `.py` direto; tipicamente 10–100× mais lento.
- Em C, muitos erros aparecem na **compilação**; em Python, só ao executar a linha.

## Tipagem (dois eixos diferentes)
| Eixo | Python | C |
|---|---|---|
| Quando | dinâmica | estática |
| Rigidez | forte (recusa misturar) | fraca (converte sozinha) |

```python
x = 10; x = "texto"      # OK
"5" + 3                  # TypeError
```
```c
int x = 10;
x = "texto";             // erro de compilação
char c = 'A'; int n = c + 1;   // n = 66
double m = 7 / 2;        // 3.0 (divisão inteira antes)
```

## Inteiros
- Python: ilimitados (`2**200` exato).
- C: tamanho fixo; `2000000000 + 2000000000` estoura e vira negativo.

## Divisão
`7 / 2` → Python 3.5 (`//` = 3); C = 3 (inteiro). Média de inteiros precisa de `/ 3.0`.

## Sintaxe e E/S
- Python: indentação; C: chaves `{ }` + `;`; tipos declarados.
- Saída C: `printf` com `%d`, `%s`, `%f`; entrada `scanf` exige `&idade`.
```c
scanf("%49s", nome);
scanf("%d", &idade);
```

## Laços e coleções
- `for i in range(5)` × `for (int i=0; i<5; i++)`.
- **Lista** Python: cresce, mistura tipos, sabe o tamanho, `IndexError`.
- **Array** C: fixo, homogêneo, sem checagem (`v[10]` lê lixo/quebra). Crescer exige `malloc`/`realloc` + cópia.

## Memória
- Python: **garbage collector**; nunca se libera manualmente.
- C: manual — `malloc`/`free`; esquecer = **vazamento**; usar depois do free = bug.

## Quadro-resumo
| Dimensão | Python | C |
|---|---|---|
| Execução | bytecode + PVM | código de máquina |
| Velocidade | 10–100× mais lenta | muito rápida |
| Tipagem | dinâmica e forte | estática e fraca |
| Inteiros | ilimitados | fixos (estouram) |
| `7/2` | 3.5 | 3 |
| Blocos | indentação | `{ }` + `;` |
| Coleção | `list` | array |
| Memória | automática | manual |
| Ponteiros | escondidos | explícitos |
| Foco | produtividade | controle |

## Pegadinhas de prova
- "Tipagem forte" ≠ "tipagem estática": são eixos independentes.
- C é fracamente tipada, mas **estaticamente** tipada.
- Python é dinamicamente tipada, mas **fortemente** tipada.
- Divisão inteira em C é a fonte clássica de médias erradas.

## O que as questões cobram

- **Q1:** o que é execução híbrida (bytecode + VM).
- **Q2–Q3:** separar tipagem dinâmica/estática de forte/fraca.
- **Q4–Q5:** divisão inteira e overflow de inteiros em C.
- **Q6:** ler nome/idade nas duas linguagens (com `&` e limite de buffer).
- **Q7–Q8:** crescer coleção e acessar índice inválido.
- **Q9:** quem gerencia memória em cada linguagem.
- **Q10:** escolher linguagem por cenário, justificando o trade-off.

## Perguntas-relâmpago
1. O que significa híbrido? 2. Dinâmica × estática? 3. Forte × fraca? 4. Por que `7/2` difere? 5. Quem libera memória em cada uma?
