extends Node2D
## Grupo de três personagens da praça, com balão de fala permanente.

const SPEECH := "BATI COM A CABEÇA NA PAREDE!"
const POSITIONS := [Vector2(0.70,0.305),Vector2(0.78,0.315),Vector2(0.745,0.395)]
const WALKER_SPEECH := "AQUI E SO BUXUDA..."
const TABLE_POSITION := Vector2(0.742,0.35)
const TABLE_COLLISION := Rect2(0.708,0.329,0.068,0.052)
const DOG_PERIOD := 5.0
const DOG_START := Vector2(0.66,0.64)
const DOG_END := Vector2(0.80,0.67)
const DOG_SCALE := 0.72
const BLONDE_POSITION := Vector2(0.71,0.79)
const BLONDE_SPEECH := "YOHANNA VEM CUIDAR DE TUA FILHA VISSE"
const VASCO_POSITION := Vector2(0.16,0.49)
const VASCO_SPEECH := "URIKKKKKK"
const WALK_ROUTE := [
	Vector2(0.65,0.53),Vector2(0.65,0.40),Vector2(0.60,0.32),Vector2(0.54,0.28),
	Vector2(0.44,0.285),Vector2(0.35,0.28),Vector2(0.28,0.31),Vector2(0.24,0.39),
	Vector2(0.22,0.47),Vector2(0.23,0.56),Vector2(0.28,0.64),Vector2(0.32,0.73),
	Vector2(0.40,0.77),Vector2(0.51,0.77),Vector2(0.59,0.70),Vector2(0.64,0.61)
]
var map_size := Vector2.ONE
var bubble := PanelContainer.new()
var speech_label := Label.new()
var walker_bubble := PanelContainer.new()
var walker_label := Label.new()
var blonde_bubble := PanelContainer.new()
var blonde_label := Label.new()
var vasco_bubble := PanelContainer.new()
var vasco_label := Label.new()
var elapsed := 0.0

func _ready() -> void:
	var style := StyleBoxFlat.new()
	style.bg_color = Color("fff5df")
	style.border_color = Color("574532")
	style.set_border_width_all(2)
	style.set_corner_radius_all(10)
	style.content_margin_left = 13
	style.content_margin_right = 13
	style.content_margin_top = 9
	style.content_margin_bottom = 9
	bubble.add_theme_stylebox_override("panel",style)
	bubble.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(bubble)
	speech_label.text = SPEECH
	speech_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	speech_label.custom_minimum_size = Vector2(310,0)
	speech_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	speech_label.add_theme_font_size_override("font_size",23)
	speech_label.add_theme_color_override("font_color",Color("342b2b"))
	speech_label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	bubble.add_child(speech_label)
	walker_bubble.add_theme_stylebox_override("panel",style.duplicate())
	walker_bubble.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(walker_bubble)
	walker_label.text = WALKER_SPEECH
	walker_label.add_theme_font_size_override("font_size",22)
	walker_label.add_theme_color_override("font_color",Color("342b2b"))
	walker_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	walker_label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	walker_bubble.add_child(walker_label)
	blonde_bubble.add_theme_stylebox_override("panel",style.duplicate())
	blonde_bubble.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(blonde_bubble)
	blonde_label.text = BLONDE_SPEECH
	blonde_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	blonde_label.custom_minimum_size = Vector2(330,0)
	blonde_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	blonde_label.add_theme_font_size_override("font_size",22)
	blonde_label.add_theme_color_override("font_color",Color("342b2b"))
	blonde_label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	blonde_bubble.add_child(blonde_label)
	vasco_bubble.add_theme_stylebox_override("panel",style.duplicate())
	vasco_bubble.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(vasco_bubble)
	vasco_label.text = VASCO_SPEECH
	vasco_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	vasco_label.add_theme_font_size_override("font_size",24)
	vasco_label.add_theme_color_override("font_color",Color("342b2b"))
	vasco_label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	vasco_bubble.add_child(vasco_label)

func set_room(id: String, size: Vector2) -> void:
	visible = id == "plaza"
	set_process(visible)
	if visible:
		map_size = size
		bubble.position = POSITIONS[0]*map_size+Vector2(-168,-155)
		bubble.size = Vector2(336,80)
		blonde_bubble.position = BLONDE_POSITION*map_size+Vector2(35,-90)
		blonde_bubble.size = Vector2(356,84)
		vasco_bubble.position = VASCO_POSITION*map_size+Vector2(-100,-135)
		vasco_bubble.size = Vector2(200,48)
		_update_walker_bubble()
		queue_redraw()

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

func _update_walker_bubble() -> void:
	walker_bubble.position = walker_position(elapsed)+Vector2(-142,-128)
	walker_bubble.size = Vector2(284,48)

func _process(delta: float) -> void:
	elapsed += delta
	_update_walker_bubble()
	queue_redraw()

func _r(x: float,y: float,w: float,h: float,color: String) -> void:
	draw_rect(Rect2(x,y,w,h),Color(color))

