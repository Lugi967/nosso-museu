extends Node2D
## Clima de cada cenário: cor da hora do dia, luzes, e o que vive no ar.

const Scenery = preload("res://scripts/scenery.gd")
const PeopleScale = preload("res://scripts/people_scale.gd")
## tint: cor da hora do dia; air: o que vive no ar; sky: sol ou lua (cor e força);
## lamps: força das lâmpadas, menor de dia.
## As luzes dos postes, janelas e abajures vêm do mapa.
const MOODS := {
	"forest": {"tint":Color(0.42,0.43,0.70),"air":["fireflies"],"sky":["8fa8ff",0.42]},
	"plaza": {"tint":Color(0.77,0.75,0.82),"air":["clouds","leaves","pond"],"sky":["ffdf9e",0.34],"lamps":0.35},
	"cinema": {"tint":Color(0.30,0.34,0.60),"air":["fireflies","marquee"],"sky":["7f9cff",0.34]},
	"tortugo": {"tint":Color(0.39,0.42,0.66),"air":["fireflies"],"sky":["8fa8ff",0.34]},
	"home": {"tint":Color(0.44,0.47,0.72),"air":["stars","fireflies"],"sky":["8fa8ff",0.36]},
	"hall": {"tint":Color(0.76,0.69,0.76),"air":["dust"],"lamps":0.80},
	"garden": {"tint":Color(0.66,0.64,0.82),"air":["petals","pools","fireflies"],"sky":["a9c4ff",0.3]},
	"library": {"tint":Color(0.82,0.71,0.74),"air":["dust"]},
	"gaming": {"tint":Color(0.76,0.70,0.92),"air":["pixels"]},
	"cinema_hall": {"tint":Color(0.80,0.70,0.78),"air":["dust"]},
	"theater": {"tint":Color(0.56,0.52,0.72),"air":["dust","screen","beam"]},
	"restaurant": {"tint":Color(0.62,0.62,0.66),"air":["steam","flies","drips","rat"]}
}
const COUNTS := {"fireflies":80,"dust":60,"petals":34,"leaves":22,"pixels":46,"stars":60,"steam":12,"flies":14,"drips":3,"rat":1,"beam":1,"clouds":5,"pond":46,"pools":70,"marquee":34}
## Raios de luz: posição no topo, largura, altura (em partes do mapa) e cor.
const RAYS := {
	"forest":[[0.24,0.05,0.62,"9fb8ff"],[0.33,0.03,0.54,"9fb8ff"],[0.60,0.04,0.66,"9fb8ff"],[0.70,0.06,0.58,"9fb8ff"]],
	"library":[[0.16,0.06,0.82,"ffd794"],[0.44,0.08,0.86,"ffd794"],[0.72,0.06,0.80,"ffd794"]]
}
## Altura da lâmpada acima do chão, em pixels de arte: define para onde a sombra cai.
const LAMP_HEIGHT := 40.0
const RELIEF_GAIN := 1.35
const WATER := {
	"pond":[[Vector2(0.435,0.50),Vector2(0.115,0.12)]],
	"pools":[[Vector2(0.30,0.69),Vector2(0.10,0.22)],[Vector2(0.70,0.69),Vector2(0.10,0.22)]]
}

## Focos do lugar atual, [pé da luz, alcance, força], e a sombra do sol ou da lua.
static var sources := []
static var sky_shadow := Vector2.ZERO

var room := ""
var map_size := Vector2.ONE
var unit := 2.0
var time := 0.0
var tint := CanvasModulate.new()
var glow: Texture2D
var lights: Array[PointLight2D] = []
var energies: Array[float] = []
var screen_light := PointLight2D.new()
var player_light := PointLight2D.new()
var headlight := PointLight2D.new()
var sky := DirectionalLight2D.new()
var motes := {}
var flicker: Array = []

func _ready() -> void:
	z_index = 20
	glow = _pixel_glow()
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var bright := CanvasItemMaterial.new()
	bright.light_mode = CanvasItemMaterial.LIGHT_MODE_UNSHADED
	material = bright
	add_child(tint)
	sky.height = 0.55
	sky.rotation = -PI/5.0
	add_child(sky)
	for light in [screen_light,player_light,headlight]:
		light.texture = glow
		add_child(light)

