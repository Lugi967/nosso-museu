extends Node2D
## Visitantes e um casal de mãos dadas que percorre as duas salas em loop.

const LOOP_SECONDS := 46.0
const SEAT_ROWS := [0.397,0.471,0.545,0.619,0.693,0.779,0.866]
const COUPLE_SEATS := [Vector2(0.299,0.397),Vector2(0.3564,0.397)]
var room := ""
var map_size := Vector2.ONE
var elapsed := 0.0

func couple_state(time: float) -> Dictionary:
	var t := fposmod(time,LOOP_SECONDS)
	if t < 18.0:
		return {"room":"cinema_hall","at":Vector2(lerpf(0.10,0.81,t/18.0),0.69),"walking":true,"seated":false}
	if t < 20.0:
		return {"room":"cinema_hall","at":Vector2(0.81,lerpf(0.69,0.585,(t-18.0)/2.0)),"walking":true,"seated":false}
	if t < 21.0:
		return {"room":"","at":Vector2.ZERO,"walking":false,"seated":false}
	if t < 29.0:
		return {"room":"theater","at":Vector2(0.135,0.39).lerp(Vector2(0.23,0.41),(t-21.0)/8.0),"walking":true,"seated":false}
	if t < 44.0:
		return {"room":"theater","at":(COUPLE_SEATS[0]+COUPLE_SEATS[1])*0.5,"walking":false,"seated":true}
	return {"room":"","at":Vector2.ZERO,"walking":false,"seated":false}

func audience_positions() -> Array[Vector2]:
	var seats: Array[Vector2] = []
	for row in range(SEAT_ROWS.size()):
		for column in range(8):
			if row == 0 and column < 2:
				continue # Dois lugares vizinhos reservados para o casal.
			if (row*8+column)%5 < 3:
				seats.append(Vector2(0.299+0.0574*column,SEAT_ROWS[row]))
	return seats

func set_room(id: String, size: Vector2) -> void:
	room = id
	map_size = size
	visible = room in ["cinema_hall","theater"]
	set_process(visible)
	queue_redraw()

func _process(delta: float) -> void:
	elapsed = fposmod(elapsed+delta,LOOP_SECONDS)
	queue_redraw()

func _r(x: float,y: float,w: float,h: float,color: Color) -> void:
	draw_rect(Rect2(x,y,w,h),color)

func _person(skin: Color, hair: Color, shirt: Color, blonde: bool, beard: bool, walking: bool, seated: bool = false, striped: bool = false, black_outfit: bool = false) -> void:
	var step := sin(elapsed*13.0) if walking else 0.0
	_r(-6,-1,12,2,Color(0,0,0,0.22))
	var pants := Color("17171e") if black_outfit else Color("32374f")
	_r(-4,-6+step,3,5,pants)
	_r(1,-6-step,3,5,pants)
	_r(-4,-1+step,3,1,Color("302730"))
	_r(1,-1-step,3,1,Color("302730"))
	_r(-4,-12,8,6,shirt)
	if blonde:
		_r(-5,-18,10,9,hair.darkened(0.12))
		_r(-5,-7,10,2,shirt)
	_r(-4,-19,8,3,hair)
	_r(-5,-18,10,3,hair)
	_r(-4,-16,8,5,skin)
	_r(-3,-15,1,1,Color("448ed1") if blonde else Color("272532"))
	_r(2,-15,1,1,Color("448ed1") if blonde else Color("272532"))
	if beard:
		_r(-4,-13,2,2,hair)
		_r(2,-13,2,2,hair)
		_r(-3,-12,6,2,hair)
	else:
		_r(-1,-12,2,1,Color("b56571"))
	_r(-6,-11,2,4,skin)
	_r(4,-11,2,4,skin)
	if seated:
		_r(-4,-6,8,3,pants)
	if striped:
		# Vestido com listras horizontais pretas e brancas, inclusive na saia.
		_r(-4,-12,8,6,Color("eeeeed"))
		_r(-5,-6,10,3,Color("eeeeed"))
		for y in [-11,-8,-5]:
			_r(-4 if y < -6 else -5,y,8 if y < -6 else 10,1,Color("202026"))

func _popcorn(x: float) -> void:
	_r(x-3,-11,7,7,Color("fff0d9"))
	_r(x-3,-11,2,7,Color("dc3d42"))
	_r(x+1,-11,2,7,Color("dc3d42"))
	_r(x-4,-12,9,2,Color("fff4c2"))
	_r(x-3,-14,3,3,Color("ffe0a0"))
	_r(x+1,-15,3,4,Color("fff1be"))

func _soda(x: float) -> void:
	_r(x-2,-11,5,7,Color("ca353e"))
	_r(x-2,-9,5,2,Color("f4e6d4"))
	_r(x-3,-12,7,1,Color("e8e8e8"))
	_r(x+1,-17,1,5,Color("e8e8e8"))
	_r(x+1,-17,3,1,Color("e8e8e8"))

func _draw() -> void:
	var pixel := map_size.y*0.0033
	var visitors := [Vector2(0.20,0.745),Vector2(0.46,0.745),Vector2(0.63,0.745),Vector2(0.90,0.745)] if room == "cinema_hall" else audience_positions()
	var shirts := [Color("b773a1"),Color("6d9eaf"),Color("a7a16b"),Color("957dc4")]
	for i in range(visitors.size()):
		draw_set_transform(visitors[i]*map_size,0,Vector2.ONE*pixel)
		var hair: Color = [Color("55402e"),Color("25232c"),Color("cbaa63"),Color("975f3c")][i%4]
		_person(Color("e7b998") if i%2 == 0 else Color("af7959"),hair,shirts[i%4],i%4==2,i%5==1,false,room=="theater")
	var state := couple_state(elapsed)
	if state.room == room:
		var center: Vector2 = state.at*map_size
		var spacing: float = map_size.x*0.0287/pixel if state.seated else 10.0
		draw_set_transform(center+Vector2(-spacing,0)*pixel,0,Vector2.ONE*pixel)
		_person(Color("f4cfb7"),Color("201e27"),Color("17171e"),false,true,state.walking,state.seated,false,true)
		_popcorn(-7)
		draw_set_transform(center+Vector2(spacing,0)*pixel,0,Vector2.ONE*pixel)
		_person(Color("ffe2cf"),Color("f2cf6f"),Color("eeeeed"),true,false,state.walking,state.seated,true)
		_soda(7)
		draw_set_transform(center,0,Vector2.ONE*pixel)
		if not state.seated:
			# Mãos dadas; os lanches ficam nas mãos externas.
			_r(-6,-10,5,2,Color("f4cfb7"))
			_r(1,-10,5,2,Color("ffe2cf"))
			_r(-1,-10,3,3,Color("f6d5bf"))
	draw_set_transform(Vector2.ZERO)
