extends Node

const Actor = preload("res://scripts/restaurant_actor.gd")
const Table = preload("res://scripts/restaurant_table.gd")
const Guests = preload("res://scripts/tortugo_guests.gd")
const ARRIVAL := Guests.START+Guests.DURATION
const COUPLE_SEATS := [Vector2(0.223,0.424),Vector2(0.282,0.525)]
const TABLE_RECTS := [Rect2(310,383,145,92),Rect2(211,612,146,91),Rect2(1340,612,147,92)]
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
var counter: Node2D

func _actor(parent: Node2D, role: String) -> Node2D:
	var person := Actor.new()
	person.role = role
	parent.add_child(person)
	person.set_process(false)
	person.hide()
	actors.append(person)
	return person

func setup(parent: Node2D) -> void:
	chef = _actor(parent,"chef")
	chef.shirt_color = Color("eeeeed")
	chef.facing = Vector2.UP
	attendant = _actor(parent,"attendant")
	attendant.hair_color = Color("b53d31")
	attendant.shirt_color = Color("784f88")
	waiter = _actor(parent,"waiter")
	waiter.shirt_color = Color("eeeae2")
	for index in range(CUSTOMER_SEATS.size()):
		var person = _actor(parent,"customer")
		person.seated = true
		person.shirt_color = [Color("bb768e"),Color("758e59"),Color("7c6ca4"),Color("b38a51"),Color("5e9b9e")][index]
		person.skin_color = Color("bc8566") if index%2 == 0 else Color("f4cfb7")
		person.facing = Vector2.UP if index in [1,4] else (Vector2.RIGHT if index == 2 else Vector2.DOWN)
		customers.append(person)
	for index in range(2):
		var person = _actor(parent,"couple")
		person.blonde = index == 1
		person.bearded = index == 0
		person.hair_color = Color("f2cf6f") if index == 1 else Color("201e27")
		person.shirt_color = Color("eeeeed") if index == 1 else Color("17171e")
		couple.append(person)
	for rect: Rect2 in TABLE_RECTS:
		var table := Table.new()
		table.texture = load("res://assets/restaurant.png")
		table.source = rect
		parent.add_child(table)
		table.hide()
		tables.append(table)
	counter = Table.new()
	counter.texture = load("res://assets/restaurant.png")
	counter.source = Rect2(1040,389,570,115)
	parent.add_child(counter)
	counter.hide()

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
	for person in actors:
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
		person.elapsed = elapsed
	for index in range(tables.size()):
		var table = tables[index]
		table.visible = active
		table.position = Vector2(table.source.get_center().x,table.source.end.y)
	counter.visible = active
	counter.position = Vector2(counter.source.get_center().x,counter.source.end.y)
	if not active:
		return
	chef.position = Vector2(0.75,0.37)*map_size
	attendant.position = Vector2(0.71,0.425)*map_size
	for index in range(customers.size()):
		customers[index].position = CUSTOMER_SEATS[index]*map_size
	for index in range(couple.size()):
		var state := couple_state(couple_elapsed,index)
		var person = couple[index]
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
	waiter.carrying = true
	var delivering := fposmod(elapsed,3.0) >= 1.0
	if state.index == 2 and couple_elapsed >= 11 and delivering:
		tables[0].burgers = true
	if state.index == 5 and delivering:
		tables[1].burgers = true
	if state.index == 9 and delivering:
		tables[2].burgers = true
	if state.index in [2,5,9]:
		waiter.carrying = not delivering or (state.index == 2 and couple_elapsed < 11)
	for person in actors:
		person.queue_redraw()
	for table in tables:
		table.queue_redraw()