## Luz em degraus, para combinar com a pixel art em vez de um degradê liso.
static func _pixel_glow() -> Texture2D:
	var image := Image.create(64,64,false,Image.FORMAT_RGBA8)
	for y in range(64):
		for x in range(64):
			var strength := clampf(1.0-Vector2(x-31.5,y-31.5).length()/31.5,0,1)
			strength = floorf(pow(strength,1.5)*26.0)/26.0
			image.set_pixel(x,y,Color(1,1,1,minf(strength,1)))
	return ImageTexture.create_from_image(image)

func set_room(id: String, size: Vector2) -> void:
	room = id
	map_size = size
	unit = PeopleScale.PIXEL
	var mood: Dictionary = MOODS[id]
	tint.color = mood.tint
	for light in lights:
		light.queue_free()
	lights.clear()
	energies.clear()
	sources.clear()
	sky.visible = mood.has("sky")
	sky_shadow = Vector2.ZERO
	if sky.visible:
		sky.color = Color(mood.sky[0])
		sky.energy = mood.sky[1]
		sky_shadow = Vector2(0.75,-0.50)*mood.sky[1]
	for data: Array in Scenery.info(id).lights:
		var light := PointLight2D.new()
		light.texture = glow
		light.position = Vector2(data[0],data[1])*unit
		light.texture_scale = data[2]*unit*2.0/64.0
		light.color = Color(data[3])
		# Baixa o bastante para dar relevo, alta o bastante para não apagar o chão.
		light.height = data[2]*unit*0.42
		light.energy = data[4]*RELIEF_GAIN*mood.get("lamps",1.0)
		energies.append(light.energy)
		sources.append([light.position+Vector2(0,LAMP_HEIGHT*unit),data[2]*unit,data[4]])
		add_child(light)
		lights.append(light)
	var darkness: float = 1.0-mood.tint.get_luminance()
	player_light.energy = darkness*0.95
	player_light.color = Color("ffe6c4")
	player_light.texture_scale = size.y*0.42/64.0
	player_light.height = size.y*0.16
	headlight.height = size.y*0.12
	screen_light.height = size.y*0.45
	screen_light.visible = "screen" in mood.air
	screen_light.position = Vector2(0.5,1.02)*size
	screen_light.texture_scale = size.y*2.2/64.0
	headlight.visible = false
	headlight.texture_scale = size.y*0.50/64.0
	headlight.color = Color("fff1c9")
	headlight.energy = 0.7
	flicker = Scenery.info(id).extra.get("flicker",[])
	_seed_motes(mood.air)
	queue_redraw()

## Direção e força da sombra de quem está em "feet": foge da luz mais forte.
static func shadow_at(feet: Vector2) -> Vector2:
	var total := sky_shadow
	for source: Array in sources:
		var away: Vector2 = feet-source[0]
		var near := clampf(1.0-away.length()/source[1],0.0,1.0)
		total += away.normalized()*near*source[2]*minf(away.length()/40.0,1.0)
	return total.limit_length(1.0)

func _seed_motes(kinds: Array) -> void:
	motes.clear()
	var random := RandomNumberGenerator.new()
	random.seed = hash(room)
	for kind: String in kinds:
		if not COUNTS.has(kind):
			continue
		var list := []
		for i in range(COUNTS[kind]):
			list.append({"at":Vector2(random.randf(),random.randf()),"phase":random.randf()*TAU,"speed":random.randf_range(0.6,1.4),"size":random.randi_range(0,2)})
		motes[kind] = list

func follow(feet: Vector2, body_height: float) -> void:
	player_light.position = feet-Vector2(0,body_height*0.5)

func set_headlight(at: Vector2, on: bool) -> void:
	headlight.visible = on
	headlight.position = at

