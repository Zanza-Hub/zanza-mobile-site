# Zanza — site institucional

Site público de apresentação do Zanza, com área de acesso/downloads e documentação introdutória. Independente do frontend Flutter, backend e banco do produto. Não inclui dados históricos, APKs nem telas antigas.

## Rodar localmente

```bash
python3 -m http.server 8000
```

Acesse http://localhost:8000. O site usa HTML, CSS e JavaScript sem dependências, sem build e sem CDN. Todos os links internos são relativos, para suportar GitHub Pages em um subdiretório.

## Estrutura

- `index.html`: apresentação e canais de acesso.
- `docs/index.html`: documentação pública inicial e histórico.
- `assets/`: estilo, comportamento e identidade visual atual.
- `config/links.js`: URLs oficiais de acesso, desativadas até a publicação.
- `scripts/check.py`: validação simples de referências locais e âncoras.

## Publicar downloads

Edite `config/links.js` apenas após confirmar as URLs oficiais HTTPS. Android pode apontar para um release validado ou uma loja oficial; a versão web deve apontar para o app implantado, não para este site. O estado inicial é indisponível e não cria links fictícios. O site não hospeda APKs.

## Publicação via GitHub Pages

Sugestão: novo repositório `zanza-site`, branch `main`. Não reutilizar o repositório antigo. Confirme o conteúdo público, a identidade visual, os créditos e as políticas antes de abrir acesso.

```bash
git init -b main
git add .
git commit -m "feat: initialize Zanza institutional website"
# Crie o novo repositório no GitHub, depois configure a URL real:
git remote add origin https://github.com/SEU-USUARIO/zanza-site.git
git push -u origin main
```

No GitHub: Settings → Pages → Build and deployment → Deploy from a branch → main / (root) → Save. A disponibilidade do Pages depende do plano e das configurações do repositório. `.nojekyll` permite servir os arquivos estáticos diretamente.

## Antes do lançamento público

- Revisar a apresentação visual antes da publicação.
- Validar descrições dos recursos contra a versão distribuída.
- Definir autoria, créditos e licença de código/ativos; nenhum licenciamento novo foi presumido.
- Publicar termos de uso e política de privacidade alinhados à implementação e ao tratamento de dados.
- Atualizar canais oficiais de download, versão web, suporte e repositórios técnicos.

## Validação

```bash
python3 scripts/check.py
```

Referências históricas consultadas: README da branch `prd` e página inicial/documentação da branch `gh-pages` do Projeto_Zanza, ambos de dezembro de 2025. Seu conteúdo técnico não foi migrado como documentação atual.


## Identidade visual

O site utiliza a identidade visual do Zanza:

- `assets/zanza-icon.webp`: ícone quadrado oficial do Zanza
- `assets/zanza-banner.webp`: banner horizontal oficial do Zanza

O ícone aparece na navegação, no rodapé e no favicon. O banner aparece exclusivamente na seção “Nossa origem” da página inicial. A ilustração original do mapa é preservada.
