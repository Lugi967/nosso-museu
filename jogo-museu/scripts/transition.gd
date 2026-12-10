extends CanvasLayer
## Troca de cenário contínua, sem tela preta: nas bordas, o lugar antigo desliza
## para fora enquanto o novo entra; nas portas, a câmera atravessa a passagem.

signal finished
const SLIDE_TIME := 0.85
const DOOR_TIME := 0.70
var picture := TextureRect.new()
var active := false
## Deslocamento do mundo novo na tela e aproximação extra da câmera.
var slide := Vector2.ZERO
var push := 1.0
var distance := Vector2.ZERO

func _ready() -> void:
	layer = 2
	picture.mouse_filter = Control.MOUSE_FILTER_IGNORE
	picture.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	add_child(picture)
	hide()

func _show_picture(image: Image) -> void:
	picture.texture = ImageTexture.create_from_image(image)
	picture.position = Vector2.ZERO
	picture.size = get_viewport().get_visible_rect().size
	picture.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	picture.scale = Vector2.ONE
	picture.modulate.a = 1.0
	active = true
	show()

func slide_from(image: Image, direction: Vector2) -> void:
	_show_picture(image)
	distance = picture.size*direction
	slide = distance
	var motion := create_tween().set_parallel().set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN_OUT)
	motion.tween_property(self,"slide",Vector2.ZERO,SLIDE_TIME)
	motion.chain().tween_callback(_finish)

## Chamado junto com a câmera, para os dois lugares andarem colados, sem fresta.
func follow_slide() -> void:
	if distance != Vector2.ZERO:
		picture.position = (slide-distance).round()

## door: posição da porta na tela; entering: avança pela porta ou volta dela.
func pass_door(image: Image, door: Vector2, entering: bool) -> void:
	_show_picture(image)
	picture.pivot_offset = door
	push = 1.0 if entering else 1.28
	var motion := create_tween().set_parallel().set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN_OUT)
	if entering:
		motion.tween_property(picture,"scale",Vector2.ONE*1.9,DOOR_TIME)
		motion.tween_property(self,"push",1.0,DOOR_TIME).from(1.12)
	else:
		motion.tween_property(self,"push",1.0,DOOR_TIME)
	motion.tween_property(picture,"modulate:a",0.0,DOOR_TIME*0.75)
	motion.chain().tween_callback(_finish)

func open_game() -> void:
	var black := Image.create(4,4,false,Image.FORMAT_RGB8)
	_show_picture(black)
	active = false
	push = 1.12
	var motion := create_tween().set_parallel().set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_OUT)
	motion.tween_property(picture,"modulate:a",0.0,1.3)
	motion.tween_property(self,"push",1.0,1.8)
	motion.chain().tween_callback(_finish)

func _finish() -> void:
	active = false
	slide = Vector2.ZERO
	distance = Vector2.ZERO
	push = 1.0
	hide()
	finished.emit()
