extends Node

const Person = preload("res://scripts/character_sprite.gd")
const Table = preload("res://scripts/restaurant_table.gd")
const Scenery = preload("res://scripts/scenery.gd")
const Guests = preload("res://scripts/tortugo_guests.gd")
const ARRIVAL := Guests.START+Guests.DURATION
const COUPLE_SEATS := [Vector2(0.223,0.424),Vector2(0.282,0.525)]
const CUSTOMER_SEATS := [Vector2(0.165,0.666),Vector2(0.165,0.846),Vector2(0.105,0.77),Vector2(0.823,0.666),Vector2(0.823,0.846)]
const WAITER_ROUTE := [Vector2(0.70,0.60),Vector2(0.45,0.60),Vector2(0.325,0.52),Vector2(0.325,0.52),Vector2(0.325,0.65),Vector2(0.28,0.79),Vector2(0.28,0.79),Vector2(0.28,0.875),Vector2(0.72,0.875),Vector2(0.72,0.76),Vector2(0.72,0.76),Vector2(0.72,0.62),Vector2(0.70,0.60)]
var map_size := Vector2.ONE
var active := false
var elapsed := 0.0
var couple_elapsed := -1.0
var actors: Array[Node2D] = []
var customers: Array[Node2D] = []
var couple: Array[Node2D] = []
var tables: Array[Node2D] = []
var chef: Node2D
var attendant: Node2D
var waiter: Node2D

func _actor(parent: Node2D, who: String) -> Node2D:
	var person := Person.new()
	person.who = who
	person.room = "restaurant"
	parent.add_child(person)
	person.hide()
	actors.append(person)
	return person

func setup(parent: Node2D) -> void:
	chef = _actor(parent,"cozinheiro")
	chef.facing = Vector2.UP
	attendant = _actor(parent,"atendente")
	waiter = _actor(parent,"garcom")
	for index in range(CUSTOMER_SEATS.size()):
		var person = _actor(parent,"p%d" % [0,1,4,7,6][index])
		person.seated = true
		person.facing = Vector2.UP if index in [1,4] else Vector2.DOWN
		customers.append(person)
	for who in ["ele","ela"]:
		var person := _actor(parent,who)
		actors.erase(person)
		couple.append(person)
	for at: Array in Scenery.info("restaurant").extra.tables:
		var table := Table.new()
		# Logo à frente do tampo, que é uma peça do cenário.
		table.position = Vector2(at[0],at[1]+0.5)*Person.PeopleScale.PIXEL
		parent.add_child(table)
		table.hide()
		tables.append(table)

func set_room(id: String, size: Vector2) -> void:
	active = id == "restaurant"
	if active:
		map_size = size
	update_scene()

func couple_state(time: float, index: int) -> Dictionary:
	var t := maxf(time,0)
	var start := Vector2(0.49+index*0.025,0.94)
	var middle := Vector2(0.43+index*0.025,0.81)
	var staging := Vector2(0.325+index*0.025,0.65)
	var approach := Vector2(0.223,0.355) if index == 0 else Vector2(0.325,0.525)
	var at := start
	if t < 3:
		at = start.lerp(middle,t/3)
	elif t < 6:
		at = middle.lerp(staging,(t-3)/3)
	elif index == 0 and t < 8:
		at = staging.lerp(Vector2(0.325,0.355),(t-6)/2)
	elif index == 0 and t < 9:
		at = Vector2(0.325,0.355).lerp(approach,t-8)
	elif t < 9:
		at = staging.lerp(approach,(t-6)/3)
	else:
		at = approach.lerp(COUPLE_SEATS[index],clampf((t-9)/2,0,1))
	return {"at":at,"visible":time>=0,"seated":time>=11,"walking":time>=0 and time<11,"seating":time>=9}

func waiter_state(time: float) -> Dictionary:
	var phase := fposmod(time,36.0)/3.0
	var index := mini(int(phase),WAITER_ROUTE.size()-2)
	var start: Vector2 = WAITER_ROUTE[index]
	var finish: Vector2 = WAITER_ROUTE[index+1]
	return {"at":start.lerp(finish,phase-index),"walking":not start.is_equal_approx(finish),"direction":finish-start,"index":index}

func blocks_point(point: Vector2) -> bool:
	if not active:
		return false
	for person in actors+couple:
		if person.visible and person.position.distance_to(point) < map_size.y*0.02:
			return true
	return false

func advance(delta: float, car_time: float, pedestrian: Vector2) -> void:
	if not active:
		return
	if (waiter_state(elapsed+delta).at*map_size).distance_to(pedestrian) >= map_size.y*0.03:
		elapsed += delta
	if car_time >= ARRIVAL:
		var next := maxf(couple_elapsed,0)+delta
		var clear := true
		for index in range(2):
			if (couple_state(next,index).at*map_size).distance_to(pedestrian) < map_size.y*0.03:
				clear = false
		if clear:
			couple_elapsed = next
	update_scene()

func update_scene() -> void:
	for person in actors:
		person.visible = active
		person.map_size = map_size
	for index in range(tables.size()):
		var table = tables[index]
		table.visible = active
	if not active:
		for person in couple:
			person.hide()
		return
	chef.position = Vector2(0.75,0.37)*map_size
	attendant.position = Vector2(0.71,0.425)*map_size
	for index in range(customers.size()):
		customers[index].position = CUSTOMER_SEATS[index]*map_size
	for index in range(couple.size()):
		var state := couple_state(couple_elapsed,index)
		var person = couple[index]
		person.map_size = map_size
		person.visible = state.visible
		person.position = state.at*map_size
		person.seated = state.seated
		person.walking = state.walking
		person.facing = (Vector2.DOWN if index == 0 else Vector2.LEFT) if state.seated else Vector2.UP
		person.queue_redraw()
	var state := waiter_state(elapsed)
	waiter.position = state.at*map_size
	waiter.walking = state.walking
	waiter.facing = state.direction.normalized()
	waiter.snack = true
	var delivering := fposmod(elapsed,3.0) >= 1.0
	if state.index == 2 and couple_elapsed >= 11 and delivering:
		tables[0].burgers = true
	if state.index == 5 and delivering:
		tables[1].burgers = true
	if state.index == 9 and delivering:
		tables[2].burgers = true
	if state.index in [2,5,9]:
		waiter.snack = not delivering or (state.index == 2 and couple_elapsed < 11)
	for person in actors:
		person.queue_redraw()
	for table in tables:
		table.queue_redraw()
