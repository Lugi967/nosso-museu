extends Node
## Sequencia unica sincronizada com a parada do carro, persistente entre mapas.

const Person = preload("res://scripts/character_sprite.gd")
const Car = preload("res://scripts/tortugo_car.gd")
const START := Car.PARKED+0.8
const DURATION := 15.0
var people: Array[Node2D] = []
var map_size := Vector2.ONE
var active := false

func setup(parent: Node2D) -> void:
	for index in range(2):
		var person := Person.new()
		person.who = "ela" if index == 1 else "ele"
		person.room = "tortugo"
		person.hide()
		parent.add_child(person)
		people.append(person)

func guest_state(time: float, index: int) -> Dictionary:
	var t := time-START
	var door := Vector2(0.546 if index == 0 else 0.626,0.79)
	var side := Vector2(0.533 if index == 0 else 0.634,0.79)
	var aisle := Vector2(side.x,0.685 if index == 0 else 0.715)
	var together := Vector2(0.505 if index == 0 else 0.535,0.65)
	var entrance := Vector2(together.x,0.49)
	var inside := Vector2(together.x,0.445)
	var at := door
	if t < 1.5:
		at = door.lerp(side,clampf(t/1.5,0,1))
	elif t < 5.0:
		at = side.lerp(aisle,(t-1.5)/3.5)
	elif t < 7.5:
		at = aisle.lerp(together,(t-5.0)/2.5)
	elif t < 13.0:
		at = together.lerp(entrance,(t-7.5)/5.5)
	else:
		at = entrance.lerp(inside,clampf((t-13.0)/2.0,0,1))
	var opacity := minf(clampf(t/0.5,0,1),clampf((DURATION-t)/1.2,0,1))
	return {"at":at,"visible":t>=0 and t<DURATION,"alpha":opacity,"up":t>=1.5,"walking":t>=0 and t<DURATION}

func set_room(id: String, size: Vector2, time: float) -> void:
	active = id == "tortugo"
	map_size = size
	update_people(time)

func update_people(time: float) -> void:
	for index in range(people.size()):
		var person = people[index]
		var state := guest_state(time,index)
		person.visible = active and state.visible
		person.position = state.at*map_size
		person.map_size = map_size
		person.walking = state.walking
		person.facing = Vector2.UP if state.up else Vector2.DOWN
		person.modulate.a = state.alpha
		person.queue_redraw()
