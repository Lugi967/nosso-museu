extends "res://scripts/tortugo_car.gd"
## Desembarque, carinho no portao e partida; o motorista permanece no Onix.

const Person = preload("res://scripts/character_sprite.gd")
const Heart = preload("res://scripts/heart_effect.gd")
const STOP_AT := 7.0
const EXIT_AT := 8.0
const WALK_AT := 9.5
const GATE_AT := 14.0
const HEART_AT := 14.5
const HEART_END := 17.5
const LEAVE_AT := 18.0
const END_AT := 25.0
const STOP := Vector2(0.37,0.77)
const GATE := Vector2(0.356,0.60)
const CAR_SCALE := 1.90
var woman: Node2D
var heart: Node2D

func setup(parent: Node2D) -> void:
	woman = Person.new()
	woman.who = "ela"
	woman.room = "home"
	parent.add_child(woman)
	woman.hide()
	heart = Heart.new()
	woman.add_child(heart)
	heart.hide()

func set_room(id: String, size: Vector2) -> void:
	visible = id == "home"
	active = visible
	if active:
		map_size = size
	_update_pose()
	update_woman()

func car_pose(time: float) -> Dictionary:
	var at := Vector2(1.08,STOP.y)
	if time >= LEAVE_AT:
		var t := clampf((time-LEAVE_AT)/(END_AT-LEAVE_AT),0,1)
		at = STOP.lerp(Vector2(-0.10,STOP.y),pow(t,1.3))
	elif time >= STOP_AT:
		at = STOP
	elif time > 1.0:
		var t := (time-1.0)/(STOP_AT-1.0)
		at = Vector2(1.08,STOP.y).lerp(STOP,1.0-pow(1.0-t,1.5))
	return {"at":at*map_size,"angle":PI/2.0}

func woman_state(time: float) -> Dictionary:
	var door := Vector2(STOP.x,0.715)
	var outside := Vector2(0.395,0.695)
	var sidewalk := Vector2(0.395,0.615)
	var at := door
	if time >= WALK_AT:
		if time < 12.5:
			at = outside.lerp(sidewalk,(time-WALK_AT)/(12.5-WALK_AT))
		else:
			at = sidewalk.lerp(GATE,clampf((time-12.5)/(GATE_AT-12.5),0,1))
	elif time >= EXIT_AT:
		at = door.lerp(outside,clampf((time-EXIT_AT)/(WALK_AT-EXIT_AT),0,1))
	return {"at":at,"visible":time>=EXIT_AT,"walking":time>=EXIT_AT and time<GATE_AT,"heart":time>=HEART_AT and time<HEART_END}

func contains_point(point: Vector2, time: float, margin: float = 0.0) -> bool:
	var pose := car_pose(time)
	var local := (point-Vector2(pose.at)).rotated(-float(pose.angle))
	var pixel := map_size.y*0.0022*CAR_SCALE
	return Rect2(Vector2(-21.5,-34)*pixel-Vector2.ONE*margin,Vector2(43,68)*pixel+Vector2.ONE*margin*2).has_point(local)

func advance(delta: float, pedestrian: Vector2) -> void:
	if not active or elapsed >= END_AT:
		return
	var next := minf(elapsed+delta,END_AT)
	var moving_car := next<STOP_AT or next>=LEAVE_AT
	if moving_car and contains_point(pedestrian,next,map_size.y*0.018):
		return
	var state := woman_state(next)
	if state.walking and (state.at*map_size).distance_to(pedestrian) < map_size.y*0.03:
		return
	elapsed = next
	_update_pose()
	update_woman()

func update_woman() -> void:
	if not woman:
		return
	var state := woman_state(elapsed)
	woman.visible = active and state.visible
	woman.position = state.at*map_size
	woman.map_size = map_size
	woman.walking = state.walking
	# Ela se vira para o carro ao mandar o coracao.
	woman.facing = Vector2.UP if state.walking or elapsed<HEART_AT else Vector2.DOWN
	if state.heart:
		woman.show_emote("kiss",0.2)
	woman.modulate.a = clampf((elapsed-EXIT_AT)/0.4,0,1)
	woman.queue_redraw()
	heart.visible = woman.visible and state.heart
	heart.position = Vector2(0,-Person.PeopleScale.PERSON*1.05)
	heart.progress = clampf((elapsed-HEART_AT)/(HEART_END-HEART_AT),0,1)
	heart.pixel_size = Person.PeopleScale.PIXEL
	heart.modulate.a = minf(clampf((elapsed-HEART_AT)/0.25,0,1),clampf((HEART_END-elapsed)/0.4,0,1))
	heart.queue_redraw()

func _draw() -> void:
	if sprite_regions.size() != 3:
		return
	var region := sprite_regions[0]
	var size := region.size
	draw_set_transform(Vector2.ZERO,0,Vector2(PIXEL,PIXEL*0.3))
	draw_circle(Vector2(0,size.y*1.45),size.x*0.5,Color(0.05,0.03,0.08,0.34))
	draw_set_transform(Vector2.ZERO,0,Vector2.ONE*PIXEL)
	if elapsed>STOP_AT+0.4 and elapsed<WALK_AT+0.4:
		# A porta do outro lado abre para a calçada e aparece por cima do teto.
		var opening := minf(clampf((elapsed-STOP_AT-0.4)/0.3,0,1),clampf((WALK_AT+0.4-elapsed)/0.3,0,1))
		var tall := roundf(11.0*opening)
		draw_rect(Rect2(-10,-size.y*0.36-tall,18,tall+4),Color("0a0a10"))
		draw_rect(Rect2(-9,-size.y*0.36-tall+1,16,tall+2),Color("42445a"))
	draw_texture_rect_region(car_texture,Rect2((-size/2.0).round(),size),region)
	draw_set_transform(Vector2.ZERO)
