extends Node2D
## Público do cinema e um casal que percorre as duas salas em loop.

const PeopleScale = preload("res://scripts/people_scale.gd")
const Person = preload("res://scripts/character_sprite.gd")
const LOOP_SECONDS := 46.0
const SEAT_ROWS := [0.397,0.471,0.545,0.619,0.693,0.779,0.866]
const COUPLE_SEATS := [Vector2(0.299,0.397),Vector2(0.3564,0.397)]
const VISITORS := [Vector2(0.20,0.745),Vector2(0.46,0.745),Vector2(0.63,0.745),Vector2(0.90,0.72)]
const REACTIONS := ["laugh","surprised","happy","clap","love"]
var room := ""
var map_size := Vector2.ONE
var elapsed := 0.0
var couple: Array[Node2D] = []
var visitors: Array[Node2D] = []
var audience: Array[Node2D] = []

func _person(parent: Node2D, who: String) -> Node2D:
	var person := Person.new()
	person.who = who
	parent.add_child(person)
	person.hide()
	return person

func setup(parent: Node2D) -> void:
	for who in ["ele","ela"]:
		couple.append(_person(parent,who))
		couple[-1].snack = true
	for i in range(VISITORS.size()):
		visitors.append(_person(parent,"p%d" % (i*3)))
	for i in range(audience_positions().size()):
		audience.append(_person(parent,"p%d" % ((i*7+i/10)%10)))
		audience[-1].seated = true
		audience[-1].snack = i%3 == 0

func update_couple() -> void:
	var state := couple_state(elapsed)
	var before := couple_state(elapsed-0.05)
	for index in range(couple.size()):
		var person = couple[index]
		var side := -1.0 if index == 0 else 1.0
		person.visible = state.room == room
		person.walking = state.walking
		person.seated = state.seated
		if state.seated:
			person.position = COUPLE_SEATS[index]*map_size
			person.facing = Vector2.DOWN
		else:
			person.position = state.at*map_size+Vector2(side*person.height()*0.36,0)
			if before.room == state.room:
				person.facing = (state.at-before.at)*map_size
		person.queue_redraw()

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
	for i in range(visitors.size()):
		visitors[i].visible = room == "cinema_hall"
		visitors[i].position = VISITORS[i]*map_size
		visitors[i].facing = [Vector2.UP,Vector2.RIGHT,Vector2.LEFT,Vector2.DOWN][i]
	var seats := audience_positions()
	for i in range(audience.size()):
		audience[i].visible = room == "theater"
		audience[i].position = seats[i]*map_size
	update_couple()

func _process(delta: float) -> void:
	elapsed = fposmod(elapsed+delta,LOOP_SECONDS)
	update_couple()
	for person in visitors+audience:
		person.queue_redraw()
