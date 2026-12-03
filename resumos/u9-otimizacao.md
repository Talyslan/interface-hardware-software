# Unidade 9 — Otimização de desempenho (revisão)

## Explicando sem pressa

Otimizar não é reescrever o programa inteiro por intuição. É **medir**, descobrir onde o tempo realmente vai e melhorar só aquele ponto. Muitas vezes o gargalo não está onde parece, e uma otimização no lugar errado não muda o total.

O compilador ajuda, mas não pode fazer tudo. Ele só aplica transformações que preservam o comportamento em todos os casos. Quando dois ponteiros podem apontar para o mesmo lugar, por exemplo, ele não pode assumir independência. Aí entra o programador, escrevendo código que deixa a otimização possível.

## Conceitos essenciais

**Níveis de otimização.** `-O0` não otimiza; `-O1` faz o básico; `-O2` é o padrão da indústria; `-O3` é mais agressivo e pode aumentar o código. Ligar `-O2` costuma dobrar o desempenho sem esforço.

**Aliasing.** Se `xp` e `yp` apontam para o mesmo endereço, `*xp += *yp` duas vezes não equivale a `*xp += 2 * *yp`. Como o compilador não sabe, mantém a versão segura e mais lenta.

**Medição.** Use um profiler para achar o gargalo. A Lei de Amdahl mostra que acelerar uma fração pequena rende pouco. Para laços, o CSAPP usa CPE (ciclos por elemento).

**Code motion.** Mover para fora do laço um cálculo que não muda. Chamar `strlen` na condição de um laço é o exemplo clássico: a função percorre a string inteira a cada iteração, tornando o laço O(n²). Calcular o tamanho uma vez o torna O(n).

**Acumulador local.** Ler e escrever a memória a cada iteração custa caro. Acumular em uma variável local mantém o valor em registrador e escreve uma única vez no final.

**ILP.** Processadores modernos executam várias instruções ao mesmo tempo. Loop unrolling reduz o custo do controle; múltiplos acumuladores quebram a cadeia de dependências e permitem somas paralelas. O ganho satura: dois acumuladores ajudam até certo ponto, quatro rendem menos que o dobro.

**Localidade.** A ordem de acesso à memória também é otimização: percorrer matrizes por linhas pode ser várias vezes mais rápido.

## Erros comuns

- Otimizar sem medir e acelerar a parte errada.
- Achar que `-O2` corrige código com comportamento indefinido.
- Aplicar múltiplos acumuladores em ponto flutuante e alterar o resultado (a soma não é associativa).
- Confundir redução de latência com aumento de vazão.
- Sacrificar legibilidade sem ganho medido.

## O que as questões cobram

1. **`-O0` × `-O2`.** O segundo aplica otimizações seguras e costuma reduzir bastante o tempo.
2. **O que é aliasing.** Dois ponteiros podem apontar para o mesmo endereço; isso impede certas trocas.
3. **Por que `strlen` no laço é O(n²).** Porque percorre a string em cada uma das n iterações.
4. **O que é code motion.** Mover um cálculo invariante para fora do laço.
5. **Por que acumular em local.** Evita leituras e escritas na memória por iteração.
6. **Por que medir.** Para achar o gargalo; por Amdahl, o ganho total depende da fração acelerada.
7. **O que é loop unrolling.** Processar mais elementos por iteração, reduzindo o controle do laço.
8. **Como dois acumuladores ajudam.** Criam duas cadeias independentes que o processador executa em paralelo.
9. **Como localidade otimiza.** Acessos sequenciais aproveitam os blocos da cache.
10. **Quando otimizar prejudica.** Quando reduz legibilidade ou introduz bugs sem ganho relevante.

## Perguntas-relâmpago

1. **Otimizar antes de medir faz sentido?**
   Não. Você pode gastar esforço em uma parte que quase não influencia o tempo total.

2. **O que o compilador não pode assumir?**
   Que ponteiros diferentes apontam para lugares diferentes; isso limita várias transformações.

3. **Por que code motion funciona?**
   Porque o resultado do cálculo é o mesmo em todas as iterações; basta calcular uma vez.

4. **O que limita o ganho do ILP?**
   Dependências, número de unidades de execução, latência e o custo de combinar os resultados.

5. **Otimização e legibilidade podem conviver?**
   Sim, quando a mudança é simples, medida e documentada; o problema é otimizar por vaidade.
