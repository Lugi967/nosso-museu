extends Node2D
## Coordenadas de mapas e áreas em frações do mapa (0 a 1).

const Player = preload("res://scripts/player.gd")
const Guest = preload("res://scripts/guest.gd")
const PondLife = preload("res://scripts/pond_life.gd")
const CinemaPeople = preload("res://scripts/cinema_people.gd")
const PlazaPeople = preload("res://scripts/plaza_people.gd")
const TortugoCar = preload("res://scripts/tortugo_car.gd")
const TortugoGuests = preload("res://scripts/tortugo_guests.gd")
const RestaurantLife = preload("res://scripts/restaurant_life.gd")
const HomeArrival = preload("res://scripts/home_arrival.gd")
const Ambience = preload("res://scripts/ambience.gd")
const Foreground = preload("res://scripts/foreground.gd")
const PeopleScale = preload("res://scripts/people_scale.gd")
const Scenery = preload("res://scripts/scenery.gd")
const Transition = preload("res://scripts/transition.gd")
## Parte da altura da tela que a protagonista deve ocupar, no mínimo.
const BODY_ON_SCREEN := 0.155
const POSTER := preload("res://assets/photos/capita-marvel.jpg")
const GUEST_POSITIONS := [
	Vector2(0.355,0.41),Vector2(0.645,0.41),
	Vector2(0.325,0.535),Vector2(0.675,0.535),
	Vector2(0.355,0.755),Vector2(0.645,0.755)
]
const TITLES := {
	"forest": "A floresta", "hall": "O nosso museu", "library": "Biblioteca de memórias",
	"gaming": "Sala dos jogos", "garden": "Jardim do nosso amor",
	"cinema": "Cinema na floresta", "cinema_hall": "O nosso cinema",
	"theater": "Sala de exibição", "plaza": "Praça do laguinho",
	"tortugo": "Praça do Tortugo", "restaurant": "Restaurante Tortugo",
	"home": "A casa amarela"
}
const PAINTINGS := [
	["Uma história para começar", "Toda grande aventura começa com um primeiro passo.\nEste espaço pode guardar uma foto ou lembrança de vocês."],
	["As nossas descobertas", "Entre tantas histórias, a melhor é a que construímos juntos.\nEste quadro está pronto para receber outra lembrança."],
	["Muitos capítulos pela frente", "Ainda temos muitos lugares para conhecer e momentos para viver.\nA nossa história continua."]
]
const GAMING_PHRASES := [
	"eu sou pessimo em fazer cartas...",
	"mas em uma coisa eu sou bom....",
	"Em amar você."
]
# A entrada fica à direita: a história é lida da direita para a esquerda.
const GAMING_POSITIONS := [0.745,0.501,0.257]
const LIBRARY_PHRASES := [
	"as vezes nem acredito...",
	"fico me perguntando.....",
	"será que mereço alguém tão incrível"
]
const LIBRARY_POSITIONS := [0.264,0.535,0.809]

var maps := {
	"forest": {
		"spawn": Vector2(0.50, 0.90),
		"areas": [Rect2(0.015, 0.548, 0.97, 0.075), Rect2(0.445, 0.70, 0.105, 0.30)],
		"polygons": [[Vector2(0.40,0.39),Vector2(0.60,0.39),Vector2(0.66,0.57),Vector2(0.61,0.70),Vector2(0.55,0.81),Vector2(0.445,0.81),Vector2(0.39,0.70),Vector2(0.34,0.57)]],
		"actions": [
			{"at":Vector2(0.50,0.40),"label":"Entrar no museu","target":"hall","spawn":Vector2(0.50,0.85)},
			{"at":Vector2(0.96,0.585),"label":"Seguir para o cinema","target":"cinema","spawn":Vector2(0.08,0.605)},
			{"at":Vector2(0.04,0.585),"label":"Seguir para a praça","target":"plaza","spawn":Vector2(0.93,0.49)}
		]
	},
	"plaza": {
		"spawn":Vector2(0.93,0.49),
		"areas":[Rect2(0.83,0.455,0.165,0.07)],
		"polygons":[[Vector2(0.20,0.16),Vector2(0.29,0.15),Vector2(0.42,0.25),Vector2(0.48,0.15),Vector2(0.60,0.19),Vector2(0.68,0.15),Vector2(0.80,0.16),Vector2(0.86,0.23),Vector2(0.86,0.40),Vector2(0.84,0.46),Vector2(0.86,0.525),Vector2(0.86,0.70),Vector2(0.80,0.81),Vector2(0.70,0.81),Vector2(0.65,0.86),Vector2(0.55,0.86),Vector2(0.45,0.85),Vector2(0.39,0.85),Vector2(0.31,0.88),Vector2(0.25,0.85),Vector2(0.18,0.83),Vector2(0.105,0.77),Vector2(0.085,0.71),Vector2(0.095,0.64),Vector2(0.12,0.62),Vector2(0.10,0.55),Vector2(0.10,0.44),Vector2(0.14,0.38),Vector2(0.17,0.37),Vector2(0.145,0.31),Vector2(0.15,0.25)]],
		"blocked":[[Vector2(0.30,0.34),Vector2(0.43,0.315),Vector2(0.51,0.34),Vector2(0.575,0.435),Vector2(0.595,0.545),Vector2(0.55,0.625),Vector2(0.44,0.65),Vector2(0.33,0.60),Vector2(0.28,0.54),Vector2(0.27,0.43)], [Vector2(0.54,0.17),Vector2(0.57,0.165),Vector2(0.59,0.23),Vector2(0.55,0.24)]],
		"obstacles":[Vector2(0.152,0.25),Vector2(0.335,0.32),Vector2(0.51,0.32),Vector2(0.75,0.215),Vector2(0.82,0.445),Vector2(0.624,0.49),Vector2(0.803,0.77),Vector2(0.50,0.73),Vector2(0.357,0.72),Vector2(0.12,0.77),Vector2(0.238,0.50)],
		"actions":[{"at":Vector2(0.96,0.49),"label":"Voltar à floresta do museu","target":"forest","spawn":Vector2(0.10,0.585)}]
	},
	"cinema": {
		"spawn":Vector2(0.08,0.605),
		"areas":[Rect2(0.01,0.57,0.41,0.065),Rect2(0.43,0.475,0.14,0.28),Rect2(0.65,0.57,0.34,0.065)],
		"polygons":[[Vector2(0.37,0.51),Vector2(0.63,0.51),Vector2(0.70,0.59),Vector2(0.70,0.67),Vector2(0.61,0.78),Vector2(0.45,0.82),Vector2(0.34,0.72),Vector2(0.28,0.62)]],
		"actions":[
			{"at":Vector2(0.04,0.605),"label":"Voltar à floresta do museu","target":"forest","spawn":Vector2(0.90,0.585)},
			{"at":Vector2(0.96,0.605),"label":"Seguir para o Tortugo","target":"tortugo","spawn":Vector2(0.08,0.615)},
			{"at":Vector2(0.50,0.485),"label":"Entrar no cinema","target":"cinema_hall","spawn":Vector2(0.07,0.65)}
		]
	},
	"tortugo": {
		"spawn":Vector2(0.08,0.615),
		"areas":[Rect2(0.01,0.575,0.98,0.085),Rect2(0.435,0.445,0.17,0.28),Rect2(0.36,0.70,0.275,0.165)],
		"polygons":[[Vector2(0.335,0.56),Vector2(0.42,0.49),Vector2(0.435,0.48),Vector2(0.435,0.45),Vector2(0.60,0.45),Vector2(0.61,0.49),Vector2(0.68,0.56),Vector2(0.68,0.66),Vector2(0.61,0.72),Vector2(0.61,0.74),Vector2(0.37,0.74),Vector2(0.37,0.70),Vector2(0.335,0.66)]],
		# As vagas ocupadas bloqueiam os carros; a terceira permanece livre.
		"blocked":[[Vector2(0.375,0.72),Vector2(0.44,0.72),Vector2(0.44,0.855),Vector2(0.375,0.855)], [Vector2(0.465,0.72),Vector2(0.53,0.72),Vector2(0.53,0.855),Vector2(0.465,0.855)]],
		"actions":[
			{"at":Vector2(0.04,0.615),"label":"Voltar ao cinema","target":"cinema","spawn":Vector2(0.92,0.605)},
			{"at":Vector2(0.96,0.615),"label":"Seguir para a rua da casa","target":"home","spawn":Vector2(0.08,0.87)},
			{"at":Vector2(0.52,0.45),"label":"Entrar no restaurante Tortugo","target":"restaurant","spawn":Vector2(0.52,0.87)}
		]
	},
	"home": {
		"spawn":Vector2(0.08,0.87),
		"areas":[Rect2(0.01,0.665,0.98,0.23),Rect2(0.01,0.597,0.98,0.068)],
		"blocked":[[Vector2(0.575,0.597),Vector2(0.645,0.597),Vector2(0.645,0.637),Vector2(0.575,0.637)]],
		"actions":[{"at":Vector2(0.04,0.78),"label":"Voltar à praça do Tortugo","target":"tortugo","spawn":Vector2(0.92,0.615)}]
	},
	"restaurant": {
		"spawn":Vector2(0.52,0.87),
		"areas":[Rect2(0.07,0.35,0.86,0.56),Rect2(0.445,0.88,0.11,0.115),Rect2(0.55,0.34,0.37,0.10)],
		"blocked":[
			[Vector2(0.14,0.365),Vector2(0.304,0.365),Vector2(0.304,0.615),Vector2(0.14,0.615)],
			[Vector2(0.084,0.61),Vector2(0.245,0.61),Vector2(0.245,0.88),Vector2(0.084,0.88)],
			[Vector2(0.736,0.61),Vector2(0.91,0.61),Vector2(0.91,0.88),Vector2(0.736,0.88)],
			[Vector2(0.523,0.10),Vector2(0.553,0.10),Vector2(0.553,0.55),Vector2(0.523,0.55)],
			[Vector2(0.595,0.425),Vector2(0.94,0.425),Vector2(0.94,0.55),Vector2(0.595,0.55)]
		],
		"actions":[{"at":Vector2(0.50,0.955),"label":"Sair para a praça do Tortugo","target":"tortugo","spawn":Vector2(0.52,0.52)}]
	},
	"cinema_hall": {
		"spawn":Vector2(0.07,0.65),
		"areas":[Rect2(0.02,0.568,0.96,0.18)],
		"actions":[
			{"at":Vector2(0.065,0.585),"label":"Sair para a floresta","target":"cinema","spawn":Vector2(0.50,0.55)},
			{"at":Vector2(0.213,0.585),"label":"Olhar a porta","message":["Sala fechada","Esta sala está fechada."]},
			{"at":Vector2(0.555,0.585),"label":"Olhar a porta","message":["Sala fechada","Esta sala está fechada."]},
			{"at":Vector2(0.376,0.585),"label":"Olhar o cartaz","message":["Capitã Marvel","Uma aventura entre as estrelas.\nE a melhor companhia é você."],"picture":POSTER},
			{"at":Vector2(0.81,0.585),"label":"Entrar na sala de exibição","target":"theater","spawn":Vector2(0.135,0.39)}
		]
	},
	"theater": {
		"spawn":Vector2(0.135,0.39),
		# O bloco de poltronas ocupa o centro; circular pelas laterais e fundo.
		"areas":[Rect2(0.08,0.35,0.17,0.58),Rect2(0.75,0.35,0.17,0.58),Rect2(0.10,0.90,0.80,0.035)],
		"actions":[{"at":Vector2(0.135,0.365),"label":"Voltar ao corredor do cinema","target":"cinema_hall","spawn":Vector2(0.81,0.66)}]
	},
	"hall": {
		"spawn": Vector2(0.50, 0.85),
		"areas": [Rect2(0.255,0.285,0.49,0.515),Rect2(0.425,0.76,0.15,0.21),Rect2(0.175,0.61,0.65,0.07),Rect2(0.155,0.585,0.07,0.06),Rect2(0.775,0.585,0.07,0.06),Rect2(0.32,0.80,0.36,0.10)],
		"actions": [
			{"at":Vector2(0.50,0.93),"label":"Voltar à floresta","target":"forest","spawn":Vector2(0.50,0.46)},
			{"at":Vector2(0.18,0.60),"label":"Entrar na sala de jogos","push":Vector2.LEFT,"target":"gaming","spawn":Vector2(0.91,0.69)},
			{"at":Vector2(0.82,0.60),"label":"Entrar na biblioteca","push":Vector2.RIGHT,"target":"library","spawn":Vector2(0.09,0.69)},
			{"at":Vector2(0.50,0.29),"label":"Visitar o jardim","target":"garden","spawn":Vector2(0.50,0.86)}
		]
	},
	"library": {
		"spawn": Vector2(0.09,0.69),
		"areas": [Rect2(0.015,0.567,0.955,0.225)],
		"actions": [{"at":Vector2(0.03,0.69),"label":"Voltar ao salão","target":"hall","spawn":Vector2(0.78,0.645)}]
	},
	"gaming": {
		"spawn": Vector2(0.91,0.69),
		"areas": [Rect2(0.025,0.567,0.96,0.21)],
		"actions": [{"at":Vector2(0.97,0.69),"label":"Voltar ao salão","target":"hall","spawn":Vector2(0.22,0.645)}]
	},
	"garden": {
		"spawn": Vector2(0.50,0.86),
		"areas": [Rect2(0.467,0.435,0.066,0.53),Rect2(0.39,0.395,0.22,0.04),Rect2(0.455,0.38,0.09,0.06)],
		"actions": [
			{"at":Vector2(0.50,0.925),"label":"Voltar ao corredor","target":"hall","spawn":Vector2(0.50,0.36)},
			{"at":Vector2(0.50,0.40),"label":"Contemplar a estátua","message":["O nosso lugar", "De mãos dadas, de braços dados, sempre juntos.\nQue esta seja apenas mais uma das nossas aventuras.\n\nObrigado por visitar o nosso museu. ♥"]}
		]
	}
}

