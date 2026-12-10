extends Node2D
## Hambúrgueres servidos sobre o tampo da mesa; position é o pé da mesa.

const PIXEL := preload("res://scripts/people_scale.gd").PIXEL
const LAYERS := [[-4,-4,8,3,"e0a03f"],[-3,-5,6,1,"f2c46a"],[-5,-1,10,1,"8fc96e"],[-4,0,8,2,"6a3426"],[-4,2,8,2,"d69b3e"]]
var burgers := false

func _draw() -> void:
	if not burgers:
		return
	draw_set_transform(Vector2.ZERO,0,Vector2.ONE*PIXEL)
	for side in [-11,11]:
		draw_rect(Rect2(side-7,-21,14,4),Color("fff8ea"))
		draw_rect(Rect2(side-6,-17,12,1),Color("b9bccb"))
		for layer: Array in LAYERS:
			draw_rect(Rect2(side+layer[0],-22+layer[1],layer[2],layer[3]),Color(layer[4]))
	draw_set_transform(Vector2.ZERO)
