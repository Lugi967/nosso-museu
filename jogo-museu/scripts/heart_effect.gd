extends Node2D
## Coracao em pixel art, sem depender de fontes de emoji do computador.

const PIXELS := [".rrr.rrr.","rrrrrrrrr","rrrrrrrrr","rrrrrrrrr",".rrrrrrr.","..rrrrr..","...rrr...","....r...."]
var progress := 0.0
var pixel_size := 4.0

func _draw() -> void:
	var pulse := 1.0+sin(progress*PI*6.0)*0.08
	draw_set_transform(Vector2(0,-progress*14.0),0,Vector2.ONE*pixel_size*pulse)
	for y in range(PIXELS.size()):
		for x in range(PIXELS[y].length()):
			if PIXELS[y].substr(x,1) == "r":
				draw_rect(Rect2(x-4.5,y-8,1,1),Color("ee4266"))
	draw_rect(Rect2(-2.5,-7,1,2),Color("ffb7ca"))
	draw_set_transform(Vector2.ZERO)