var world := Node2D.new()
var scenery := Scenery.new()
var pond_life := PondLife.new()
var cinema_people := CinemaPeople.new()
var plaza_people := PlazaPeople.new()
var tortugo_car := TortugoCar.new()
var tortugo_guests := TortugoGuests.new()
var restaurant_life := RestaurantLife.new()
var home_arrival := HomeArrival.new()
var actors := Node2D.new()
var gallery := Node2D.new()
var library_gallery := Node2D.new()
var poster := TextureRect.new()
var photo_textures: Array[Texture2D] = []
var library_textures: Array[Texture2D] = []
var guests: Array[Node2D] = []
var player := Player.new()
var ambience := Ambience.new()
var foreground := Foreground.new()
var screen_fx := ColorRect.new()
var camera := Vector2.ZERO
var transition := Transition.new()
var hud := CanvasLayer.new()
var pushing := 0.0
var room := "forest"
var map_size := Vector2.ONE
var elapsed := 0.0
var near_action: Dictionary = {}
var visited: Dictionary = {}
var title_label: Label
var hint_label: Label
var hint_panel: PanelContainer
var status_label: Label
var dialog: PanelContainer
var dialog_title: Label
var dialog_body: Label
var dialog_photo: TextureRect
var help_visible := true
var help_dismissed := false
var transition_lock := 0.0
var using_controller := false
var controls_label: Label
var dialog_close_hint: Label

func _ready() -> void:
	if DisplayServer.get_name() != "headless":
		var screen := DisplayServer.get_primary_screen()
		DisplayServer.window_set_current_screen(screen)
		var usable := DisplayServer.screen_get_usable_rect(screen)
		var window_size := Vector2i(mini(1280,usable.size.x-40),mini(800,usable.size.y-60))
		DisplayServer.window_set_size(window_size)
		DisplayServer.window_set_position(usable.position+(usable.size-window_size)/2)
	_setup_input()
	using_controller = not Input.get_connected_joypads().is_empty()
	Input.joy_connection_changed.connect(_joy_connection_changed)
	add_child(world)
	world.add_child(scenery)
	world.add_child(pond_life)
	world.add_child(cinema_people)
	world.add_child(gallery)
	world.add_child(library_gallery)
	_create_gallery()
	_create_poster()
	actors.y_sort_enabled = true
	world.add_child(actors)
	actors.add_child(player)
	actors.add_child(tortugo_car)
	cinema_people.setup(actors)
	plaza_people.setup(actors)
	add_child(tortugo_guests)
	tortugo_guests.setup(actors)
	add_child(restaurant_life)
	restaurant_life.setup(actors)
	actors.add_child(home_arrival)
	home_arrival.setup(actors)
	_create_guests()
	world.add_child(plaza_people)
	world.add_child(ambience)
	_build_depth()
	_build_hud()
	get_viewport().size_changed.connect(_layout)
	_load_room("forest", maps.forest.spawn)
	transition.open_game()
	for argument in OS.get_cmdline_user_args():
		if argument.begins_with("--room="):
			var initial_room := argument.trim_prefix("--room=")
			if maps.has(initial_room):
				_load_room(initial_room, maps[initial_room].spawn)
		if argument.begins_with("--car-time="):
			tortugo_car.elapsed = clampf(float(argument.trim_prefix("--car-time=")),0,TortugoCar.FINISHED)
	if "--smoke-test" in OS.get_cmdline_user_args():
		call_deferred("_smoke_test")
	elif "--capture" in OS.get_cmdline_user_args():
		call_deferred("_capture_preview")

