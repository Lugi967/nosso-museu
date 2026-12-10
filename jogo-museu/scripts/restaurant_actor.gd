extends "res://scripts/cinema_people.gd"
## Equipe e clientes em pixel art na mesma escala dos outros personagens.

var role := "customer"
var blonde := false
var bearded := false
var seated := false
var walking := false
var facing := Vector2.DOWN
var shirt_color := Color("698ca7")
var hair_color := Color("493126")
var skin_color := Color("f4cfb7")
var carrying := false

func _process(_delta: float) -> void:
	pass

func _draw() -> void:
	var pixel := map_size.y*0.0033
	var wide := 1.3 if role == "attendant" else 1.0
	draw_set_transform(Vector2.ZERO,0,Vector2(pixel*wide,pixel))
	_person(skin_color,hair_color,shirt_color,blonde,bearded,walking,seated,blonde,bearded)
	if facing.y < -0.4:
		_r(-5,-18,10,7 if blonde else 5,hair_color)
		if blonde:
			_r(-4,-12,8,4,hair_color)
	elif absf(facing.x) > 0.4:
		# Perfil ao conversar com a pessoa do outro lado da mesa.
		_r(-4 if facing.x > 0 else 1,-16,3,4,hair_color)
		_r(3 if facing.x > 0 else -4,-15,1,1,Color("20202a"))
	if role == "chef":
		_r(-4,-12,8,7,Color("eeeeed"))
		_r(-3,-8,6,1,Color("b9b9c0"))
		_r(-5,-21,10,3,Color("eeeeed"))
		_r(-4,-24,8,4,Color("faf9ee"))
		# Braco e espatula se movem sobre a chapa, de costas.
		var arm := sin(elapsed*3.0)*1.5
		_r(4,-13+arm,2,4,skin_color)
		_r(5,-17+arm,1,5,Color("b4bdc0"))
		_r(4,-19+arm,3,3,Color("dae1de"))
	elif role == "attendant":
		_r(-5,-18,10,3,Color("ad3c31"))
		_r(-6,-17,2,9,Color("9c3028"))
		_r(4,-17,2,9,Color("b94232"))
		# Dois aros e ponte dos oculos.
		draw_rect(Rect2(-4,-15,3,3),Color("211b29"),false,1)
		draw_rect(Rect2(1,-15,3,3),Color("211b29"),false,1)
		_r(-1,-14,2,1,Color("211b29"))
		_r(-4,-8,8,4,Color("43364b"))
	elif role == "waiter":
		_r(-3,-12,6,6,Color("25242d"))
		_r(-1,-12,2,2,Color("f3f1e9"))
		if carrying:
			_r(4,-10,7,1,Color("a8b1b4"))
			_r(6,-13,4,2,Color("dba052"))
			_r(6,-11,4,1,Color("5e351e"))
			_r(6,-12,4,1,Color("74a74e"))
	draw_set_transform(Vector2.ZERO)
