# Nosso Museu 💛

Um presente de 3 anos de namoro: um passeio pelas nossas histórias, feito em **Godot 4.5.1**, com cenários, fotos, personagens e lembranças pessoais.

## Como está

![Passeio pelo museu](docs/visual/passeio.webp)

[Vídeo completo do passeio](docs/visual/passeio.mp4)

| | | |
| --- | --- | --- |
| ![Floresta](docs/visual/forest.jpg)<br>Floresta | ![Entrada do museu](docs/visual/hall.jpg)<br>Entrada do museu | ![Jardim](docs/visual/garden.jpg)<br>Jardim |
| ![Sala de jogos](docs/visual/gaming.jpg)<br>Sala de jogos | ![Biblioteca](docs/visual/library.jpg)<br>Biblioteca | ![Praça do laguinho](docs/visual/plaza.jpg)<br>Praça do laguinho |
| ![Cinema](docs/visual/cinema.jpg)<br>Cinema | ![Corredor do cinema](docs/visual/cinema_hall.jpg)<br>Corredor do cinema | ![Sala de exibição](docs/visual/theater.jpg)<br>Sala de exibição |
| ![Tortugo](docs/visual/tortugo.jpg)<br>Tortugo | ![Restaurante](docs/visual/restaurant.jpg)<br>Restaurante | ![A casa amarela](docs/visual/home.jpg)<br>A casa amarela |

## Jogar e editar

1. Instale o [Godot 4.5.1 Standard](https://godotengine.org/download/archive/4.5.1-stable/) (não precisa de .NET) e o [Git](https://git-scm.com/downloads).
2. Clone este repositório:
   ```sh
   git clone https://github.com/Lugi967/nosso-museu.git
   cd nosso-museu
   ```
3. Importe `jogo-museu/project.godot` no Godot e pressione **F5**.

No Windows, `JOGAR.bat` atualiza, prepara as imagens e abre o jogo, e `ABRIR-NO-GODOT.bat` abre o editor. Eles procuram o Godot em `ferramentas/godot/Godot_v4.5.1-stable_win64.exe` ou pelo comando `godot` no PATH. O executável do Godot não faz parte deste repositório.

**Controles:** WASD/setas para andar, Shift para correr, E/Enter para interagir, Esc para fechar mensagens, H para ajuda e F11 para tela cheia.

## Versão mais recente

A branch [`main`](https://github.com/Lugi967/nosso-museu/tree/main) é a versão mais recente integrada. No Windows, os dois atalhos acima tentam atualizar com `git pull --ff-only` antes de abrir. Você também pode executar `ATUALIZAR.bat` ou `git pull --ff-only origin main`.

Se houver alterações locais, commits divergentes ou falha de rede, o atualizador preserva seus arquivos, avisa que a atualização não foi concluída e permite abrir a cópia local. Ele nunca descarta alterações. Quem abre diretamente pelo Godot deve atualizar pelo Git antes de importar/rodar.

## Contribuir

Qualquer pessoa pode fazer um fork e abrir um PR. Veja [CONTRIBUTING.md](CONTRIBUTING.md). PRs prontos, sem conflitos e que passarem na validação Godot são integrados automaticamente, sem revisão humana obrigatória. Uma varredura a cada 15 minutos inicia as validações (o GitHub pode atrasar horários). Rascunhos e testes com erro não são integrados. Os testes não substituem uma avaliação visual das mudanças.

## Estrutura

- `jogo-museu/project.godot`: projeto importável.
- `jogo-museu/main.tscn`: cena inicial.
- `jogo-museu/scripts/`: lógica, personagens, movimentação e interações.
- `jogo-museu/assets/`: cenários, fotos e ícone.
- `jogo-museu/LEIA-ME.txt`: detalhes do roteiro e dos mapas.
- `arte/`: scripts Python que geram os cenários e personagens.
- `docs/GUIA-DO-PROJETO.md`: como a arte e o código funcionam, para continuar o jogo.
- `docs/PUBLICAR-NA-WEB.md`: como colocar o jogo no navegador.
- `.github/workflows/`: validação Godot e integração automática.

Os cenários são imagens de fundo com peças soltas ordenadas por profundidade, luz com relevo e regiões caminháveis definidas em código; não são TileMaps. As fotos e lembranças pessoais fazem parte do presente. Não há licença geral de reutilização das fotos ou dos demais assets.

## Validar

```sh
godot --headless --editor --path jogo-museu --import
godot --headless --path jogo-museu -- --smoke-test
```

O teste existente verifica mapas, movimento, portas, fotos e animações. O resultado esperado contém `SMOKE_TEST_OK` e código de saída zero.