func _draw() -> void:
	var pixel := map_size.y*0.0037
	_draw_table(pixel)
	# Mulher de cabelo preto, corpo mais cheio e vestido vinho.
	draw_set_transform(POSITIONS[0]*map_size,0,Vector2.ONE*pixel)
	_r(-8,-1,16,2,"00000040")
	_r(-4,-4,3,4,"ecc3a7")
	_r(1,-4,3,4,"ecc3a7")
	_r(-4,0,3,1,"342934")
	_r(1,0,3,1,"342934")
	_r(-6,-13,12,5,"a74e76")
	_r(-7,-10,14,6,"a74e76")
	_r(-8,-7,16,3,"863c61")
	_r(-8,-12,2,5,"ecc3a7")
	_r(6,-12,2,5,"ecc3a7")
	_r(-6,-21,12,10,"211e28")
	_r(-5,-22,10,3,"211e28")
	_r(-4,-18,8,6,"f3d1ba")
	_r(-3,-17,1,1,"302b35")
	_r(2,-17,1,1,"302b35")
	_r(-1,-14,3,2,"6c344b")
	# A ponta do balão aponta para a mulher.
	draw_set_transform(Vector2.ZERO)
	_draw_static_elders(pixel)
	_draw_walker(pixel)
	_draw_dog(pixel)
	_draw_blonde(pixel)
	_draw_vasco(pixel)

func _draw_vasco(pixel: float) -> void:
	var feet := VASCO_POSITION*map_size
	draw_set_transform(feet,0,Vector2.ONE*pixel)
	_r(-8,0,16,2,"00000035")
	_r(-5,-6,4,6,"36404f")
	_r(1,-6,4,6,"36404f")
	_r(-5,0,4,1,"24232b")
	_r(1,0,4,1,"24232b")
	_r(-6,-15,12,8,"191a21")
	_r(-7,-11,14,6,"191a21")
	_r(-8,-14,3,4,"191a21")
	_r(5,-14,3,4,"191a21")
	_r(-8,-10,2,5,"e3b393")
	_r(6,-10,2,5,"e3b393")
	# Camisa preta do Vasco: faixa diagonal branca e cruz vermelha.
	for i in range(8):
		_r(4-i,-15+i,3,1,"f1f0ed")
	_r(2,-12,3,4,"f1f0ed")
	_r(3,-12,1,4,"d53c43")
	_r(2,-11,3,1,"d53c43")
	_r(-5,-23,10,4,"26212a")
	_r(-6,-21,12,3,"26212a")
	_r(-4,-19,8,6,"f0c5a6")
	_r(-3,-18,1,1,"302932")
	_r(2,-18,1,1,"302932")
	_r(-4,-16,2,3,"26212a")
	_r(2,-16,2,3,"26212a")
	_r(-3,-15,6,3,"26212a")
	_r(-1,-15,2,1,"bf8a77")
	draw_set_transform(Vector2.ZERO)
	draw_colored_polygon(PackedVector2Array([feet+Vector2(-12,-88),feet+Vector2(12,-88),feet+Vector2(0,-76)]),Color("fff5df"))

func _draw_blonde(pixel: float) -> void:
	var feet := BLONDE_POSITION*map_size
	draw_set_transform(feet,0,Vector2.ONE*pixel)
	_r(-6,0,12,2,"00000035")
	_r(-4,-5,3,5,"ffe1c8")
	_r(1,-5,3,5,"ffe1c8")
	_r(-4,0,3,1,"5b3c52")
	_r(1,0,3,1,"5b3c52")
	_r(-4,-13,8,7,"8e79b8")
	_r(-5,-7,10,3,"765e9f")
	_r(-6,-12,2,5,"ffe1c8")
	_r(4,-12,2,5,"ffe1c8")
	_r(-5,-21,10,12,"cd9d43")
	_r(-4,-22,8,3,"f5d67a")
	_r(-5,-20,10,3,"f5d67a")
	_r(-4,-18,8,6,"ffe1c8")
	_r(-5,-18,2,9,"f5d67a")
	_r(3,-18,2,9,"f5d67a")
	_r(-2,-17,1,1,"3680be")
	_r(2,-17,1,1,"3680be")
	_r(-1,-14,3,2,"9f5367")
	draw_set_transform(Vector2.ZERO)
	draw_colored_polygon(PackedVector2Array([feet+Vector2(35,-67),feet+Vector2(35,-45),feet+Vector2(10,-61)]),Color("fff5df"))

func _draw_table(pixel: float) -> void:
	draw_set_transform(TABLE_POSITION*map_size,0,Vector2.ONE*pixel)
	_r(-17,5,35,7,"00000030")
	_r(-14,-1,3,12,"67412a")
	_r(11,-1,3,12,"67412a")
	_r(-14,9,28,2,"8c5c38")
	_r(-18,-10,36,12,"73492d")
	_r(-17,-10,34,9,"c48e52")
	_r(-17,-8,34,1,"e0b276")
	_r(-17,-5,34,1,"a3703f")
	_r(-17,-2,34,2,"8d5935")
	_r(-13,-9,1,7,"af7945")
	_r(12,-9,1,7,"af7945")
	draw_set_transform(Vector2.ZERO)

