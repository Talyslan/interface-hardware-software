# Unidade 8 — SO e hierarquia de memória (revisão)

## Explicando sem pressa

Existe um desequilíbrio físico no computador: memória rápida é pequena e cara; memória grande é lenta. Se a CPU esperasse todo acesso na memória principal, passaria a maior parte do tempo parada. A solução é uma **hierarquia**: pequenos níveis rápidos guardam cópias dos dados que provavelmente serão usados, evitando o caminho longo.

Isso só funciona porque programas não acessam a memória de forma aleatória. Eles têm **localidade**: usam o mesmo dado várias vezes e acessam endereços próximos. A cache aposta nesse comportamento.

## Conceitos essenciais

**Tecnologias.** SRAM é rápida e cara, usada em caches. DRAM é a memória principal. SSD e disco são muito maiores, porém muito mais lentos.

**Hierarquia.** Registradores → L1 → L2 → L3 → DRAM → disco → rede. Cada nível é cache do seguinte. Os dados são transferidos em **blocos**, não em bytes isolados.

**Localidade temporal.** Um dado usado agora tende a ser usado de novo em breve. A variável acumuladora de um laço é o exemplo clássico.

**Localidade espacial.** Ao acessar um endereço, os vizinhos provavelmente serão acessados. Percorrer um vetor em ordem aproveita isso, porque o bloco traz vários elementos de uma vez.

**Hit e miss.** Hit é quando o dado está na cache; miss é quando precisa buscá-lo no nível inferior. Em caso de miss, a cache guarda o bloco e pode remover outro, geralmente o usado há mais tempo (LRU).

**Ordem dos laços.** Matrizes em C são armazenadas por linhas. Percorrer por linhas anda de forma sequencial (stride-1); percorrer por colunas salta de bloco em bloco (stride-N) e gera muitos misses. O resultado é o mesmo; o tempo pode mudar muito.

**Memória virtual.** A MMU traduz endereços virtuais em físicos. Isso permite três coisas: usar o disco como extensão da DRAM (páginas), dar a cada processo um espaço de endereços próprio e proteger a memória entre processos.

**Page fault.** Quando a página acessada não está na memória física, o SO a busca no disco e retoma a instrução. Não é um erro fatal; é parte do funcionamento.

## Erros comuns

- Dizer que a cache "aumenta" a memória. Ela guarda cópias.
- Achar que localidade é configurada no código; é comportamento do programa.
- Confundir hit com acerto de algoritmo; é acerto de cache.
- Achar que percorrer colunas é sempre igual a percorrer linhas.
- Achar que page fault encerra o programa.

## O que as questões cobram

1. **Por que existe hierarquia.** Porque velocidade, tamanho e custo não crescem juntos; níveis compensam com localidade.
2. **Exemplos de localidade.** Temporal: reusar `soma` no laço. Espacial: percorrer `v[0], v[1], ...`.
3. **Hit e miss.** Hit é leitura rápida na cache; miss busca o bloco no nível inferior.
4. **Stride-1 × stride-N.** O primeiro usa o bloco inteiro; o segundo troca de bloco a cada acesso.
5. **Ordem dos laços.** Por linhas acompanha o layout row-major; por colunas gera misses.
6. **Níveis de cache.** Registradores são os mais rápidos; disco é o mais lento.
7. **Página e page fault.** Página é um bloco virtual (tipicamente 4 KB); page fault é sua ausência na DRAM.
8. **Três papéis da memória virtual.** Cache de páginas, gerência de espaço e proteção.
9. **Como a memória virtual protege.** A tradução verifica permissões e impede acessos a páginas de outros processos.
10. **Abstrações do SO.** Processo esconde a CPU compartilhada; memória virtual, a memória física; arquivo, os dispositivos.

## Perguntas-relâmpago

1. **Por que acessar um vetor em ordem é mais rápido?**
   Porque os vizinhos chegam juntos no mesmo bloco de cache.

2. **O que acontece em um miss?**
   A cache busca o bloco no nível inferior, guarda e possível remove outro.

3. **Qual a diferença entre DRAM e disco?**
   A DRAM é muito mais rápida e menor; o disco é enorme, barato e lento.

4. **Memória virtual é memória no disco?**
   Não. É uma abstração que usa o disco como apoio para páginas ausentes.

5. **Como dois processos ficam isolados?**
   Cada um tem seu espaço virtual; a tradução e as permissões impedem acessos cruzados.
