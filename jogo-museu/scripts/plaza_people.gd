extends Node2D
## A família na praça: cada pessoa tem sua fala, seu jeito e reage à protagonista.

const PeopleScale = preload("res://scripts/people_scale.gd")
const Person = preload("res://scripts/character_sprite.gd")
const Dog = preload("res://scripts/dog.gd")
const SPEECH := "BATI COM A CABEÇA NA PAREDE!"
const POSITIONS := [Vector2(0.70,0.305),Vector2(0.78,0.315),Vector2(0.745,0.395)]
const WALKER_SPEECH := "AQUI E SO BUXUDA..."
const TABLE_POSITION := Vector2(0.742,0.35)
const TABLE_COLLISION := Rect2(0.696,0.329,0.092,0.052)
const DOG_PERIOD := 5.0
const DOG_START := Vector2(0.66,0.64)
const DOG_END := Vector2(0.80,0.67)
const BLONDE_POSITION := Vector2(0.71,0.79)
const BLONDE_SPEECH := "YOHANNA VEM CUIDAR DE TUA FILHA VISSE"
const FAN_POSITION := Vector2(0.16,0.49)
const FAN_SPEECH := "URIKKKKKK"
const WALK_ROUTE := [
	Vector2(0.65,0.53),Vector2(0.65,0.40),Vector2(0.60,0.32),Vector2(0.54,0.28),
	Vector2(0.44,0.285),Vector2(0.35,0.28),Vector2(0.28,0.31),Vector2(0.24,0.39),
	Vector2(0.22,0.47),Vector2(0.23,0.56),Vector2(0.28,0.64),Vector2(0.32,0.73),
	Vector2(0.40,0.77),Vector2(0.51,0.77),Vector2(0.59,0.70),Vector2(0.64,0.61)
]
## Tempo do revezamento de falas e distância em que alguém nota a visitante.
const TURN := 4.5
const NOTICE := 190.0

var map_size := Vector2.ONE
var elapsed := 0.0
var visitor := Vector2.INF
var speech_label: Label
var walker_label: Label
var blonde_label: Label
var fan_label: Label
var people := {}
var talkers := []
var dog: Node2D

func setup(parent: Node2D) -> void:
	for who in ["vinho","careca","grisalho","lilas","vasco","bengala"]:
		var person := Person.new()
		person.who = who
		person.room = "plaza"
		parent.add_child(person)
		people[who] = person
	people.grisalho.facing = Vector2.UP
	people.bengala.walking = true
	dog = Dog.new()
	parent.add_child(dog)
	speech_label = _talker("vinho",SPEECH,"laugh",118)
	blonde_label = _talker("lilas",BLONDE_SPEECH,"surprised",150)
	fan_label = _talker("vasco",FAN_SPEECH,"laugh",0)
	walker_label = _talker("bengala",WALKER_SPEECH,"",0)

func _talker(who: String, text: String, reaction: String, width: float) -> Label:
	var bubble := PanelContainer.new()
	var style := StyleBoxFlat.new()
	style.bg_color = Color("fff8ea")
	style.border_color = Color("33283f")
	style.set_border_width_all(3)
	style.set_corner_radius_all(6)
	style.anti_aliasing = false
	style.content_margin_left = 9
	style.content_margin_right = 9
	style.content_margin_top = 4
	style.content_margin_bottom = 5
	bubble.add_theme_stylebox_override("panel",style)
	bubble.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(bubble)
	var label := Label.new()
	label.text = text
	label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	if width > 0:
		label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		label.custom_minimum_size = Vector2(width,0)
	label.add_theme_font_size_override("font_size",12)
	label.add_theme_color_override("font_color",Color("33283f"))
	bubble.add_child(label)
	talkers.append({"who":who,"bubble":bubble,"reaction":reaction,"shown":0.0})
	return label