func _setup_input() -> void:
	var keys := {"move_left":[KEY_A,KEY_LEFT],"move_right":[KEY_D,KEY_RIGHT],"move_up":[KEY_W,KEY_UP],"move_down":[KEY_S,KEY_DOWN],"interact":[KEY_E,KEY_ENTER],"sprint":[KEY_SHIFT],"close_message":[KEY_ESCAPE],"toggle_help":[KEY_H],"toggle_fullscreen":[KEY_F11]}
	for action in keys:
		if not InputMap.has_action(action):
			InputMap.add_action(action)
		for code in keys[action]:
			var event := InputEventKey.new()
			event.physical_keycode = code
			InputMap.action_add_event(action, event)
	var buttons := {"move_left":[JOY_BUTTON_DPAD_LEFT],"move_right":[JOY_BUTTON_DPAD_RIGHT],"move_up":[JOY_BUTTON_DPAD_UP],"move_down":[JOY_BUTTON_DPAD_DOWN],"interact":[JOY_BUTTON_A],"sprint":[JOY_BUTTON_X,JOY_BUTTON_RIGHT_SHOULDER],"close_message":[JOY_BUTTON_B],"toggle_help":[JOY_BUTTON_Y],"toggle_fullscreen":[JOY_BUTTON_START]}
	for action in buttons:
		for button in buttons[action]:
			var event := InputEventJoypadButton.new()
			event.device = -1 # Qualquer controle reconhecido pelo Godot.
			event.button_index = button
			InputMap.action_add_event(action,event)
	var axes := {"move_left":[JOY_AXIS_LEFT_X,-1.0],"move_right":[JOY_AXIS_LEFT_X,1.0],"move_up":[JOY_AXIS_LEFT_Y,-1.0],"move_down":[JOY_AXIS_LEFT_Y,1.0]}
	for action in axes:
		InputMap.action_set_deadzone(action,0.22)
		var event := InputEventJoypadMotion.new()
		event.device = -1
		event.axis = axes[action][0]
		event.axis_value = axes[action][1]
		InputMap.action_add_event(action,event)

func _joy_connection_changed(_device: int, connected: bool) -> void:
	if connected:
		_set_controller_mode(true)
	elif Input.get_connected_joypads().is_empty():
		_set_controller_mode(false)

func _input(event: InputEvent) -> void:
	if event is InputEventJoypadButton and event.pressed:
		_set_controller_mode(true)
	elif event is InputEventJoypadMotion and event.axis in [JOY_AXIS_LEFT_X,JOY_AXIS_LEFT_Y] and absf(event.axis_value)>0.3:
		_set_controller_mode(true)
	elif event is InputEventKey and event.pressed:
		_set_controller_mode(false)

func _set_controller_mode(enabled: bool) -> void:
	if using_controller == enabled:
		return
	using_controller = enabled
	_update_control_labels()
	if hint_label:
		_update_nearby()

func _update_control_labels() -> void:
	if controls_label:
		controls_label.text = "ANALÓGICO / DIRECIONAL  mover  •  X / RB  correr  •  A  interagir\nY  ajuda    •    MENU  tela cheia    •    B  fechar mensagem" if using_controller else "WASD / SETAS  mover    •    SHIFT  correr    •    E  interagir\nH  ajuda    •    F11  tela cheia    •    ESC  fechar mensagem"
	if dialog_close_hint:
		dialog_close_hint.text = "A ou B para continuar" if using_controller else "E ou ESC para continuar"

func _build_depth() -> void:
	var front := CanvasLayer.new()
	add_child(front)
	front.add_child(foreground)
	screen_fx.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	screen_fx.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var effect := ShaderMaterial.new()
	effect.shader = load("res://assets/screen_fx.gdshader")
	screen_fx.material = effect
	front.add_child(screen_fx)
	add_child(transition)

func _build_hud() -> void:
	hud.layer = 3
	add_child(hud)
	var root := Control.new()
	root.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	hud.add_child(root)
	var top := Panel.new()
	top.set_anchors_and_offsets_preset(Control.PRESET_TOP_WIDE)
	top.offset_bottom = 66
	top.add_theme_stylebox_override("panel", StyleBoxEmpty.new())
	top.mouse_filter = Control.MOUSE_FILTER_IGNORE
	root.add_child(top)
	title_label = Label.new()
	title_label.position = Vector2(26,10)
	title_label.add_theme_font_size_override("font_size",24)
	title_label.add_theme_color_override("font_color",Color("f0d49a"))
	top.add_child(title_label)
	status_label = Label.new()
	status_label.position = Vector2(28,39)
	status_label.add_theme_font_size_override("font_size",13)
	top.add_child(status_label)
	var controls := Label.new()
	controls_label = controls
	controls.text = "WASD / SETAS  mover    •    SHIFT  correr    •    E  interagir\nH  ajuda    •    F11  tela cheia    •    ESC  fechar mensagem"
	controls.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	controls.set_anchors_and_offsets_preset(Control.PRESET_TOP_RIGHT)
	controls.position = Vector2(-590,12)
	controls.size = Vector2(565,46)
	controls.add_theme_font_size_override("font_size",14)
	top.add_child(controls)
	for label: Label in [title_label,status_label,controls]:
		label.add_theme_color_override("font_outline_color",Color("0b1220"))
		label.add_theme_constant_override("outline_size",8)
	var bottom := PanelContainer.new()
	hint_panel = bottom
	bottom.set_anchors_and_offsets_preset(Control.PRESET_CENTER_BOTTOM)
	bottom.grow_horizontal = Control.GROW_DIRECTION_BOTH
	bottom.grow_vertical = Control.GROW_DIRECTION_BEGIN
	bottom.offset_top = -18
	bottom.offset_bottom = -18
	bottom.add_theme_stylebox_override("panel",_style(Color("101b2dd9"),10))
	bottom.mouse_filter = Control.MOUSE_FILTER_IGNORE
	root.add_child(bottom)
	hint_label = Label.new()
	hint_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	hint_label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	hint_label.add_theme_font_size_override("font_size",18)
	bottom.add_child(hint_label)
	dialog = PanelContainer.new()
	dialog.set_anchors_and_offsets_preset(Control.PRESET_CENTER)
	dialog.offset_left = -310
	dialog.offset_right = 310
	dialog.offset_top = -130
	dialog.offset_bottom = 130
	dialog.add_theme_stylebox_override("panel",_style(Color("17263e"),24))
	root.add_child(dialog)
	var box := VBoxContainer.new()
	box.add_theme_constant_override("separation",18)
	dialog.add_child(box)
	dialog_title = Label.new()
	dialog_title.add_theme_font_size_override("font_size",25)
	dialog_title.add_theme_color_override("font_color",Color("f0d49a"))
	box.add_child(dialog_title)
	dialog_photo = TextureRect.new()
	dialog_photo.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	dialog_photo.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	dialog_photo.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR
	dialog_photo.custom_minimum_size = Vector2(0,400)
	dialog_photo.hide()
	box.add_child(dialog_photo)
	dialog_body = Label.new()
	dialog_body.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	dialog_body.custom_minimum_size = Vector2(560,90)
	dialog_body.add_theme_font_size_override("font_size",18)
	box.add_child(dialog_body)
	var close_hint := Label.new()
	dialog_close_hint = close_hint
	close_hint.text = "E ou ESC para continuar"
	close_hint.add_theme_font_size_override("font_size",14)
	box.add_child(close_hint)
	dialog.hide()
	_update_control_labels()

func _style(color: Color, padding: int = 12) -> StyleBoxFlat:
	var style := StyleBoxFlat.new()
	style.bg_color = color
	style.border_color = Color("43516b")
	style.set_border_width_all(1)
	style.set_corner_radius_all(8)
	style.content_margin_left = padding
	style.content_margin_right = padding
	style.content_margin_top = padding
	style.content_margin_bottom = padding
	return style

