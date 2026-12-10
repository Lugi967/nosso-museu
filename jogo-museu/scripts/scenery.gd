extends Node2D
## Cenário desenhado em código: o chão, as peças soltas (árvores, postes, móveis)
## que ordenam com quem anda, e os dados de luz de cada lugar.

const PeopleScale = preload("res://scripts/people_scale.gd")
const FOLDER := "res://assets/maps/"
const WIND := preload("res://assets/wind.gdshader")
## Peças menores que isso (em pixels de arte) nunca escondem uma pessoa.
const HIDES := Vector2(26,30)

static var data := {}
var atlas := _relief("props")
var ground := Sprite2D.new()
var pieces: Array[Sprite2D] = []
var map_size := Vector2.ONE

## Desenho mais o mapa de relevo, para as luzes do jogo modelarem o volume.
static func _relief(file: String) -> CanvasTexture:
	var texture := CanvasTexture.new()
	texture.diffuse_texture = load(FOLDER+file+".png")
	texture.normal_texture = load(FOLDER+file+"_n.png")
	return texture

static func info(room: String) -> Dictionary:
	if data.is_empty():
		data = JSON.parse_string(FileAccess.get_file_as_string(FOLDER+"maps.json"))
	return data[room]

static func size_of(room: String) -> Vector2:
	var size: Array = info(room).size
	return Vector2(size[0],size[1])*PeopleScale.PIXEL

func _ready() -> void:
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	ground.centered = false
	ground.scale = Vector2.ONE*PeopleScale.PIXEL
	add_child(ground)

## As peças entram em "actors", junto das pessoas, para uma passar atrás da outra.
func set_room(room: String, actors: Node2D) -> void:
	for piece in pieces:
		piece.free()
	pieces.clear()
	ground.texture = _relief(room)
	map_size = size_of(room)
	for prop: Array in info(room).props:
		var region: Array = data.regions[prop[0]]
		var size := Vector2(region[2],region[3])
		var piece := Sprite2D.new()
		piece.texture = atlas
		piece.region_enabled = true
		piece.region_rect = Rect2(region[0],region[1],size.x,size.y)
		piece.centered = false
		piece.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		piece.scale = Vector2.ONE*PeopleScale.PIXEL
		piece.position = Vector2(prop[1],prop[3])*PeopleScale.PIXEL
		piece.offset = Vector2(-roundf(size.x/2.0),prop[2]-prop[3]-size.y)
		if prop[4] == 1:
			var wind := ShaderMaterial.new()
			wind.shader = WIND
			wind.set_shader_parameter("top",float(region[1]))
			wind.set_shader_parameter("tall",size.y)
			wind.set_shader_parameter("phase",fposmod(prop[1]*0.037,TAU))
			piece.material = wind
		actors.add_child(piece)
		pieces.append(piece)

## Copas e móveis altos ficam translúcidos quando cobrem a protagonista.
func reveal(feet: Vector2, delta: float) -> void:
	var body := Rect2(feet-Vector2(24,80),Vector2(48,70))
	for piece in pieces:
		var size := piece.region_rect.size
		if size.x < HIDES.x or size.y < HIDES.y:
			continue
		var covers := piece.position.y > feet.y and Rect2(piece.position+piece.offset*piece.scale,size*piece.scale).grow(-12).intersects(body)
		piece.modulate.a = move_toward(piece.modulate.a,0.45 if covers else 1.0,delta*4.0)