func _process(delta: float) -> void:
	time += delta
	for i in range(lights.size()):
		var base := energies[i]
		if flicker.has(float(i)):
			# Lâmpada com mau contato: falha em rajadas.
			var beat := int(time*14.0)+i*31
			base *= 0.15 if sin(time*0.9+i) > 0.45 and (beat*beat*7)%5 < 3 else 1.0
		lights[i].energy = base*(0.93+0.07*sin(time*7.0+i*2.1)*sin(time*3.3+i))
	if screen_light.visible:
		# A luz do filme troca de cor e intensidade como cortes de cena.
		var cut := int(time*0.9)
		screen_light.color = [Color("8fc3ff"),Color("ffd9a0"),Color("b79cff"),Color("9cffd9"),Color("ffffff")][(cut*7)%5]
		screen_light.energy = 1.05+0.22*sin(time*9.0)*sin(time*2.3)
	queue_redraw()

func _dot(at: Vector2, size: float, color: Color) -> void:
	var snapped := (at/unit).round()*unit
	draw_rect(Rect2(snapped,Vector2.ONE*unit*size),color)

func _halo(at: Vector2, size: float, color: Color) -> void:
	draw_texture_rect(glow,Rect2(at-Vector2.ONE*size*unit*0.5,Vector2.ONE*size*unit),false,color)

## Feixes em degraus, que somem perto do chão e respiram devagar.
func _draw_rays() -> void:
	var index := 0
	for ray: Array in RAYS[room]:
		var top := ray[0]*map_size.x as float
		var wide := ray[1]*map_size.x as float
		var tall := ray[2]*map_size.y as float
		var breath := 0.75+0.25*sin(time*0.5+index*1.9)
		for layer in range(2):
			var inset := layer*unit*4.0
			var color := Color(ray[3])
			var y := 0.0
			while y < tall:
				var fall := y/tall
				color.a = floorf((1.0-fall)*8.0)/8.0*0.15*breath
				var x := snappedf(top+y*0.42,unit)
				draw_rect(Rect2(x+inset,y,snappedf(wide*(1.0+fall*0.6),unit)-inset*2.0,unit*2.0),color)
				y += unit*2.0
		index += 1

func _draw() -> void:
	if RAYS.has(room):
		_draw_rays()
	for kind: String in motes:
		var index := 0
		for mote: Dictionary in motes[kind]:
			call("_draw_"+kind,mote,index)
			index += 1

func _draw_fireflies(m: Dictionary, _i: int) -> void:
	var t: float = time*m.speed
	var drift := Vector2(sin(t*0.5+m.phase)+sin(t*0.23+m.phase*2.0),cos(t*0.4+m.phase*1.7)+sin(t*0.9+m.phase)*0.4)
	var at: Vector2 = m.at*map_size+drift*map_size.y*0.035
	var light := pow(maxf(sin(t*1.3+m.phase),0.0),2.0)
	if light > 0.04:
		_halo(at,16.0,Color(0.78,1.0,0.35,light*0.6))
		_dot(at-Vector2.ONE*unit*0.5,1.0+float(m.size == 2),Color(0.97,1.0,0.66,light))

func _draw_dust(m: Dictionary, _i: int) -> void:
	var at := Vector2(fposmod(m.at.x+sin(time*0.1*m.speed+m.phase)*0.02,1.0),fposmod(m.at.y-time*0.006*m.speed,1.0))
	_dot(at*map_size,1.0,Color(1.0,0.90,0.68,0.10+0.28*pow(maxf(sin(time*0.7*m.speed+m.phase),0),2)))

func _draw_petals(m: Dictionary, _i: int) -> void:
	var fall := fposmod(m.at.y+time*0.035*m.speed,1.0)
	var at := Vector2(0.14+0.72*fposmod(m.at.x+sin(time*0.8*m.speed+m.phase)*0.025,1.0),0.12+fall*0.80)*map_size
	var color := Color("ffc2d4") if m.size > 0 else Color("fff1f4")
	color.a = clampf(minf(fall,1.0-fall)*8.0,0,0.95)
	_dot(at,2.0,color)
	if sin(time*3.0*m.speed+m.phase) > 0:
		_dot(at+Vector2(2,-1)*unit,1.0,color)
	else:
		_dot(at+Vector2(-1,1)*unit,1.0,color)

