# Unidade 7 — Tipos definidos pelo usuário (revisão)

## Explicando sem pressa

Até agora, os tipos eram simples (um inteiro, um caractere) ou homogêneos (um array de inteiros). Mas uma pessoa não é só um nome nem só uma idade: é um conjunto de campos de tipos diferentes. A `struct` resolve isso, agrupando tudo em um único tipo.

A `union` parece uma struct, mas é o oposto: em vez de somar espaços, faz os campos **compartilharem** o mesmo espaço. Só um valor faz sentido por vez. `enum` dá nomes a números, e `typedef` cria apelidos para tipos.

Na memória, uma struct é apenas uma região contígua com **deslocamentos** bem definidos. O compilador insere **padding** para respeitar o alinhamento exigido pelo hardware.

## Conceitos essenciais

**Struct.** Agrupa campos. O acesso é com `.`; a cópia com `=` copia todos os campos (diferente de array). Pode conter outras structs e formar arrays.

**Ponteiro para struct.** `p->campo` é o mesmo que `(*p).campo`. O atalho existe porque `.` tem precedência maior que `*`.

**Union.** Todos os campos começam no mesmo endereço; o tamanho é o do maior membro. Serve para reinterpretar bytes, mas é fácil perder o controle de qual campo está ativo.

**Enum.** Cada nome vale um inteiro, começando em 0. Você pode fixar valores explicitamente. O código fica mais legível do que usar números soltos.

**Typedef.** Cria um sinônimo, não um tipo novo. Muito usado para dispensar a palavra `struct`.

**Layout e padding.** Cada campo tem um offset. Um `int` precisa começar em endereço múltiplo de 4; um `double`, de 8. Para garantir isso, o compilador insere bytes vazios. Por isso `sizeof` às vezes é maior que a soma dos campos.

```c
struct S1 { int i; char c; int j; };
```

`i` ocupa 0–3, `c` ocupa 4, o padding ocupa 5–7 e `j` ocupa 8–11: total 12 bytes, não 9.

**Ordem importa.** Declarar campos do maior para o menor alinhamento reduz o padding. Isso importa quando há milhões de structs ou quando os dados vão para a rede.

## Erros comuns

- Achar que union soma os tamanhos.
- Usar `.` em um ponteiro para struct.
- Esperar que `typedef` crie um tipo distinto para o compilador.
- Calcular `sizeof` apenas somando os campos, ignorando padding.
- Ler um membro de union diferente do que foi escrito.

## O que as questões cobram

1. **Struct ponto e distância.** Dois campos `double`; distância com `sqrt(dx*dx + dy*dy)`.
2. **`c.campo` × `p->campo`.** O primeiro acessa a variável; o segundo, via ponteiro.
3. **Struct × union.** Struct soma espaços; union sobrepõe no mesmo endereço.
4. **Tamanho da union `{ int; char[4]; }`.** 4 bytes, o tamanho do maior membro.
5. **Valores de um enum de meses.** Janeiro 0 e dezembro 11 (se começarem em zero).
6. **Reescrever com `typedef`.** `typedef struct { ... } Cadastro;` e usar `Cadastro c;`.
7. **Array de structs com média.** Ler os alunos, calcular a média e guardar o índice do maior.
8. **Struct aninhada.** `struct retangulo` com dois `struct ponto`; acesso `r.sup_esq.x`.
9. **Por que `->` existe.** Para evitar `(*p).campo` e deixar o acesso por ponteiro claro.
10. **`sizeof` de `{ char a; int b; }`.** 8 bytes: 1 de `a`, 3 de padding e 4 de `b`.

## Perguntas-relâmpago

1. **Struct pode ser copiada com `=`?**
   Sim. Array não pode; struct copia todos os campos.

2. **Qual o tamanho de uma union?**
   O do maior membro, pois todos compartilham o mesmo espaço.

3. **O que um `enum` vale para o compilador?**
   Um inteiro; os nomes são apenas constantes simbólicas.

4. **Por que existe padding?**
   Para alinhar cada campo ao múltiplo exigido pelo hardware.

5. **Como reduzir o tamanho de uma struct?**
   Ordenando os campos do maior para o menor alinhamento.
