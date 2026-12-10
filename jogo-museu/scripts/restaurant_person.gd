extends "res://scripts/cinema_people.gd"
## Mesmo casal do cinema, sem lanches e com costas visiveis ao entrar.

var blonde := false
var walking := false
var facing_up := false

func _process(_delta: float) -> void:
	pass

func _draw() -> void:
	var pixel := map_size.y*0.0033
	draw_set_transform(Vector2.ZERO,0,Vector2.ONE*pixel)
	var skin := Color("ffe2cf") if blonde else Color("f4cfb7")
	var hair := Color("f2cf6f") if blonde else Color("201e27")
	_person(skin,hair,Color("eeeeed") if blonde else Color("17171e"),blonde,not blonde,walking,false,blonde,not blonde)
	if facing_up:
		_r(-5,-18,10,7 if blonde else 5,hair)
		if blonde:
			_r(-4,-12,8,4,hair)
			_r(1,-17,2,7,Color("ffe595"))
	draw_set_transform(Vector2.ZERO)
