extends Node2D
## Personagem em folha de sprites; position são os pés.
## Folha: células de 48x48, sapato até a linha 43, cerca de 32 px em pé.

const PeopleScale = preload("res://scripts/people_scale.gd")
const Ambience = preload("res://scripts/ambience.gd")
const CELL := Vector2(48,48)
const FEET := Vector2(24,44)
## Distância percorrida em um ciclo de dois passos, em alturas do corpo.
const STRIDE := 0.80
const ROWS := [
	"idle_down","idle_side","idle_up","walk_down","walk_side","walk_up","sit","sit_snack","snack_side",
	"happy","laugh","love","surprised","shy","sad","wink","kiss","clap"
]
const FRAMES := 8

@export var who := "ela"
var room := "forest"
var map_size := Vector2.ONE
var walking := false
var seated := false
var snack := false
var facing := Vector2.DOWN
var direction := "down"
var flipped := false
var emote := ""
var emote_from := 0.0
var emote_until := 0.0
var phase := 0.0
var last_position := Vector2.INF
var sheet: CanvasTexture

func _ready() -> void:
	sheet = CanvasTexture.new()
	sheet.diffuse_texture = load("res://assets/characters/%s.png" % who)
	sheet.normal_texture = load("res://assets/characters/relief/%s.png" % who)
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST

func height() -> float:
	return PeopleScale.PERSON

func _clock() -> float:
	return Time.get_ticks_msec()/1000.0

func show_emote(emote_name: String, seconds: float = 2.4) -> void:
	if emote != emote_name or _clock() > emote_until:
		emote_from = _clock()
	emote = emote_name
	emote_until = _clock()+seconds
	queue_redraw()

func _update_direction() -> void:
	# A margem evita alternar de vista a cada quadro nas diagonais.
	var margin := 1.3 if direction == "side" else 0.8
	if absf(facing.x)*margin > absf(facing.y):
		direction = "side"
		flipped = facing.x < 0
	elif facing.y != 0:
		direction = "up" if facing.y < 0 else "down"
		flipped = false

func _advance_phase() -> void:
	if last_position.is_finite():
		var distance := position.distance_to(last_position)
		if distance < height():
			phase = fposmod(phase+distance/(height()*STRIDE),1.0)
	last_position = position

func current_frame() -> Vector2i:
	var time := _clock()+float(get_index())*0.37
	if seated and direction != "up":
		return Vector2i(int(time*5.0)%FRAMES,ROWS.find("sit_snack" if snack and int(time*5.0/FRAMES)%3 == 0 else "sit"))
	if walking:
		return Vector2i(int(phase*FRAMES)%FRAMES,ROWS.find("snack_side" if snack and direction == "side" else "walk_"+direction))
	if _clock() < emote_until:
		return Vector2i(int((_clock()-emote_from)*10.0)%FRAMES,ROWS.find(emote))
	var beat := int(time*5.0)
	var frame := beat%FRAMES
	# O quadro 6 pisca; só uma em cada três respirações usa a piscada.
	if frame == 6 and (beat/FRAMES)%3 != 0:
		frame = 7
	return Vector2i(frame,ROWS.find("snack_side" if snack and direction == "side" and not seated else "idle_"+direction))

## A própria silhueta deitada no chão, para longe da luz mais próxima.
func _draw_shadow(mirror: float) -> void:
	var cast := Ambience.shadow_at(position)
	if cast.length() < 0.08:
		return
	var unit := PeopleScale.PIXEL
	var fall := cast.normalized()*Vector2(0.75,0.55)
	if absf(fall.y) < 0.16:
		fall.y = -0.16 if fall.y <= 0 else 0.16
	draw_set_transform_matrix(Transform2D(Vector2(unit*mirror,0),-fall*unit,Vector2.ZERO))
	draw_texture_rect_region(sheet,Rect2(-FEET,CELL),Rect2(Vector2(current_frame())*CELL,CELL),Color(0.05,0.03,0.12,0.12+0.26*cast.length()))

func _draw() -> void:
	_update_direction()
	_advance_phase()
	var unit := PeopleScale.PIXEL
	if not seated:
		draw_set_transform(Vector2.ZERO,0,Vector2(unit,unit*0.30))
		draw_circle(Vector2.ZERO,8,Color(0.05,0.03,0.08,0.30))
	var mirror := -1.0 if flipped and direction == "side" and not seated else 1.0
	if sheet and not seated:
		_draw_shadow(mirror)
	draw_set_transform(Vector2.ZERO,0,Vector2(unit*mirror,unit))
	if sheet:
		draw_texture_rect_region(sheet,Rect2(-FEET,CELL),Rect2(Vector2(current_frame())*CELL,CELL))
	draw_set_transform(Vector2.ZERO)