func _load_room(id: String, spawn: Vector2) -> void:
	room = id
	scenery.set_room(id,actors)
	map_size = scenery.map_size
	cinema_people.set_room(id,map_size)
	plaza_people.set_room(id,map_size)
	tortugo_car.set_room(id,map_size)
	tortugo_guests.set_room(id,map_size,tortugo_car.elapsed)
	restaurant_life.set_room(id,map_size)
	home_arrival.set_room(id,map_size)
	ambience.set_room(id,map_size)
	foreground.set_room(id,map_size,ambience.tint.color)
	pond_life.visible = id == "garden"
	pond_life.set_process(pond_life.visible)
	if pond_life.visible:
		pond_life.map_size = map_size
		pond_life.queue_redraw()
	player.position = spawn * map_size
	player.room = id
	player.map_size = map_size
	player.facing = Vector2.DOWN
	gallery.visible = id == "gaming"
	library_gallery.visible = id == "library"
	poster.visible = id == "cinema_hall"
	_update_guests()
	near_action = {}
	visited[id] = true
	title_label.text = TITLES[id]
	status_label.text = "NOSSO MUSEU   /   %d de %d lugares visitados" % [visited.size(),maps.size()]
	transition_lock = 0.35
	_layout()
	queue_redraw()

func _create_gallery() -> void:
	photo_textures = _build_photo_wall(gallery,"gaming",1)
	library_textures = _build_photo_wall(library_gallery,"library",4)

## O quadro tem a proporção da foto: nada de faixa preta nem de corte visível.
static func _fits_frame(picture: TextureRect) -> bool:
	var photo := picture.texture.get_size()
	return absf(photo.x/photo.y-picture.size.x/picture.size.y) < 0.02

func _create_poster() -> void:
	var box: Array = Scenery.info("cinema_hall").extra.poster
	poster.texture = POSTER
	poster.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	poster.stretch_mode = TextureRect.STRETCH_SCALE
	poster.position = Vector2(box[0],box[1])*PeopleScale.PIXEL
	poster.size = Vector2(box[2],box[3])*PeopleScale.PIXEL
	poster.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR
	poster.mouse_filter = Control.MOUSE_FILTER_IGNORE
	world.add_child(poster)

func _build_photo_wall(parent: Node2D, room_id: String, first_photo: int) -> Array[Texture2D]:
	var textures: Array[Texture2D] = []
	# Os quadros seguem a ordem da visita: da porta para o fundo da sala.
	var frames: Array = Scenery.info(room_id).extra.photos.duplicate()
	if room_id == "gaming":
		frames.reverse()
	for i in range(3):
		var photo: Texture2D = load("res://assets/photos/foto-%02d.jpeg" % (i+first_photo))
		textures.append(photo)
		var photo_position := Vector2(frames[i][0],frames[i][1])*PeopleScale.PIXEL
		var photo_size := Vector2(frames[i][2],frames[i][3])*PeopleScale.PIXEL
		var picture := TextureRect.new()
		picture.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		picture.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
		picture.texture = photo
		picture.position = photo_position
		picture.size = photo_size
		picture.texture_filter = CanvasItem.TEXTURE_FILTER_LINEAR
		picture.mouse_filter = Control.MOUSE_FILTER_IGNORE
		parent.add_child(picture)
	return textures

func _show_gaming_photo(index: int) -> void:
	_show_photo("gaming",index)

func _show_photo(room_id: String, index: int) -> void:
	if room != room_id:
		return
	var phrases := GAMING_PHRASES if room_id == "gaming" else LIBRARY_PHRASES
	var textures := photo_textures if room_id == "gaming" else library_textures
	_show_message(["OLHAR — Quadro %d" % (index+1),phrases[index]])
	_show_picture(textures[index])

func _show_picture(picture: Texture2D) -> void:
	dialog_photo.texture = picture
	dialog_photo.show()
	dialog.offset_top = -310
	dialog.offset_bottom = 310
	dialog_body.custom_minimum_size.y = 40

func _zoom() -> float:
	# Cada pixel de arte ocupa um número inteiro de pixels da tela: nada fica torto.
	var viewport := get_viewport_rect().size
	var art := map_size/PeopleScale.PIXEL
	var fill := ceilf(maxf(viewport.x/art.x,viewport.y/art.y)-0.001)
	return maxf(fill,roundf(viewport.y*BODY_ON_SCREEN/32.0))/PeopleScale.PIXEL

func _camera_target() -> Vector2:
	var half := get_viewport_rect().size/_zoom()/2.0
	var focus: Vector2 = player.position-Vector2(0,player.height()*0.5)
	if player.walking:
		focus += player.facing.normalized()*player.height()*0.6
	return focus.clamp(half,map_size-half)

func _layout() -> void:
	camera = _camera_target()
	_apply_camera()

func _apply_camera() -> void:
	var zoom := _zoom()*transition.push
	var half := get_viewport_rect().size/zoom/2.0
	var focus := camera
	if transition.push > 1.0:
		# Ao atravessar uma porta, a câmera se aproxima de quem passa por ela.
		var body: Vector2 = player.position-Vector2(0,player.height()*0.5)
		focus = camera.lerp(body,clampf((transition.push-1.0)/0.28,0,1)).clamp(half,map_size-half)
	world.scale = Vector2.ONE*zoom
	world.position = (get_viewport_rect().size/2.0-focus*zoom+transition.slide).round()
	transition.follow_slide()

func _process(delta: float) -> void:
	camera = camera.lerp(_camera_target(),1.0-exp(-delta*4.5))
	_apply_camera()
	var feet: Vector2 = world.position+player.position*world.scale
	ambience.follow(player.position,player.height())
	ambience.set_headlight(home_arrival.position-Vector2(map_size.y*0.30,0),room == "home" and home_arrival.elapsed < HomeArrival.END_AT)
	foreground.update_view(delta,camera,world.scale.x,feet,transition.slide)
	scenery.reveal(player.position,delta)
	plaza_people.visitor = player.position
	controls_label.visible = help_visible
	hud.visible = not transition.active
	hint_panel.visible = not hint_label.text.is_empty() and not dialog.visible
	if help_visible and elapsed > 14.0 and not help_dismissed:
		help_visible = false
		help_dismissed = true

func can_walk(point: Vector2) -> bool:
	var uv := point / map_size
	for shape in maps[room].get("blocked",[]):
		if Geometry2D.is_point_in_polygon(uv,PackedVector2Array(shape)):
			return false
	for obstacle: Vector2 in maps[room].get("obstacles",[]):
		if point.distance_to(obstacle*map_size) < map_size.y*0.018:
			return false
	for area: Rect2 in maps[room].areas:
		if area.has_point(uv):
			return true
	for shape in maps[room].get("polygons",[]):
		if Geometry2D.is_point_in_polygon(uv,PackedVector2Array(shape)):
			return true
	return false

func _valid_feet(point: Vector2) -> bool:
	var radius := map_size.y * 0.006
	if room == "restaurant" and restaurant_life.blocks_point(point):
		return false
	if room == "home":
		if home_arrival.contains_point(point,home_arrival.elapsed,radius):
			return false
		if home_arrival.woman.visible and home_arrival.woman.position.distance_to(point) < map_size.y*0.022:
			return false
	if room == "tortugo" and tortugo_car.contains_point(point,tortugo_car.elapsed,radius):
		return false
	if room == "plaza":
		if PlazaPeople.TABLE_COLLISION.has_point(point/map_size):
			return false
		if point.distance_to(PlazaPeople.BLONDE_POSITION*map_size) < map_size.y*0.024:
			return false
		if point.distance_to(PlazaPeople.FAN_POSITION*map_size) < map_size.y*0.027:
			return false
		for npc_position: Vector2 in PlazaPeople.POSITIONS:
			if point.distance_to(npc_position*map_size) < map_size.y*0.026:
				return false
		if point.distance_to(plaza_people.walker_position(plaza_people.elapsed)) < map_size.y*0.02:
			return false
	if room == "hall":
		for guest in guests:
			if point.distance_to(guest.position) < map_size.y*0.022:
				return false
	return can_walk(point) and can_walk(point+Vector2(radius,0)) and can_walk(point-Vector2(radius,0))

func _create_guests() -> void:
	for i in range(6):
		var guest := Guest.new()
		guest.name = "Convidado%d" % (i+1)
		guest.who = "p%d" % i
		guest.room = "hall"
		actors.add_child(guest)
		guests.append(guest)

func _update_guests() -> void:
	for i in range(guests.size()):
		var guest = guests[i]
		guest.visible = room == "hall"
		if guest.visible:
			guest.position = GUEST_POSITIONS[i]*map_size
		guest.observe(player.position,map_size.y*1.1)

