extends Node2D
## Onix em pixel art: chega pela direita, vira e permanece na terceira vaga.

const WAIT := 1.0
const DRIVE := 5.5
const TURN := 4.0
const PARKED := WAIT + DRIVE + TURN
const FINISHED := PARKED + 16.0
const START := Vector2(1.06,0.615)
const CORNER := Vector2(0.66,0.615)
const CONTROL_A := Vector2(0.60,0.615)
const CONTROL_B := Vector2(0.586,0.705)
const BAY := Vector2(0.586,0.787)
var map_size := Vector2.ONE
var elapsed := 0.0
var active := false

func set_room(id: String, size: Vector2) -> void:
	visible = id == "tortugo"
	active = id in ["tortugo","restaurant"]
	if visible:
		map_size = size
		_update_pose()

func car_pose(time: float) -> Dictionary:
	var at := START
	var direction := Vector2.LEFT
	if time >= WAIT + DRIVE:
		var t := clampf((time-WAIT-DRIVE)/TURN,0.0,1.0)
		# Desacelera ao terminar a manobra, sem teletransporte nem reinicio.
		t = sin(t*PI/2.0)
		at = CORNER.bezier_interpolate(CONTROL_A,CONTROL_B,BAY,t)
		direction = CORNER.bezier_derivative(CONTROL_A,CONTROL_B,BAY,t)
	elif time > WAIT:
		at = START.lerp(CORNER,(time-WAIT)/DRIVE)
	return {"at":at*map_size,"angle":direction.angle()-PI/2.0}

func contains_point(point: Vector2, time: float, margin: float = 0.0) -> bool:
	var pose := car_pose(time)
	var local := (point-Vector2(pose.at)).rotated(-float(pose.angle))
	var pixel := map_size.y*0.0022
	return Rect2(Vector2(-21.5,-34)*pixel-Vector2.ONE*margin,Vector2(43,68)*pixel+Vector2.ONE*margin*2).has_point(local)

func advance(delta: float, pedestrian: Vector2) -> void:
	if not active or elapsed >= FINISHED:
		return
	var next_time := minf(elapsed+delta,FINISHED)
	# Espera a personagem sair da frente antes de continuar a manobra.
	if elapsed >= PARKED or not contains_point(pedestrian,next_time,map_size.y*0.017):
		elapsed = next_time
	_update_pose()

func _update_pose() -> void:
	var pose := car_pose(elapsed)
	position = pose.at
	rotation = 0.0
	queue_redraw()

var car_texture: Texture2D = preload("res://assets/onix-direcoes.png")
var sprite_regions: Array[Rect2] = []

func _ready() -> void:
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var sheet := car_texture.get_image()
	var cell_width := sheet.get_width()/3
	for index in range(3):
		var cell := Rect2i(index*cell_width,0,cell_width,sheet.get_height())
		var used := sheet.get_region(cell).get_used_rect()
		used.position += cell.position
		sprite_regions.append(Rect2(used))

func direction_frame(time: float) -> int:
	var angle: float = car_pose(time).angle
	if angle > PI*3.0/8.0:
		return 0
	return 1 if angle > PI/8.0 else 2

func _draw() -> void:
	if sprite_regions.size() != 3:
		return
	var pixel := map_size.y*0.0022
	var frame := direction_frame(elapsed)
	var region := sprite_regions[frame]
	# O tamanho maior e as vistas proprias mantem o carro em pe na estrada.
	var size := region.size * (76.0/maxf(region.size.x,region.size.y))
	draw_set_transform(Vector2.ZERO,0,Vector2.ONE*pixel)
	draw_texture_rect_region(car_texture,Rect2(-size/2.0,size),region)
	# Portas dianteiras abrem para os dois passageiros depois da parada.
	if elapsed > PARKED+0.4 and elapsed < PARKED+3.0:
		var opening := minf(clampf((elapsed-PARKED-0.4)/0.4,0,1),clampf((PARKED+3.0-elapsed)/0.4,0,1))
		for side in [-1.0,1.0]:
			var hinge := Vector2(side*size.x*0.40,2)
			var edge := hinge+Vector2(side*10.0*opening,-7.0)
			var panel := PackedVector2Array([hinge,edge,edge+Vector2(0,9),hinge+Vector2(0,8)])
			draw_colored_polygon(panel,Color("414a52"))
			draw_line(edge,edge+Vector2(0,9),Color("a0a8ae"),1)
	# Pisca a seta durante a curva e apaga ao terminar.
	if elapsed > WAIT+DRIVE-1.0 and elapsed < PARKED and fmod(elapsed,0.7) < 0.35:
		var indicator := Vector2(-size.x*0.42,size.y*0.27)
		if frame == 0:
			indicator = Vector2(-size.x*0.46,size.y*0.12)
		draw_rect(Rect2(indicator,Vector2(3,2)),Color("ffbc43"))
	draw_set_transform(Vector2.ZERO)
