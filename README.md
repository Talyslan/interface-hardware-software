# Interface Hardware/Software — edição de estudo

Site de estudo da disciplina **Linguagem de Programação (LNPG)** do IFAL, Campus Maceió: do bit ao código, passando por C, memória, pilha e otimização. O material cobre as unidades 0 a 9 e os apêndices A e B, com exercícios resolvidos e resumos de revisão.

**Site:** https://talyslan.github.io/review-interface-hardware-software/

## Sobre

Este projeto é uma **readaptação** do material didático do Prof. Leo Fernandes (IFAL), com:

- texto reorganizado e reescrito em linguagem própria;
- todos os exercícios com **respostas explicadas** em seções expansíveis;
- uma página de resumo por unidade, com foco no que as questões cobram;
- navegação, busca, modo claro/escuro e layout responsivo para celular.

O conteúdo original e a autoria intelectual são do professor. A readaptação, os exercícios resolvidos e o site são de Talyslan.

## Conteúdo

| Seção | Descrição |
|---|---|
| Unidades 0–9 | Introdução, representação de dados, C, controle, funções/pilha, ponteiros, escopo, tipos do usuário, memória/SO e otimização |
| Apêndices A e B | Arquitetura Y86-64 e comparativo Python × C |
| Revisão | 12 resumos, um por unidade/apêndice |
| Consulta | Glossário e referências |

## Tecnologia

- [MkDocs](https://www.mkdocs.org/) + [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)
- Python 3 para geração das páginas
- Mermaid para diagramas e MathJax para fórmulas
- GitHub Actions + GitHub Pages para publicação

## Rodar localmente

```bash
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python3 tools/build_docs.py    # gera docs/ a partir de conteudo/ e resumos/
mkdocs serve                   # http://127.0.0.1:8000
```

Para gerar o site estático:

```bash
mkdocs build                   # saída em site/
```

## Estrutura

```
conteudo/           texto das unidades e apêndices (fonte da edição)
resumos/            resumos de revisão por unidade
estudo/             material fatiado para colar no ChatGPT (local, não versionado)
docs/               conteúdo do site (gerado + página inicial, estilos e logo)
tools/build_docs.py gera docs/unidades e docs/revisao
mkdocs.yml          configuração do site
```

## Atualizar o conteúdo

1. Edite os arquivos em `conteudo/` ou `resumos/`.
2. Rode `python3 tools/build_docs.py`.
3. Faça commit e push — o workflow publica automaticamente.

## Créditos

- **Material original:** Prof. Leo Fernandes, PhD — IFAL, Campus Maceió ([site oficial](https://leofernandesmo.github.io/hwsw-material/)).
- **Readaptação, exercícios resolvidos e site:** [Talyslan](https://github.com/Talyslan).
- **Referência acadêmica:** Bryant & O'Hallaron, *Computer Systems: A Programmer's Perspective* (CSAPP); apoio em Backes, Monteiro e Sebesta.

Consulte a página [Créditos](https://talyslan.github.io/review-interface-hardware-software/creditos/) para detalhes.