func _physics_process(delta: float) -> void:
	elapsed += delta
	transition_lock = maxf(0,transition_lock-delta)
	_update_guests()
	if dialog.visible:
		player.walking = false
		return
	if transition.active:
		return
	tortugo_car.advance(delta,player.position if room == "tortugo" else Vector2.ZERO)
	tortugo_guests.update_people(tortugo_car.elapsed)
	restaurant_life.advance(delta,tortugo_car.elapsed,player.position)
	home_arrival.advance(delta,player.position)
	var direction := Input.get_vector("move_left","move_right","move_up","move_down")
	var speed := PeopleScale.PERSON*2.2
	if Input.is_action_pressed("sprint"):
		speed *= 1.65
	var step := direction * speed * delta
	var before: Vector2 = player.position
	# Separar eixos permite deslizar pelas bordas sem atravessar os limites.
	if _valid_feet(player.position+Vector2(step.x,0)):
		player.position.x += step.x
	if _valid_feet(player.position+Vector2(0,step.y)):
		player.position.y += step.y
	player.walking = player.position.distance_to(before) > 0.01
	if direction != Vector2.ZERO:
		player.facing = direction
	_update_nearby()
	_walk_through(direction,delta)
	queue_redraw()

## Andar contra a saída já leva ao próximo lugar; E continua funcionando.
func _walk_through(direction: Vector2, delta: float) -> void:
	if near_action.is_empty() or not near_action.has("target") or transition_lock > 0:
		pushing = 0.0
		return
	var side := _exit_side(near_action.at)
	var uv: Vector2 = player.position/map_size
	var leaving := side.x != 0 and direction.x*side.x > 0.5 and (uv.x < 0.028 or uv.x > 0.972)
	leaving = leaving or (side.y > 0 and direction.y > 0.5 and uv.y > 0.95)
	if side == Vector2.ZERO and direction.y < -0.7 and not player.walking:
		leaving = absf(uv.x-near_action.at.x)*map_size.x < 45.0
	elif near_action.has("push") and direction.dot(near_action.push) > 0.7 and not player.walking:
		leaving = true
	pushing = pushing+delta if leaving else 0.0
	if pushing > 0.12:
		pushing = 0.0
		_travel(near_action)

static func _exit_side(at: Vector2) -> Vector2:
	if at.y > 0.90:
		return Vector2.DOWN
	if at.y > 0.5 and (at.x < 0.05 or at.x > 0.95):
		return Vector2.LEFT if at.x < 0.5 else Vector2.RIGHT
	if at.y < 0.5 and at.x > 0.95:
		return Vector2.RIGHT
	return Vector2.ZERO

func _travel(action: Dictionary) -> void:
	if transition.active:
		return
	if DisplayServer.get_name() == "headless":
		_load_room(action.target,action.spawn)
		return
	transition.active = true
	var side := _exit_side(action.at)
	var door: Vector2 = world.position+(action.at*map_size-Vector2(0,60))*world.scale
	hud.hide()
	await RenderingServer.frame_post_draw
	var image := get_viewport().get_texture().get_image()
	_load_room(action.target,action.spawn)
	if side.x != 0:
		# Ela entra andando pela borda enquanto os dois lugares deslizam.
		var arrival: Vector2 = player.position
		player.position.x -= side.x*(arrival.x if side.x > 0 else map_size.x-arrival.x)*0.85
		player.facing = side
		player.walking = true
		create_tween().tween_property(player,"position",arrival,Transition.SLIDE_TIME)
		transition.slide_from(image,side)
	else:
		player.facing = Vector2.UP if side == Vector2.ZERO else Vector2.DOWN
		transition.pass_door(image,door,side == Vector2.ZERO)
	_apply_camera()

func _update_nearby() -> void:
	near_action = {}
	var distance_limit := map_size.y * 0.115
	var best := distance_limit
	for action in _actions():
		var distance: float = player.position.distance_to(action.at*map_size)
		if distance < best:
			best = distance
			near_action = action
	if not near_action.is_empty():
		hint_label.text = ("[ A ]  " if using_controller else "[ E ]  ") + near_action.label
		hint_label.modulate = Color("f0d49a")
	else:
		hint_label.modulate = Color.WHITE
		hint_label.text = ("Explore o cenário. Aproxime-se das portas e pressione A." if using_controller else "Explore o cenário. Aproxime-se das portas e pressione E.") if help_visible else ""

func _actions() -> Array:
	var actions: Array = maps[room].actions.duplicate()
	if room in ["library","gaming"]:
		var positions := LIBRARY_POSITIONS if room == "library" else GAMING_POSITIONS
		for i in range(3):
			actions.append({"at":Vector2(positions[i],0.595),"label":"OLHAR — Quadro %d" % (i+1),"photo_index":i})
	return actions

func _unhandled_input(event: InputEvent) -> void:
	if not event.is_pressed() or event.is_echo():
		return
	if event.is_action_pressed("interact"):
		if dialog.visible:
			dialog.hide()
		elif transition_lock <= 0 and not transition.active and not near_action.is_empty():
			if near_action.has("target"):
				_travel(near_action)
			elif near_action.has("photo_index"):
				_show_photo(room,near_action.photo_index)
			else:
				_show_message(near_action.message)
				if near_action.has("picture"):
					_show_picture(near_action.picture)
	elif event.is_action_pressed("close_message"):
		dialog.hide()
	elif event.is_action_pressed("toggle_help"):
		help_visible = not help_visible
		_update_nearby()
	elif event.is_action_pressed("toggle_fullscreen"):
		var full := DisplayServer.window_get_mode() == DisplayServer.WINDOW_MODE_FULLSCREEN
		DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_WINDOWED if full else DisplayServer.WINDOW_MODE_FULLSCREEN)

func _show_message(message: Array) -> void:
	dialog_photo.hide()
	dialog_photo.texture = null
	dialog.offset_top = -130
	dialog.offset_bottom = 130
	dialog_body.custom_minimum_size.y = 90
	dialog_title.text = message[0]
	dialog_body.text = message[1]
	dialog.show()

func _draw() -> void:
	if near_action.is_empty() or dialog.visible or transition.active:
		return
	var point: Vector2 = world.position + near_action.at*map_size*world.scale
	var radius := 8.0 + sin(elapsed*3)*1.5
	draw_arc(point,radius,0,TAU,32,Color(1,0.83,0.49,0.8),2,true)

func _test_xbox() -> Array[String]:
	var failures: Array[String] = []
	_load_room("forest",maps.forest.spawn)
	var original: Vector2 = player.position
	var axis := InputEventJoypadMotion.new()
	axis.device = 0
	axis.axis = JOY_AXIS_LEFT_Y
	axis.axis_value = -0.85
	Input.parse_input_event(axis.duplicate())
	Input.flush_buffered_events()
	for frame in range(8):
		_physics_process(1.0/60.0)
	axis.axis_value = 0
	Input.parse_input_event(axis.duplicate())
	Input.flush_buffered_events()
	if player.position.y >= original.y-1.0:
		failures.append("Analogico Xbox nao move o personagem")
	axis.axis_value = 0.1
	Input.parse_input_event(axis.duplicate())
	Input.flush_buffered_events()
	if Input.get_vector("move_left","move_right","move_up","move_down").length()>0.001:
		failures.append("Zona morta do analogico nao filtra oscilacao")
	axis.axis_value = 0
	Input.parse_input_event(axis.duplicate())
	Input.flush_buffered_events()
	var dpad := InputEventJoypadButton.new()
	dpad.device = 0
	dpad.button_index = JOY_BUTTON_DPAD_UP
	dpad.pressed = true
	player.position = original
	Input.parse_input_event(dpad.duplicate())
	Input.flush_buffered_events()
	for frame in range(8):
		_physics_process(1.0/60.0)
	var normal_distance := original.distance_to(player.position)
	if normal_distance < 1:
		failures.append("Direcional Xbox nao move o personagem")
	var sprint := InputEventJoypadButton.new()
	sprint.button_index = JOY_BUTTON_X
	sprint.pressed = true
	Input.parse_input_event(sprint.duplicate())
	Input.flush_buffered_events()
	player.position = original
	for frame in range(8):
		_physics_process(1.0/60.0)
	if original.distance_to(player.position) < normal_distance*1.5:
		failures.append("Botao X nao faz o personagem correr")
	sprint.pressed = false
	Input.parse_input_event(sprint.duplicate())
	Input.flush_buffered_events()
	dpad.pressed = false
	Input.parse_input_event(dpad.duplicate())
	Input.flush_buffered_events()
	if Input.get_vector("move_left","move_right","move_up","move_down") != Vector2.ZERO or Input.is_action_pressed("sprint"):
		failures.append("Comandos de controle ficaram presos apos soltar")
	var accept := InputEventJoypadButton.new()
	accept.device = 3 # O mapeamento nao fica preso ao primeiro controle.
	accept.button_index = JOY_BUTTON_A
	accept.pressed = true
	player.position = maps.forest.actions[0].at*map_size
	transition_lock = 0
	_update_nearby()
	_input(accept)
	if not using_controller or not hint_label.text.begins_with("[ A ]"):
		failures.append("Dicas nao mudam para controle")
	_unhandled_input(accept)
	if room != "hall":
		failures.append("Botao A nao interage com portas")
	_show_message(["Teste","Controle Xbox"])
	var cancel := InputEventJoypadButton.new()
	cancel.button_index = JOY_BUTTON_B
	cancel.pressed = true
	_unhandled_input(cancel)
	if dialog.visible:
		failures.append("Botao B nao fecha mensagens")
	_show_message(["Teste","Controle Xbox"])
	_unhandled_input(accept)
	if dialog.visible:
		failures.append("Botao A nao avanca mensagens")
	var help := InputEventJoypadButton.new()
	help.button_index = JOY_BUTTON_Y
	help.pressed = true
	var old_help := help_visible
	_unhandled_input(help)
	if help_visible == old_help:
		failures.append("Botao Y nao alterna a ajuda")
	help_visible = old_help
	var keyboard := InputEventKey.new()
	keyboard.physical_keycode = KEY_W
	keyboard.pressed = true
	_input(keyboard)
	if using_controller:
		failures.append("Dicas nao voltam ao teclado")
	if failures.is_empty():
		print("XBOX_TEST_OK: analogico, zona morta, direcional, corrida, botoes A/B/Y e dicas. Controles fisicos conectados: ",Input.get_connected_joypads().size())
	return failures

