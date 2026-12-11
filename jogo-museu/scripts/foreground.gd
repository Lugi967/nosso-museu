extends Node2D
## O próprio ambiente passando perto da câmera: árvores, postes e vasos fora de
## foco na beira de baixo da tela, mais rápidos que o chão conforme ela anda.

const Scenery = preload("res://scripts/scenery.gd")
const PARALLAX := 1.55
const SPREAD := 1.35
const SINK := 0.22
## Parte da peça que fica abaixo da borda da tela.
const BURIED := 0.25

var texture: Texture2D = preload("res://assets/maps/near.png")
var items := []
var map_size := Vector2.ONE

func set_room(id: String, size: Vector2, tint: Color) -> void:
	map_size = size
	modulate = tint.lerp(Color.WHITE,0.25)
	items.clear()
	for near: Array in Scenery.info(id).near:
		var region: Array = Scenery.data.near_regions[near[0]]
		items.append({"region":Rect2(region[0],region[1],region[2],region[3]),"x":near[1],"rise":near[2],"alpha":1.0,"rect":Rect2()})
	queue_redraw()

func update_view(delta: float, camera: Vector2, zoom: float, feet: Vector2, slide: Vector2) -> void:
	var screen := get_viewport_rect().size
	var sunk := maxf(map_size.y-screen.y/zoom/2.0-camera.y,0)*zoom*SINK
	var body := Rect2(feet-Vector2(22,96)*zoom,Vector2(44,96)*zoom)
	for item: Dictionary in items:
		var tall: float = item.rise*screen.y*(1.0+BURIED)
		var wide: float = tall*item.region.size.x/item.region.size.y
		var x: float = screen.x/2.0+((item.x-0.5)*map_size.x*SPREAD-(camera.x-map_size.x/2.0)*PARALLAX)*zoom
		item.rect = Rect2(x-wide/2.0+slide.x*PARALLAX,screen.y-tall*(1.0-BURIED)+sunk,wide,tall)
		item.alpha = move_toward(item.alpha,0.22 if item.rect.grow(-tall*0.08).intersects(body) else 1.0,delta*3.5)
	queue_redraw()

func _draw() -> void:
	for item: Dictionary in items:
		draw_texture_rect_region(texture,item.rect,item.region,Color(1,1,1,item.alpha))
