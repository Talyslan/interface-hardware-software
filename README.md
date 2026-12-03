# Interface Hardware/Software — site de estudo

🌐 **Site publicado:** <https://talyslan.github.io/review-interface-hardware-software/>

Versão navegável do material de **Linguagem de Programação (LNPG / IFAL)**, gerada a partir do site original de Leo Fernandes. Inclui as 10 unidades, os 2 apêndices, glossário, referências e 12 resumos de revisão.

## Rodar localmente

```bash
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python3 tools/build_docs.py    # copia/limpa os Markdown para docs/
mkdocs serve                   # http://127.0.0.1:8000
```

Para gerar o site estático: `mkdocs build` (a saída vai para `site/`).

## Publicar (opções gratuitas)

### 1. Netlify Drop — mais rápido, sem git

1. Gere o site: `mkdocs build`.
2. Abra <https://app.netlify.com/drop>.
3. Arraste a pasta `site/` para a página.
4. Em segundos você recebe uma URL tipo `https://nome-aleatorio.netlify.app`.
5. Crie uma conta gratuita para manter o site e poder trocar o nome/subdomínio.

### 2. GitHub Pages — recomendado (URL estável e atualização automática)

1. Crie um repositório no GitHub (pode ser público) e envie este projeto:
   ```bash
   git init
   git add .
   git commit -m "site de estudo"
   git branch -M main
   git remote add origin https://github.com/SEU-USUARIO/studar-ne-fio.git
   git push -u origin main
   ```
2. No repositório: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. O workflow `.github/workflows/deploy-site.yml` roda sozinho a cada `push` na `main`.
4. A URL fica `https://SEU-USUARIO.github.io/studar-ne-fio/`.
5. Ajuste `site_url` no `mkdocs.yml` para essa URL (melhora canonical/sitemap).

### 3. Cloudflare Pages / Vercel

Conecte o repositório, use como comando de build `pip install -r requirements.txt && python3 tools/build_docs.py && mkdocs build` e diretório de saída `site`.

## Estrutura

```
unidades/            material completo em Markdown (fonte)
resumos/             1 página de revisão por unidade
estudo/              material fatiado para colar no ChatGPT
tools/build_docs.py  gera docs/ a partir de unidades/ e resumos/
docs/                conteúdo do site (gerado + página inicial e estilos)
mkdocs.yml           configuração do site (tema, menu, plugins)
site/                site estático gerado (não versionar)
```

## Créditos

Conteúdo original: **Leo Fernandes, PhD** — IFAL, Campus Maceió.
Material oficial: <https://leofernandesmo.github.io/hwsw-material/>