func _draw_leaves(m: Dictionary, _i: int) -> void:
	var fall := fposmod(m.at.y+time*0.045*m.speed,1.0)
	var at := Vector2(fposmod(m.at.x+fall*0.25+sin(time*1.2*m.speed+m.phase)*0.02,1.0),fall)*map_size
	var color := [Color("f2c14e"),Color("a6d854"),Color("e8894a")][m.size] as Color
	color.a = clampf(minf(fall,1.0-fall)*8.0,0,0.9)
	var turn := int(time*4.0*m.speed+m.phase)%4
	_dot(at,2.0,color)
	_dot(at+[Vector2(2,0),Vector2(0,2),Vector2(-2,0),Vector2(0,-2)][turn]*unit,2.0 if turn%2 == 0 else 1.0,color.darkened(0.15))

func _draw_pixels(m: Dictionary, _i: int) -> void:
	var rise := fposmod(m.at.y+time*0.05*m.speed,1.0)
	var at := Vector2(m.at.x,0.95-rise*0.9)*map_size
	var color := [Color("5ad1ff"),Color("c77bff"),Color("ff6fd0")][m.size] as Color
	color.a = minf(rise,1.0-rise)*1.5*(0.6+0.4*sin(time*5.0+m.phase))
	_dot(at,1.0+m.size*0.5,color)

func _draw_stars(m: Dictionary, _i: int) -> void:
	var at := Vector2(m.at.x,m.at.y*0.115)*map_size
	_dot(at,1.0,Color(1,0.98,0.86,0.35+0.6*maxf(sin(time*1.6*m.speed+m.phase),0)))

func _draw_steam(m: Dictionary, _i: int) -> void:
	var rise := fposmod(m.at.y+time*0.28*m.speed,1.0)
	var at := Vector2(0.70+m.at.x*0.10+sin(time*1.5+m.phase)*0.006,0.155-rise*0.11)*map_size
	_dot(at,2.0+rise*3.0,Color(0.93,0.93,1.0,(1.0-rise)*0.28))

func _draw_flies(m: Dictionary, i: int) -> void:
	var spots: Array = Scenery.info(room).extra.flies
	var spot: Array = spots[i%spots.size()]
	var t: float = time*(2.2+m.speed)+m.phase
	var at := Vector2(spot[0]+sin(t*1.7)*9.0+sin(t*3.1)*4.0,spot[1]+cos(t*2.3)*6.0+sin(t*4.7)*2.0)*unit
	_dot(at,1.0,Color(0.07,0.06,0.10,0.9))
	if int(time*20.0+m.phase)%2 == 0:
		_dot(at+Vector2(-1,-1)*unit,1.0,Color(0.75,0.78,0.85,0.35))

## Goteiras: a gota incha, cai e respinga.
func _draw_drips(m: Dictionary, i: int) -> void:
	var drops: Array = Scenery.info(room).extra.drips
	var drop: Array = drops[i%drops.size()]
	var life := fposmod(time*(0.55+0.1*m.speed)+m.phase,1.6)
	var water := Color(0.62,0.80,0.66,0.9)
	if life < 0.5:
		_dot(Vector2(drop[0],drop[1])*unit,1.0 if life < 0.25 else 2.0,water)
	elif life < 0.9:
		var fall := pow((life-0.5)/0.4,2.0)
		draw_rect(Rect2(Vector2(drop[0],roundf(lerpf(drop[1],drop[2],fall)))*unit,Vector2(1,3)*unit),water)
	elif life < 1.2:
		var spread := roundf((life-0.9)/0.3*4.0)
		water.a = (1.2-life)*2.4
		for side in [-1,1]:
			_dot(Vector2(drop[0]+side*spread,drop[2]-absf(2.0-spread))*unit,1.0,water)

