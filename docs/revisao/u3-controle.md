# Unidade 3 — Estruturas de controle (revisão)

## Explicando sem pressa

Até aqui os programas eram uma linha reta. Estruturas de controle criam **desvios** e **repetições**: escolher um caminho ou voltar para trás. Pense em trilhos de trem: a condição decide para qual trilho o fluxo segue, e o laço é um trilho que retorna ao início enquanto a condição permitir.

Em C, a regra é simples e vale para tudo: **zero é falso; qualquer outro valor é verdadeiro**. Não existe um tipo booleano obrigatório; o resultado de uma comparação é apenas 0 ou 1.

## Conceitos essenciais

**Condicionais.** `if`, `else if` e `else` escolhem blocos. Se você colocar `;` logo após a condição, cria um `if` vazio e o bloco seguinte executa sempre. O `else` pertence ao `if` mais próximo, não à indentação.

**Ternário.** `maior = (a > b) ? a : b;` é uma expressão que devolve um dos dois valores. Útil para escolhas curtas; não substitui um `if` com vários comandos.

**Switch.** Compara uma variável inteira ou char com valores constantes. Cada `case` é um ponto de entrada; sem `break`, a execução continua no próximo caso (*fallthrough*). `default` cobre o que não casou.

**Laços.** `while` testa antes (pode executar zero vezes); `do`-`while` testa depois (executa ao menos uma vez); `for` concentra inicialização, condição e passo. O `for` é apenas uma forma mais organizada de `while`.

**Controle dentro do laço.** `break` encerra o laço; `continue` pula para a próxima iteração. Dentro de laços aninhados, `break` sai apenas do mais interno. `goto` existe, mas deve ser usado com parcimônia — quase sempre há uma solução mais clara.

**Na máquina.** A CPU compara ajustando flags (`ZF` zero, `SF` sinal, `CF` carry, `OF` overflow) e então salta condicionalmente. Um `if` vira `cmp` + salto; um laço vira `cmp` + salto para trás. Reconhecer esse par no `objdump` é reconhecer a estrutura original.

## Erros comuns

- Esquecer o `break` no `switch` e deixar a execução vazar.
- Usar `continue` em um `while` e pular a atualização da variável, criando laço infinito.
- Confundir `break` (sai do laço) com `continue` (pula a iteração).
- Esquecer o `;` obrigatório no `do`-`while`.
- Achar que `if (x = 5)` compara.

## O que as questões cobram

1. **Múltiplos de 3 de 1 a 100.** Um `for` com `if (i % 3 == 0)` ou passo 3.
2. **Converter `for` em `while`.** Inicialização antes; condição no `while`; incremento no fim do corpo.
3. **Par ou ímpar.** `n % 2 == 0` indica par.
4. **Maior de dois com ternário.** `(a > b) ? a : b`.
5. **Por que `if (x = 5)` é sempre verdadeiro.** Porque atribui e o valor da expressão é 5.
6. **Dia da semana com `switch`.** Um `case` por número, com `break`, e `default` para inválido.
7. **`while` × `do`-`while`.** O segundo executa ao menos uma vez; ideal para menus e validação.
8. **Saída de um laço com `continue`.** Para ímpares de 1 a 6, imprime `1 3 5`.
9. **Tabuada com laços aninhados.** Laço externo para linhas, interno para colunas.
10. **Par `cmp` + salto.** É a tradução de um `if`: compara e desvia conforme a condição.

## Perguntas-relâmpago

1. **O que significa "zero é falso"?**
   Que qualquer expressão igual a 0 é tratada como falsa; qualquer outro valor é verdadeiro.

2. **Por que o `switch` precisa de `break`?**
   Porque os `case` são rótulos de entrada, não blocos isolados; sem `break`, a execução continua no próximo.

3. **Quando o `do`-`while` é melhor?**
   Quando o corpo precisa rodar pelo menos uma vez, como exibir um menu antes de ler a opção.

4. **O que um `continue` faz em um `for`?**
   Pula o resto do corpo e vai para o incremento, depois para o teste.

5. **Como um laço aparece no assembly?**
   Como um `cmp` seguido de salto condicional para trás, voltando ao início do corpo.
