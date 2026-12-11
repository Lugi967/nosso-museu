extends Node2D
## Elementos em pixel art sobre o lago; trajetorias limitadas à água.

const DUCK_ROUTES := [
	[Vector2(0.25,0.64),Vector2(0.025,0.04),0.0,0.29],
	[Vector2(0.34,0.83),Vector2(0.03,0.03),2.0,0.24],
	[Vector2(0.68,0.65),Vector2(0.035,0.035),1.0,0.27],
	[Vector2(0.75,0.83),Vector2(0.025,0.025),3.4,0.22],
	[Vector2(0.35,0.56),Vector2(0.025,0.025),0.7,0.25],
	[Vector2(0.36,0.71),Vector2(0.025,0.03),2.8,0.21],
	[Vector2(0.67,0.51),Vector2(0.025,0.025),4.1,0.26],
	[Vector2(0.76,0.70),Vector2(0.025,0.025),5.2,0.23]
]
const DUCK := [
	"..........www...",
	".........wwkwooo",
	".........wwww...",
	".........www....",
	"..w.....wwww....",
	"..wwwwwwwwww....",
	"...wwwwccwww....",
	"....wwwwwww.....",
	".....ccccc......"
]
var map_size := Vector2.ONE
var elapsed := 0.0

func duck_position(index: int, time: float) -> Vector2:
	var route: Array = DUCK_ROUTES[index]
	var angle: float = time*route[3]+route[2]
	return (route[0]+Vector2(cos(angle)*route[1].x,sin(angle)*route[1].y))*map_size

func _process(delta: float) -> void:
	elapsed += delta
	queue_redraw()

func _rect(x: float,y: float,w: float,h: float,color: String) -> void:
	draw_rect(Rect2(x,y,w,h),Color(color))

func _draw() -> void:
	var pixel := preload("res://scripts/people_scale.gd").PIXEL
	for i in range(DUCK_ROUTES.size()):
		var center := duck_position(i,elapsed)
		var next := duck_position(i,elapsed+0.1)
		var flip := -1.0 if next.x < center.x else 1.0
		draw_set_transform(center,0,Vector2(pixel*flip,pixel))
		var wave := sin(elapsed*2.4+i)*1.0
		_rect(-6,2,12,1,"7cd8d7")
		_rect(-9+wave,4,7,1,"99e8df")
		_rect(3-wave,4,6,1,"4aafc0")
		for y in range(DUCK.size()):
			for x in range(DUCK[y].length()):
				var key: String = DUCK[y].substr(x,1)
				var color: String = {"w":"fff5dd","c":"ddd6c2","k":"202a35","o":"f5a442"}.get(key,"")
				if not color.is_empty():
					_rect(x-8,y-7,1,1,color)
	draw_set_transform(Vector2.ZERO)