func _smoke_test() -> void:
	var failures: Array[String] = _test_xbox()
	for id: String in maps:
		_load_room(id,maps[id].spawn)
		if not _valid_feet(player.position):
			failures.append("Spawn fora da area: " + id)
		if not scenery.ground.texture:
			failures.append("Textura ausente: " + id)
		var input_action := "move_left" if id == "gaming" else ("move_right" if id in ["library","cinema_hall"] else "move_up")
		var start: Vector2 = player.position
		Input.action_press(input_action)
		for frame in range(8):
			_physics_process(1.0/60.0)
		Input.action_release(input_action)
		if player.position.distance_to(start) < 1.0:
			failures.append("Movimento por input falhou: " + id)
		player.position = start
		for action in maps[id].actions:
			if action.has("target"):
				var target: String = action.target
				player.position = action.at*map_size
				_update_nearby()
				transition_lock = 0
				var press := InputEventKey.new()
				press.physical_keycode = KEY_E
				press.keycode = KEY_E
				press.pressed = true
				_unhandled_input(press)
				if room != target:
					failures.append("Tecla E nao mudou de sala: %s -> %s" % [id,target])
				if not _valid_feet(player.position):
					failures.append("Destino invalido: %s -> %s" % [id,target])
				_load_room(id,maps[id].spawn)
		if can_walk(Vector2.ZERO):
			failures.append("Borda externa caminhavel: " + id)
		# Busca no espaco caminhavel real: todas as portas precisam ser alcancaveis.
		var reachable := _reachable_cells()
		for action in _actions():
			var accessible := false
			for point: Vector2 in reachable:
				if point.distance_to(action.at*map_size) < map_size.y*0.105:
					accessible = true
					break
			if not accessible:
				failures.append("Interacao inacessivel: %s / %s" % [id,action.label])
	_load_room("garden",maps.garden.spawn)
	if can_walk(Vector2(0.3,0.65)*map_size):
		failures.append("Lago caminhavel")
	_load_room("plaza",maps.plaza.spawn)
	if not plaza_people.visible or plaza_people.speech_label.text != "BATI COM A CABEÇA NA PAREDE!":
		failures.append("NPCs ou fala da praca ausentes")
	if plaza_people.blonde_label.text != "YOHANNA VEM CUIDAR DE TUA FILHA VISSE":
		failures.append("Fala da mulher loira incorreta")
	if not can_walk(PlazaPeople.BLONDE_POSITION*map_size) or _valid_feet(PlazaPeople.BLONDE_POSITION*map_size):
		failures.append("Mulher loira mal posicionada ou sem colisao")
	if plaza_people.fan_label.text != "URIKKKKKK":
		failures.append("Fala do torcedor incorreta")
	if not can_walk(PlazaPeople.FAN_POSITION*map_size) or _valid_feet(PlazaPeople.FAN_POSITION*map_size):
		failures.append("Torcedor mal posicionado ou sem colisao")
	for npc_position: Vector2 in PlazaPeople.POSITIONS:
		if not can_walk(npc_position*map_size) or _valid_feet(npc_position*map_size):
			failures.append("NPC da praca mal posicionado ou sem colisao")
	for point: Vector2 in [Vector2(0.43,0.49),Vector2(0.35,0.44),Vector2(0.50,0.53)]:
		if can_walk(point*map_size):
			failures.append("Personagem entra no laguinho da praca")
	var plaza_paths := _reachable_cells()
	if plaza_people.walker_label.text != "AQUI E SO BUXUDA...":
		failures.append("Fala do senhor de bengala incorreta")
	var duration := plaza_people.route_length()/(map_size.y*0.035)
	for sample in range(1000):
		var point: Vector2 = plaza_people.walker_position(duration*sample/1000.0)
		if not can_walk(point):
			failures.append("Senhor de bengala fora do caminho em " + str(point/map_size))
			break
	if not plaza_people.walker_position(0).is_equal_approx(plaza_people.walker_position(duration)):
		failures.append("Caminhada do senhor nao fecha em loop")
	if _valid_feet(PlazaPeople.TABLE_POSITION*map_size):
		failures.append("Mesa da praca sem colisao")
	for sample in range(200):
		var point: Vector2 = plaza_people.dog_position(PlazaPeople.DOG_PERIOD*sample/200.0)
		var margin := map_size.y*0.035
		if not can_walk(point-Vector2(margin,0)) or not can_walk(point+Vector2(margin,0)):
			failures.append("Golden saiu da area livre da praca")
			break
	if plaza_people.dog_position(0).is_equal_approx(plaza_people.dog_position(1)):
		failures.append("Golden parado")
	if not plaza_people.dog_position(0).is_equal_approx(plaza_people.dog_position(PlazaPeople.DOG_PERIOD)):
		failures.append("Corrida do golden nao repete")
	for destination: Vector2 in [Vector2(0.43,0.28),Vector2(0.23,0.47),Vector2(0.42,0.76),Vector2(0.66,0.52)]:
		var reachable := false
		for point: Vector2 in plaza_paths:
			if point.distance_to(destination*map_size) < map_size.y*0.04:
				reachable = true
				break
		if not reachable:
			failures.append("Nao e possivel dar a volta no lago da praca")
	_load_room("cinema",maps.cinema.spawn)
	# A continuacao deve ser percorrivel desde a clareira ate a borda direita.
	for step in range(51):
		var point := Vector2(lerpf(0.50,0.98,step/50.0),0.605)*map_size
		if not _valid_feet(point):
			failures.append("Caminho de continuacao do cinema interrompido")
			break
	for point: Vector2 in [Vector2(0.85,0.48),Vector2(0.85,0.72)]:
		if can_walk(point*map_size):
			failures.append("Floresta ao redor da continuacao caminhavel")
	_load_room("tortugo",maps.tortugo.spawn)
	for step in range(51):
		if not _valid_feet(Vector2(lerpf(0.02,0.98,step/50.0),0.615)*map_size):
			failures.append("Estrada do Tortugo interrompida")
			break
	for point: Vector2 in [Vector2(0.408,0.79),Vector2(0.50,0.79),Vector2(0.74,0.40),Vector2(0.20,0.80)]:
		if can_walk(point*map_size):
			failures.append("Carro ou floresta do Tortugo caminhavel")
	var tortugo_paths := _reachable_cells()
	for destination: Vector2 in [Vector2(0.52,0.46),Vector2(0.585,0.81),Vector2(0.96,0.615)]:
		var reachable := false
		for point: Vector2 in tortugo_paths:
			if point.distance_to(destination*map_size) < map_size.y*0.025:
				reachable = true
				break
		if not reachable:
			failures.append("Porta, vaga livre ou continuacao do Tortugo inacessivel")
	var car_start := tortugo_car.car_pose(0.0)
	var car_end := tortugo_car.car_pose(TortugoCar.PARKED)
	if tortugo_car.direction_frame(3.0) != 0 or tortugo_car.direction_frame(TortugoCar.PARKED) != 2:
		failures.append("Onix nao usa vista lateral na chegada e frontal na vaga")
	if tortugo_car.sprite_regions.size() != 3:
		failures.append("Vistas direcionais do Onix ausentes")
	if car_start.at.x <= map_size.x or car_end.at.distance_to(TortugoCar.BAY*map_size) > 0.01:
		failures.append("Onix nao chega pela direita ou nao estaciona na vaga")
	if absf(car_end.angle) > 0.001 or not car_end.at.is_equal_approx(tortugo_car.car_pose(60.0).at):
		failures.append("Onix nao permanece alinhado na vaga")
	for sample in range(211):
		var time := sample*0.05
		var pose := tortugo_car.car_pose(time)
		if pose.at.x < map_size.x*0.98 and not can_walk(pose.at):
			failures.append("Onix saiu da estrada ou atravessou um carro estacionado")
			break
		if sample > 0 and pose.at.distance_to(tortugo_car.car_pose(time-0.05).at) > map_size.y*0.02:
			failures.append("Onix deu um salto durante a manobra")
			break
	tortugo_car.elapsed = TortugoCar.WAIT+1.0
	var stopped_time := tortugo_car.elapsed
	tortugo_car.advance(0.1,tortugo_car.car_pose(stopped_time+0.1).at)
	if tortugo_car.elapsed != stopped_time:
		failures.append("Onix nao espera a personagem sair da frente")
	tortugo_car.advance(0.1,Vector2.ZERO)
	if tortugo_car.elapsed <= stopped_time:
		failures.append("Onix nao retoma a manobra")
	tortugo_car.elapsed = TortugoCar.PARKED
	if _valid_feet(TortugoCar.BAY*map_size):
		failures.append("Personagem atravessa o Onix estacionado")
	tortugo_car.elapsed = 0.0
	# Os passageiros so saem depois de estacionar e chegam pela passagem livre.
	for index in range(2):
		if tortugo_guests.guest_state(TortugoCar.PARKED,index).visible:
			failures.append("Casal sai antes de o Onix estacionar")
		for sample in range(151):
			var time := TortugoGuests.START+sample*0.1
			var state := tortugo_guests.guest_state(time,index)
			# O primeiro passo cruza a soleira do proprio carro.
			if time >= TortugoGuests.START+1.5 and state.visible:
				if not can_walk(state.at*map_size) or tortugo_car.contains_point(state.at*map_size,TortugoCar.PARKED):
					failures.append("Passageiro %d fora da passagem em %.2f: %s" % [index,time,str(state.at)])
					break
		if tortugo_guests.guest_state(60.0,index).visible:
			failures.append("Casal nao termina de entrar no restaurante")
	tortugo_car.elapsed = TortugoGuests.START+8.0
	tortugo_guests.update_people(tortugo_car.elapsed)
	if not tortugo_guests.people[0].visible or not tortugo_guests.people[1].visible:
		failures.append("Passageiros nao aparecem apos estacionar")
	tortugo_car.elapsed = 0.0
	_load_room("restaurant",maps.restaurant.spawn)
	if restaurant_life.customers.size() != 5 or restaurant_life.couple.size() != 2:
		failures.append("Clientes ou casal ausentes no restaurante")
	if restaurant_life.chef.facing != Vector2.UP or restaurant_life.attendant.who != "atendente":
		failures.append("Equipe do restaurante incorreta")
	for sample in range(361):
		var state := restaurant_life.waiter_state(sample*0.1)
		if not can_walk(state.at*map_size):
			failures.append("Garcom atravessa mesa ou parede em %.1f: %s" % [sample*0.1,str(state.at)])
			break
	for index in range(2):
		if restaurant_life.couple_state(-1.0,index).visible:
			failures.append("Mesa reservada ocupada antes da chegada")
		for sample in range(90):
			var state := restaurant_life.couple_state(sample*0.1,index)
			if not can_walk(state.at*map_size):
				failures.append("Casal atravessa moveis antes de sentar: %d / %.1f" % [index,sample*0.1])
				break
		var seated := restaurant_life.couple_state(20.0,index)
		if not seated.seated or seated.at.distance_to(RestaurantLife.COUPLE_SEATS[index]) > 0.001:
			failures.append("Casal nao ocupa as cadeiras reservadas")
	restaurant_life.couple_elapsed = 12.0
	for service_time in [7.0,16.0,28.0]:
		restaurant_life.elapsed = service_time
		restaurant_life.update_scene()
	for table in restaurant_life.tables:
		if not table.burgers:
			failures.append("Hamburguer nao foi servido em uma das mesas")
	if not restaurant_life.waiter_state(0.0).at.is_equal_approx(restaurant_life.waiter_state(36.0).at):
		failures.append("Percurso do garcom nao fecha sem salto")
	if _valid_feet(restaurant_life.chef.position):
		failures.append("Personagem atravessa equipe do restaurante")
	# Entrar cedo no restaurante nao pode congelar a chegada do carro la fora.
	tortugo_car.elapsed = TortugoCar.PARKED-0.1
	tortugo_car.advance(0.2,Vector2.ZERO)
	if tortugo_car.elapsed < TortugoCar.PARKED:
		failures.append("Chegada externa congela ao entrar no restaurante")
	tortugo_car.elapsed = 0.0
	restaurant_life.couple_elapsed = -1.0
	restaurant_life.elapsed = 0.0
	_load_room("home",maps.home.spawn)
	if home_arrival.car_pose(0.0).at.x <= map_size.x or home_arrival.car_pose(HomeArrival.END_AT).at.x >= 0:
		failures.append("Onix nao chega e sai da rua da casa")
	for sample in range(251):
		var time := sample*0.1
		var pose := home_arrival.car_pose(time)
		if pose.at.x>map_size.x*0.02 and pose.at.x<map_size.x*0.98 and not can_walk(pose.at):
			failures.append("Onix saiu da rua da casa")
			break
		var state := home_arrival.woman_state(time)
		if time >= HomeArrival.WALK_AT and state.visible and not can_walk(state.at*map_size):
			failures.append("Mulher saiu da calcada na casa")
			break
		if state.heart and not home_arrival.car_pose(time).at.is_equal_approx(HomeArrival.STOP*map_size):
			failures.append("Onix partiu antes de terminar o coracao")
	if home_arrival.woman_state(HomeArrival.STOP_AT).visible or not home_arrival.woman_state(HomeArrival.HEART_AT+0.5).heart:
		failures.append("Ordem do desembarque e coracao incorreta")
	if home_arrival.woman_state(HomeArrival.GATE_AT).at.distance_to(HomeArrival.GATE) > 0.001:
		failures.append("Mulher nao chegou ao portao")
	home_arrival.elapsed = HomeArrival.HEART_AT+1.0
	home_arrival.update_woman()
	if not home_arrival.heart.visible or not home_arrival.woman.visible:
		failures.append("Coracao ou mulher invisivel na casa")
	home_arrival.elapsed = 0.0
	home_arrival.update_woman()
	_load_room("theater",maps.theater.spawn)
	if can_walk(Vector2(0.50,0.60)*map_size):
		failures.append("Personagem atravessa bloco de poltronas")
	var theater_paths := _reachable_cells()
	for destination: Vector2 in [Vector2(0.17,0.80),Vector2(0.50,0.915),Vector2(0.82,0.50)]:
		var reachable := false
		for point: Vector2 in theater_paths:
			if point.distance_to(destination*map_size) < map_size.y*0.025:
				reachable = true
				break
		if not reachable:
			failures.append("Corredor lateral do cinema inacessivel")
	_show_message(["Teste","Mensagem de teste"])
	if not dialog.visible:
		failures.append("Dialogo nao abriu")
	dialog.hide()
	_load_room("hall",maps.hall.spawn)
	if guests.size() != 6:
		failures.append("Sala principal precisa ter exatamente seis NPCs")
	for guest in guests:
		if not guest.visible or not guest.clapping:
			failures.append("NPC nao aplaude ao ver a visitante")
		if _valid_feet(guest.position):
			failures.append("Colisao do NPC ausente")
	var guest = guests[0]
	if guest.current_frame().y != guest.ROWS.find("clap"):
		failures.append("Palmas do NPC nao animam")
	guest.observe(guest.position+Vector2(map_size.y*3,0),map_size.y*1.1)
	if guest.clapping:
		failures.append("NPC aplaude sem ver a visitante")
	_load_room("library",maps.library.spawn)
	for npc in guests:
		if npc.visible or npc.clapping:
			failures.append("NPC aparece ou aplaude fora da sala principal")
	if gallery.visible:
		failures.append("Fotos aparecem fora da sala de jogos")
	_load_room("gaming",maps.gaming.spawn)
	var look_buttons: Array[Button] = []
	for child in gallery.get_children():
		if child is Button:
			look_buttons.append(child)
		if child is TextureRect:
			if not _fits_frame(child):
				failures.append("Foto da sala de jogos foi cortada ou deformada")
	if not look_buttons.is_empty():
		failures.append("Botoes indevidos sob os quadros")
	for i in range(3):
		player.position = Vector2(GAMING_POSITIONS[i],0.595)*map_size
		_update_nearby()
		transition_lock = 0
		var press := InputEventKey.new()
		press.physical_keycode = KEY_E
		press.keycode = KEY_E
		press.pressed = true
		_unhandled_input(press)
		if not dialog.visible or not dialog_photo.visible or dialog_photo.texture != photo_textures[i]:
			failures.append("Foto incorreta na interacao do quadro %d" % (i+1))
		if dialog_body.text != GAMING_PHRASES[i]:
			failures.append("Frase incorreta no quadro %d" % (i+1))
		_unhandled_input(press)
		if dialog.visible:
			failures.append("Foto nao fecha com E")
	_show_message(PAINTINGS[0])
	if dialog_photo.visible:
		failures.append("Foto indevida no dialogo comum")
	dialog.hide()
	_load_room("library",maps.library.spawn)
	var library_buttons: Array[Button] = []
	for child in library_gallery.get_children():
		if child is Button:
			library_buttons.append(child)
		if child is TextureRect:
			if not _fits_frame(child):
				failures.append("Foto da biblioteca foi cortada ou deformada")
	if not library_gallery.visible or gallery.visible or not library_buttons.is_empty():
		failures.append("Galeria da biblioteca incorreta")
	for i in range(3):
		player.position = Vector2(LIBRARY_POSITIONS[i],0.595)*map_size
		_update_nearby()
		transition_lock = 0
		var press := InputEventKey.new()
		press.physical_keycode = KEY_E
		press.keycode = KEY_E
		press.pressed = true
		_unhandled_input(press)
		if not dialog.visible or dialog_photo.texture != library_textures[i] or dialog_body.text != LIBRARY_PHRASES[i]:
			failures.append("Foto ou frase incorreta na biblioteca, quadro %d" % (i+1))
		_unhandled_input(press)
		if dialog.visible:
			failures.append("Foto da biblioteca nao fecha com E")
	_load_room("hall",maps.hall.spawn)
	if library_gallery.visible or gallery.visible:
		failures.append("Fotos aparecem na sala principal")
	if pond_life.visible:
		failures.append("Patos aparecem fora do jardim")
	_load_room("garden",maps.garden.spawn)
	if not pond_life.visible or not pond_life.is_processing():
		failures.append("Animacao do lago nao ativa no jardim")
	if PondLife.DUCK_ROUTES.size() != 8:
		failures.append("O lago precisa ter exatamente oito patos")
	for i in range(PondLife.DUCK_ROUTES.size()):
		if pond_life.duck_position(i,0).is_equal_approx(pond_life.duck_position(i,2)):
			failures.append("Pato nao se move")
		for sample in range(240):
			var position: Vector2 = pond_life.duck_position(i,sample*0.5)
			var uv := position/map_size
			if can_walk(position) or uv.x < 0.19 or uv.x > 0.81 or uv.y < 0.46 or uv.y > 0.90:
				failures.append("Pato saiu da agua")
	for sample in range(int(CinemaPeople.LOOP_SECONDS*10)):
		var state := cinema_people.couple_state(sample*0.1)
		if state.room.is_empty():
			continue
		_load_room(state.room,maps[state.room].spawn)
		if state.seated:
			continue # Os lugares reservados ficam sobre as poltronas, nao no corredor.
		var center: Vector2 = state.at*map_size
		var separation := map_size.y*0.033
		if not can_walk(center-Vector2(separation,0)) or not can_walk(center+Vector2(separation,0)):
			failures.append("Casal saiu do caminho no cinema")
	var first := cinema_people.couple_state(5.0)
	var repeated := cinema_people.couple_state(5.0+CinemaPeople.LOOP_SECONDS)
	if first.room != repeated.room or not first.at.is_equal_approx(repeated.at):
		failures.append("Trajeto do casal nao repete em loop")
	var audience := cinema_people.audience_positions()
	if audience.size() < 25:
		failures.append("Publico insuficiente nas poltronas")
	for seat in CinemaPeople.COUPLE_SEATS:
		for occupied in audience:
			if seat.distance_to(occupied) < 0.02:
				failures.append("Lugar reservado ao casal ocupado")
	if not cinema_people.couple_state(35).seated:
		failures.append("Casal nao senta junto depois de chegar")
	_load_room("hall",maps.hall.spawn)
	if cinema_people.visible:
		failures.append("Visitantes do cinema aparecem fora do cinema")
	if plaza_people.visible:
		failures.append("Grupo da praca aparece fora da praca")
	if tortugo_car.visible:
		failures.append("Onix aparece fora da praca do Tortugo")
	for person in tortugo_guests.people:
		if person.visible:
			failures.append("Passageiros aparecem fora da praca do Tortugo")
	for person in restaurant_life.actors:
		if person.visible:
			failures.append("Equipe ou clientes aparecem fora do restaurante")
	if home_arrival.visible or home_arrival.woman.visible or home_arrival.heart.visible:
		failures.append("Despedida da casa aparece fora do mapa")
	if failures.is_empty():
		print("SMOKE_TEST_OK: %d mapas, cinema, Tortugo, restaurante, equipe, garcom servindo e casal sentado." % maps.size())
	else:
		for failure in failures:
			push_error(failure)
	get_tree().quit(0 if failures.is_empty() else 1)

