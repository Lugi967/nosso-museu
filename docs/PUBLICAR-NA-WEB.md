# Colocar o jogo no navegador

**Situação:** o jogo ainda não está publicado. A exportação Web foi testada no Chrome com Godot 4.5.1: abriu sem erros, a passagem da floresta para o museu funcionou e rodou a 60 quadros por segundo. As outras salas não foram percorridas no navegador.

> Publicar deixa as fotos do casal em um site aberto. Só publique com a confirmação do dono do repositório.

## Testar no computador

1. No Godot 4.5.1, em **Editor > Gerenciar Modelos de Exportação**, baixe os modelos (cerca de 1,3 GB).
2. Exporte. A configuração já está em `jogo-museu/export_presets.cfg`:
   ```sh
   mkdir web
   godot --headless --path jogo-museu --import
   godot --headless --path jogo-museu --export-release Web ../web/index.html
   python -m http.server 8000 --directory web
   ```
3. Abra `http://localhost:8000`. Abrir o `index.html` direto do disco não funciona.

A pasta `web/` fica fora do Git. São cerca de 54 MB, ou uns 27 MB para baixar com compressão.

Não mude estas opções sem motivo:

- `variant/thread_support=false`: o GitHub Pages não envia os cabeçalhos que a versão com threads exige.
- `include_filter="*.json"`: sem isso `maps.json` pode ficar de fora e os cenários não montam.

## Publicar no GitHub Pages

1. O dono ativa em **Settings > Pages > Source: GitHub Actions**.
2. Crie `.github/workflows/pages.yml` com o conteúdo abaixo. Ele ainda não foi executado: acompanhe a primeira execução na aba Actions.

```yaml
name: Publicar na web
on:
  push:
    branches: [main]
  workflow_dispatch:
permissions:
  contents: read
  pages: write
  id-token: write
concurrency:
  group: pages
  cancel-in-progress: true
jobs:
  publicar:
    runs-on: ubuntu-latest
    timeout-minutes: 20
    environment:
      name: github-pages
      url: ${{ steps.site.outputs.page_url }}
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false
      - name: Instalar Godot 4.5.1 e modelos Web
        run: |
          base=https://github.com/godotengine/godot/releases/download/4.5.1-stable
          curl -fL --retry 3 -o godot.zip $base/Godot_v4.5.1-stable_linux.x86_64.zip
          curl -fL --retry 3 -o modelos.tpz $base/Godot_v4.5.1-stable_export_templates.tpz
          unzip -q godot.zip -d "$RUNNER_TEMP"
          destino=~/.local/share/godot/export_templates/4.5.1.stable
          mkdir -p "$destino"
          unzip -qj modelos.tpz 'templates/web_nothreads_*.zip' templates/version.txt -d "$destino"
      - name: Exportar
        run: |
          godot="$RUNNER_TEMP/Godot_v4.5.1-stable_linux.x86_64"
          mkdir -p web
          "$godot" --headless --path jogo-museu --import
          "$godot" --headless --path jogo-museu --export-release Web ../web/index.html
          test -s web/index.pck
      - uses: actions/upload-pages-artifact@v3
        with:
          path: web
      - id: site
        uses: actions/deploy-pages@v4
```

O endereço será `https://lugi967.github.io/nosso-museu/`. A integração automática de PRs usa o token do próprio GitHub, que não dispara outros workflows: depois de um PR integrado sozinho, rode **Publicar na web** pela aba Actions (**Run workflow**).

## Celular

Hoje o jogo só responde a teclado e controle. Para jogar no celular falta um direcional e um botão de ação na tela, por exemplo com `TouchScreenButton` ligado às ações `move_left`, `move_right`, `move_up`, `move_down` e `interact`, visível só quando `DisplayServer.is_touchscreen_available()`. Não foi feito nem testado.
