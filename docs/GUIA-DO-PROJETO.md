# Guia do projeto

Para quem for continuar o jogo, pessoa ou agente (Codex, Claude etc.). Leia antes de mexer em cenário, personagem, luz ou publicação.

- Como o jogo está hoje: [vídeo do passeio](visual/passeio.mp4) e as 12 capturas em [`visual/`](visual/).
- Como colocar no navegador: [PUBLICAR-NA-WEB.md](PUBLICAR-NA-WEB.md).

## Regra principal: a arte vem de código

Os PNG de `jogo-museu/assets/maps/` e `jogo-museu/assets/characters/` são **gerados** pelos scripts Python de `arte/`. Não edite esses PNG à mão nem os troque por imagem de IA: a próxima geração apaga a mudança. Edite o script e gere de novo.

```sh
pip install pillow numpy
python arte/personagens/gente.py jogo-museu/assets/characters   # personagens
cd arte/cenarios
python exportar.py                                              # 12 cenários, peças, luzes e relevos
python ver_sala.py sala.png 3 home                              # confere uma sala sem abrir o jogo
```

Rode `exportar.py` também depois de mudar personagens: é ele que gera os relevos em `characters/relief/`. Sem mudança no código, a saída é idêntica à que está no repositório.

| Arquivo em `arte/` | O que desenha |
| --- | --- |
| `cenarios/salao.py` | Entrada do museu |
| `cenarios/dentro.py`, `jogos.py` | Jardim, biblioteca e sala de jogos |
| `cenarios/cine.py` | Fachada, corredor e sala do cinema |
| `cenarios/fora.py` | Floresta, praça, rua do Tortugo e casa |
| `cenarios/tortugo.py`, `passeio.py` | Restaurante e móveis |
| `cenarios/onix.py` | Carro preto (lado, curva e frente) |
| `cenarios/arte.py` | Paleta, contorno e peças comuns (árvore, porta, janela) |
| `cenarios/base.py` | Classe `Map`: fundo, peças soltas (`prop`) e luzes (`light`) |
| `cenarios/volume.py` | Sombreado e mapas de relevo (`_n.png`) |
| `personagens/desenhar.py` | O casal, quadro a quadro |
| `personagens/gente.py` | Família, equipe, público e o golden |

### Medidas

- 1 pixel da arte = 3 unidades no jogo (`PeopleScale.PIXEL`). Pessoas têm 32 pixels de altura.
- Nos scripts Python as posições são em pixels da arte. Em `game.gd` são frações do mapa, de 0 a 1.
- `m.prop(peça, x, y)` coloca algo que passa na frente ou atrás dos personagens; `y` é onde ele encosta no chão. `m.put(...)` pinta direto no fundo.
- `m.light(x, y, raio, cor, força)` cria a luz. Paredes claras estouram fácil: comece com força 0.4.

## Código do jogo

| Script | Função |
| --- | --- |
| `game.gd` | `maps`: áreas caminháveis, bloqueios, portas e textos de cada sala |
| `scenery.gd` | Lê `maps.json` e monta fundo, peças e relevo |
| `ambience.gd` | `MOODS`: tom, luz do céu e efeitos de cada sala |
| `foreground.gd` | Objetos desfocados perto da câmera |
| `transition.gd` | Passagem entre as salas |
| `character_sprite.gd` | Animação e reações de todos os personagens |

Cuidados:

- `arte/cenarios/base.py` lê as áreas caminháveis direto de `game.gd`. Mudou `maps`? Mantenha o formato e rode `exportar.py`.
- Moveu porta, móvel ou parede no desenho? Ajuste `areas`, `blocked` e `actions` da sala em `game.gd`.
- Em uma porta lateral, `"push"` diz para que lado andar para entrar. A tecla E sempre funciona.
- `STOP` e `GATE` em `home_arrival.gd` precisam bater com o portão desenhado em `fora.py`.

## O que foi combinado para o visual

- Estilo chibi fofo em pixel art, com poucos detalhes por personagem.
- Ela: cabelo loiro longo, óculos redondos dourados e finos. Ele: roupa toda preta com jeans, óculos discretos e barba.
- Entrada do museu fiel à sala original: tapete vermelho em cruz, forno, livros e portas laterais.
- Sala de jogos só com Xbox e PC. Nada de PlayStation.
- Tortugo por dentro é feio e sujo de propósito.
- O carro é um Onix hatch preto, sem nome escrito.
- Cartaz da Capitã Marvel no cinema; fotos nas molduras sem faixas pretas.
- A casa segue a fachada real. **Não escreva o número da casa nem o endereço**: o repositório é público.

## Conferir antes do PR

```sh
godot --headless --editor --path jogo-museu --import
godot --headless --path jogo-museu -- --smoke-test
godot --path jogo-museu -- --capture --room=home --home-time=15
```

O último comando grava `jogo-museu/preview-home.png` (ignorado pelo Git) e fecha. Salas: `forest`, `plaza`, `cinema`, `cinema_hall`, `theater`, `hall`, `garden`, `library`, `gaming`, `tortugo`, `restaurant`, `home`. Para ver as cenas em andamento: `--car-time=16` no Tortugo, `--couple-time=35` no cinema, `--restaurant-time=8 --arrival-time=20` no restaurante.

Se o visual mudou, atualize a captura correspondente em `docs/visual/`.