## De vez em quando um rato atravessa rente à parede.
func _draw_rat(_m: Dictionary, _i: int) -> void:
	var track: Array = Scenery.info(room).extra.rat
	var life := fposmod(time,11.0)
	if life > 3.2:
		return
	var forward := int(time/11.0)%2 == 0
	var progress := life/3.2
	# Para no meio do caminho para farejar.
	progress = minf(progress*1.6,0.5) if progress < 0.5 else maxf(0.5,(progress-0.5)*1.25+0.375)
	var x := roundf(lerpf(track[0],track[1],progress if forward else 1.0-progress))
	var way := 1.0 if forward else -1.0
	var hop := float(int(time*14.0)%2)
	var fur := Color("4a4048")
	for part: Array in [[-4,-4,8,3],[3,-5,4,3],[-3,-5,6,1]]:
		var left: float = part[0] if forward else -part[0]-part[2]
		draw_rect(Rect2(Vector2(x+left,track[2]+part[1])*unit,Vector2(part[2],part[3])*unit),fur)
	for tail in range(5):
		_dot(Vector2(x-way*(5+tail)-(0.0 if forward else 1.0),track[2]-2-float((tail+int(time*10.0))%3 == 0))*unit,1.0,Color("a8707a"))
	_dot(Vector2(x+way*5-(0.0 if forward else 1.0),track[2]-4)*unit,1.0,Color("ffd0d0"))
	for foot in [-3,2]:
		_dot(Vector2(x+foot+hop,track[2]-1)*unit,1.0,Color("a8707a"))

## Facho do projetor: abre da cabine até a tela, com poeira e a cor da cena.
func _draw_beam(_m: Dictionary, _i: int) -> void:
	var origin: Array = Scenery.info(room).extra.beam
	var from := Vector2(origin[0],origin[1])*unit
	var tall := map_size.y-from.y
	var color := screen_light.color
	var row := 0.0
	while row < tall:
		var far := row/tall
		var half := snappedf(lerpf(5.0,150.0,far)*unit,unit)
		color.a = floorf((1.0-far)*10.0+1.0)/10.0*0.10*(0.9+0.1*sin(time*23.0))
		draw_rect(Rect2(from.x-half,from.y+row,half*2.0,unit*2.0),color)
		draw_rect(Rect2(from.x-half*0.55,from.y+row,half*1.1,unit*2.0),color)
		row += unit*2.0

func _draw_clouds(m: Dictionary, i: int) -> void:
	var at := Vector2(fposmod(m.at.x+time*0.012*m.speed,1.5)-0.25,(i+0.5)/5.0)*map_size
	for k in range(4):
		var puff := Vector2(k-1.5,sin(m.phase+k*2.0)*0.4)*map_size.y*0.11
		_halo(at+puff,90.0,Color(0.10,0.14,0.34,0.20))

func _ripples(kind: String, m: Dictionary, i: int) -> void:
	var areas: Array = WATER[kind]
	var area: Array = areas[i%areas.size()]
	var angle: float = m.at.x*TAU
	var life := fposmod(time*0.35*m.speed+m.phase,1.0)
	var at: Vector2 = area[0]+Vector2(cos(angle),sin(angle))*sqrt(m.at.y)*area[1]
	at = at*map_size+Vector2((life-0.5)*unit*10.0,0)
	var width := floorf(3.0+sin(life*PI)*(5.0+m.size*2.0))
	var origin := ((at/unit).round()-Vector2(floorf(width/2.0),0))*unit
	draw_rect(Rect2(origin,Vector2(width,1)*unit),Color(0.80,1.0,0.97,sin(life*PI)*0.42))

func _draw_pond(m: Dictionary, i: int) -> void:
	_ripples("pond",m,i)

func _draw_pools(m: Dictionary, i: int) -> void:
	_ripples("pools",m,i)

func _draw_marquee(_m: Dictionary, i: int) -> void:
	# Lâmpadas correndo em volta do letreiro.
	var count: int = COUNTS.marquee
	var turn := float(i)/count
	var corner := Vector2(0.5,0.5)
	if turn < 0.4: corner = Vector2(turn/0.4,0)
	elif turn < 0.5: corner = Vector2(1,(turn-0.4)/0.1)
	elif turn < 0.9: corner = Vector2(1.0-(turn-0.5)/0.4,1)
	else: corner = Vector2(0,1.0-(turn-0.9)/0.1)
	var sign_box: Array = Scenery.info("cinema").extra.marquee
	var at := (Vector2(sign_box[0]+2.5,sign_box[1]+2.5)+corner*Vector2(sign_box[2]-5,sign_box[3]-5))*unit
	var lit := (i+int(time*6.0))%3 == 0
	_halo(at,11.0,Color(1.0,0.78,0.36,0.75 if lit else 0.12))
	_dot(at-Vector2.ONE*unit,2.0,Color("fff3c4") if lit else Color("c9803c"))