func _reachable_cells() -> Array[Vector2]:
	var step := map_size.y*0.012
	var origin: Vector2 = player.position
	var cells: Array[Vector2i] = [Vector2i.ZERO]
	var seen := {Vector2i.ZERO:true}
	var points: Array[Vector2] = [origin]
	var index := 0
	while index < cells.size():
		var cell := cells[index]
		index += 1
		for offset: Vector2i in [Vector2i.LEFT,Vector2i.RIGHT,Vector2i.UP,Vector2i.DOWN]:
			var next := cell+offset
			if seen.has(next):
				continue
			seen[next] = true
			var point := origin+Vector2(next)*step
			if _valid_feet(point):
				cells.append(next)
				points.append(point)
	return points

func _capture_preview() -> void:
	for argument in OS.get_cmdline_user_args():
		if argument.begins_with("--room="):
			var id := argument.trim_prefix("--room=")
			if maps.has(id):
				_load_room(id,maps[id].spawn)
	for argument in OS.get_cmdline_user_args():
		if argument.begins_with("--home-time=") and room == "home":
			home_arrival.elapsed = clampf(float(argument.trim_prefix("--home-time=")),0,HomeArrival.END_AT)
			home_arrival._update_pose()
			home_arrival.update_woman()
		if argument.begins_with("--car-time=") and room in ["tortugo","restaurant"]:
			tortugo_car.elapsed = clampf(float(argument.trim_prefix("--car-time=")),0.0,TortugoCar.FINISHED)
			tortugo_car._update_pose()
			tortugo_guests.update_people(tortugo_car.elapsed)
		if argument.begins_with("--restaurant-time=") and room == "restaurant":
			restaurant_life.elapsed = float(argument.trim_prefix("--restaurant-time="))
		if argument.begins_with("--arrival-time=") and room == "restaurant":
			restaurant_life.couple_elapsed = float(argument.trim_prefix("--arrival-time="))
		if argument.begins_with("--couple-time=") and room in ["cinema_hall","theater"]:
			cinema_people.elapsed = float(argument.trim_prefix("--couple-time="))
			cinema_people.set_process(false)
			cinema_people.update_couple()
			var state := cinema_people.couple_state(cinema_people.elapsed)
			if state.room == room:
				player.position = (Vector2(0.18,0.45) if state.seated else state.at+Vector2(0,0.08))*map_size
				_layout()
		if argument.begins_with("--photo=") and room in ["gaming","library"]:
			var index := int(argument.trim_prefix("--photo="))-1
			if index >= 0 and index < 3:
				var positions := GAMING_POSITIONS if room == "gaming" else LIBRARY_POSITIONS
				player.position = Vector2(positions[index],0.64)*map_size
				_layout()
				_show_photo(room,index)
		if argument == "--gallery" and room in ["gaming","library"]:
			player.position = Vector2(0.50,0.68)*map_size
			_layout()
			world.scale = Vector2.ONE * ((get_viewport_rect().size.x-24)/map_size.x)
			world.position = Vector2(12,180)
	set_physics_process(false)
	restaurant_life.update_scene()
	for i in range(70):
		await get_tree().process_frame
	await RenderingServer.frame_post_draw
	var error := get_viewport().get_texture().get_image().save_png("res://preview-%s.png" % room)
	print("PREVIEW: ",room," / resultado ",error)
	get_tree().quit(error)