func set_room(id: String, size: Vector2) -> void:
	visible = id == "plaza"
	set_process(visible)
	for who in people:
		people[who].visible = visible
	dog.visible = visible
	if visible:
		map_size = size
		people.vinho.position = POSITIONS[0]*map_size
		people.careca.position = POSITIONS[1]*map_size
		people.grisalho.position = POSITIONS[2]*map_size
		people.lilas.position = BLONDE_POSITION*map_size
		people.vasco.position = FAN_POSITION*map_size
		_update(0.0)

func route_length() -> float:
	var length := 0.0
	for i in range(WALK_ROUTE.size()):
		length += (WALK_ROUTE[i]*map_size).distance_to(WALK_ROUTE[(i+1)%WALK_ROUTE.size()]*map_size)
	return length

func walker_position(time: float) -> Vector2:
	var remaining := fposmod(time*map_size.y*0.035,route_length())
	for i in range(WALK_ROUTE.size()):
		var start: Vector2 = WALK_ROUTE[i]*map_size
		var end: Vector2 = WALK_ROUTE[(i+1)%WALK_ROUTE.size()]*map_size
		var length := start.distance_to(end)
		if remaining <= length:
			return start.lerp(end,remaining/length)
		remaining -= length
	return WALK_ROUTE[0]*map_size

func dog_position(time: float) -> Vector2:
	var phase := fposmod(time,DOG_PERIOD)/DOG_PERIOD
	var progress := phase*2.0 if phase < 0.5 else (1.0-phase)*2.0
	return DOG_START.lerp(DOG_END,progress)*map_size

func _process(delta: float) -> void:
	elapsed += delta
	_update(delta)

func _update(delta: float) -> void:
	var walker = people.bengala
	walker.position = walker_position(elapsed)
	walker.facing = walker_position(elapsed+0.2)-walker.position
	dog.position = dog_position(elapsed)
	dog.flipped = fposmod(elapsed,DOG_PERIOD) > DOG_PERIOD/2.0
	for who in ["vinho","careca","lilas","vasco"]:
		var person = people[who]
		var offset: Vector2 = visitor-person.position
		person.facing = offset if offset.length() < NOTICE else Vector2.DOWN
	# Um de cada vez conta a sua; quem está perto da visitante também fala.
	var turn := int(elapsed/TURN)%talkers.size()
	for i in range(talkers.size()):
		var talker: Dictionary = talkers[i]
		var person = people[talker.who]
		var near: bool = person.position.distance_to(visitor) < NOTICE
		var speaking := turn == i or near
		talker.shown = move_toward(talker.shown,1.0 if speaking else 0.0,delta*5.0)
		if speaking and talker.reaction != "" and talker.shown > 0.5 and fposmod(elapsed,2.4) < 1.5:
			person.show_emote(talker.reaction,0.1)
		var bubble: PanelContainer = talker.bubble
		bubble.reset_size()
		bubble.modulate.a = talker.shown
		var lift: float = 112.0+6.0*talker.shown
		bubble.position = (person.position-Vector2(bubble.size.x/2.0,lift+bubble.size.y)).round()
	if fposmod(elapsed,9.0) < 1.6:
		people.careca.show_emote("laugh",0.1)
	for who in people:
		people[who].queue_redraw()
	queue_redraw()

func _draw() -> void:
	# Ponta dos balões, em degraus de pixel.
	for talker: Dictionary in talkers:
		var bubble: PanelContainer = talker.bubble
		var tip := Vector2(bubble.position.x+bubble.size.x/2.0,bubble.position.y+bubble.size.y-3)
		for step in range(4):
			var wide := 15.0-step*4.0
			draw_rect(Rect2(tip.x-wide/2.0-3,tip.y+step*3,wide+6,3),Color(0.20,0.157,0.247,talker.shown))
			draw_rect(Rect2(tip.x-wide/2.0,tip.y+step*3,wide,3),Color(1,0.973,0.918,talker.shown))