func _draw_dog(pixel: float) -> void:
	pixel *= DOG_SCALE
	var phase := fposmod(elapsed,DOG_PERIOD)/DOG_PERIOD
	var direction := 1.0 if phase < 0.5 else -1.0
	var stride := sin(elapsed*18.0)*2.0
	var bounce := -absf(sin(elapsed*18.0))*0.7
	draw_set_transform(dog_position(elapsed),0,Vector2(pixel*direction,pixel))
	_r(-15,0,31,2,"00000035")
	# Quatro patas alternam no trote; pelagem longa dourada e orelha caída.
	_r(-11,-5+stride,3,6,"c08b43")
	_r(5,-5-stride,3,6,"c08b43")
	_r(-7,-5-stride,3,6,"e6b964")
	_r(9,-5+stride,3,6,"e6b964")
	_r(-13,-14+bounce,25,9,"dca74e")
	_r(-11,-15+bounce,20,7,"f1ca78")
	_r(-10,-7,21,3,"e7b660")
	_r(8,-19+bounce,10,11,"f1ca78")
	_r(9,-18+bounce,4,10,"b47d37")
	_r(15,-15+bounce,7,5,"f7d997")
	_r(20,-15+bounce,2,2,"3b2c26")
	_r(15,-18+bounce,1,2,"342a24")
	_r(18,-10+bounce,2,3,"d87578")
	# Cauda peluda balançando.
	var wag := sin(elapsed*12.0)*2.0
	_r(-17,-15+wag,7,3,"e6b964")
	_r(-20,-18+wag,4,4,"f1ca78")
	_r(-21,-20+wag,3,3,"f7d997")
	draw_set_transform(Vector2.ZERO)

func _draw_walker(pixel: float) -> void:
	var feet := walker_position(elapsed)
	var next := walker_position(elapsed+0.1)
	var direction := -1.0 if next.x < feet.x else 1.0
	var step := sin(elapsed*5.0)
	draw_set_transform(feet,0,Vector2(pixel*direction,pixel))
	_r(-6,0,14,2,"00000040")
	_r(-4,-6+step,3,6,"4c4853")
	_r(1,-6-step,3,6,"4c4853")
	_r(-4,0+step,3,1,"302b32")
	_r(1,0-step,3,1,"302b32")
	_r(-5,-15,10,9,"7c785b")
	_r(-6,-12,2,5,"e3b899")
	_r(4,-12,3,3,"e3b899")
	# Bengala longa com cabo curvo e base apoiada no piso.
	_r(7,-11,3,1,"a87542")
	_r(9,-10,1,10,"a87542")
	_r(8,0,3,1,"40302a")
	_r(-3,-23,7,4,"c5c7cb")
	_r(-4,-21,9,3,"d8d9da")
	_r(-3,-19,8,6,"edc6a8")
	_r(4,-17,2,2,"edc6a8")
	_r(-4,-20,2,4,"bec1c5")
	_r(0,-18,2,1,"39323a")
	_r(-1,-15,4,1,"ddd8d0")
	_r(1,-13,2,1,"aa7a70")
	draw_set_transform(Vector2.ZERO)
	draw_colored_polygon(PackedVector2Array([feet+Vector2(-10,-82),feet+Vector2(12,-82),feet+Vector2(0,-72)]),Color("fff5df"))

func _draw_static_elders(pixel: float) -> void:
	var tip := POSITIONS[0]*map_size
	draw_colored_polygon(PackedVector2Array([tip+Vector2(-12,-77),tip+Vector2(13,-77),tip+Vector2(0,-66)]),Color("fff5df"))
	for i in [1,2]:
		draw_set_transform(POSITIONS[i]*map_size,0,Vector2.ONE*pixel)
		_r(-6,-1,12,2,"00000040")
		_r(-4,-7,3,6,"515265")
		_r(1,-7,3,6,"515265")
		_r(-4,-1,3,1,"352d34")
		_r(1,-1,3,1,"352d34")
		_r(-5,-14,10,7,"728f9e" if i==1 else "a38c6e")
		_r(-6,-13,2,5,"e4b998")
		_r(4,-13,2,5,"e4b998")
		_r(-4,-22,8,3,"e4b998" if i==1 else "bbc0c8")
		_r(-5,-21,10,3,"f1ccb0" if i==1 else "d4d6d9")
		_r(-4,-19,8,7,"f1ccb0")
		if i==1:
			_r(-5,-19,1,3,"c5c3bd")
			_r(4,-19,1,3,"c5c3bd")
		else:
			_r(-5,-20,2,5,"bbc0c8")
			_r(3,-20,2,5,"bbc0c8")
		_r(-3,-18,1,1,"43333b")
		_r(2,-18,1,1,"43333b")
		_r(-2,-15,4,1,"c9c7c4")
		_r(-1,-13,2,1,"a57570")
	draw_set_transform(Vector2.ZERO)
