extends Node2D
## Golden correndo na praça. Folha de células 40x32: linha 0 corre, linha 1 senta.

const PIXEL := preload("res://scripts/people_scale.gd").PIXEL
const CELL := Vector2(40,32)
var sheet: Texture2D = preload("res://assets/characters/golden.png")
var flipped := false

func _ready() -> void:
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST

func _process(_delta: float) -> void:
	queue_redraw()

func _draw() -> void:
	draw_set_transform(Vector2.ZERO,0,Vector2(PIXEL,PIXEL*0.28))
	draw_circle(Vector2.ZERO,12,Color(0.05,0.03,0.08,0.34))
	draw_set_transform(Vector2.ZERO,0,Vector2(-PIXEL if flipped else PIXEL,PIXEL))
	var frame := int(Time.get_ticks_msec()/70.0)%8
	draw_texture_rect_region(sheet,Rect2(Vector2(-20,-30),CELL),Rect2(Vector2(frame,0)*CELL,CELL))
	draw_set_transform(Vector2.ZERO)
