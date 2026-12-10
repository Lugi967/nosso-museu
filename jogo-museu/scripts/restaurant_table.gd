extends Node2D
## Recorte do tampo oculta corretamente o colo dos clientes sentados atras.

var texture: Texture2D
var source := Rect2()
var burgers := false

func _draw() -> void:
	if not texture:
		return
	draw_texture_rect_region(texture,Rect2(Vector2(-source.size.x/2,-source.size.y),source.size),source)
	if burgers:
		for offset in [-0.23,0.23]:
			var at := Vector2(source.size.x*offset,-source.size.y*0.38)
			draw_circle(at,12,Color("d8d7c8"))
			draw_rect(Rect2(at+Vector2(-8,-6),Vector2(16,5)),Color("d99b4c"))
			draw_rect(Rect2(at+Vector2(-8,-1),Vector2(16,3)),Color("6f9e3a"))
			draw_rect(Rect2(at+Vector2(-8,2),Vector2(16,3)),Color("63331e"))
			draw_rect(Rect2(at+Vector2(-8,5),Vector2(16,3)),Color("d99b4c"))
