extends Node2D
## Convidado em pixel art: olha para a visitante e anima as duas mãos.

var pixel_size := 3.0
var clapping := false
var look := Vector2.DOWN
var elapsed := 0.0
var phase_offset := 0.0
var skin := Color("edba95")
var hair := Color("533b32")
var shirt := Color("bc6e91")
var trousers := Color("354560")
var long_hair := false

func observe(target: Vector2, sight_distance: float) -> void:
	var offset := target-position
	clapping = visible and offset.length() <= sight_distance
	if not offset.is_zero_approx():
		look = offset.normalized()
	queue_redraw()

func _process(delta: float) -> void:
	elapsed += delta
	queue_redraw()

func hand_spread() -> float:
	if not clapping:
		return 5.0
	var phase := int((elapsed+phase_offset)*8.0) % 4
	return [5.0,3.0,1.0,3.0][phase]

func _pixel(x: float, y: float, width: float, height: float, color: Color) -> void:
	draw_rect(Rect2(x,y,width,height),color)

func _draw() -> void:
	draw_set_transform(Vector2.ZERO,0,Vector2.ONE*pixel_size)
	# Sombra e pés ancorados ao chão, no mesmo estilo da personagem.
	_pixel(-6,-1,12,2,Color(0,0,0,0.23))
	_pixel(-4,-6,3,5,trousers)
	_pixel(1,-6,3,5,trousers)
	_pixel(-4,-1,3,1,Color("242334"))
	_pixel(1,-1,3,1,Color("242334"))
	_pixel(-4,-12,8,6,shirt)
	_pixel(-4,-7,8,1,shirt.darkened(0.22))
	if long_hair:
		_pixel(-5,-18,10,9,hair)
	_pixel(-4,-19,8,3,hair)
	_pixel(-5,-18,10,3,hair)
	_pixel(-4,-16,8,5,skin)
	if look.y < -0.65:
		_pixel(-4,-17,8,5,hair)
	else:
		var eye_shift := signf(look.x)
		_pixel(-3+eye_shift,-15,1,1,Color("252633"))
		_pixel(1+eye_shift,-15,1,1,Color("252633"))
		_pixel(-1,-12,2,1,Color("ac6264"))
	_pixel(-5,-12,2,3,shirt)
	_pixel(3,-12,2,3,shirt)
	var spread := hand_spread()
	var hands_y := -12.0 if clapping else -9.0
	_pixel(-spread-2,hands_y,3,3,skin)
	_pixel(spread-1,hands_y,3,3,skin)
	if clapping and spread == 1.0:
		# Pequenos traços tornam o contato das palmas fácil de perceber.
		_pixel(-7,-15,2,1,Color("ffe5a0"))
		_pixel(5,-15,2,1,Color("ffe5a0"))
		_pixel(-1,-22,1,2,Color("ffe5a0"))
	draw_set_transform(Vector2.ZERO)
