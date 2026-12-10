extends Node2D
## Personagem feminina em pixel art; position representa os pés.

var walking := false
var facing := Vector2.DOWN
var elapsed := 0.0
var pixel_size := 3.0

const FRONT := [
	".....hhhhhh.....",
	"....hllllllh....",
	"...hllllllllh...",
	"...hllssssllh...",
	"...hswessewsh...",
	"...hssssssssh...",
	"...hpsssssphh...",
	"...hlssmmsslh...",
	"...hllssssllh...",
	"...hllbbbbllh...",
	"...slbbbbbbhs...",
	"...sbbbbbbbbs...",
	"...sbbbbbbbbs...",
	"....bbbbbbbb....",
	"....dddddddd....",
	"...bbbbbbbbbb...",
	"...bbbbbbbbbb...",
	".....ss..ss.....",
	".....ss..ss.....",
	".....kk..kk.....",
]
const BACK := [
	".....hhhhhh.....",
	"....hllllllh....",
	"...hllllllllh...",
	"...hllhllhllh...",
	"...hllhllhllh...",
	"...hllhllhllh...",
	"...hllhllhllh...",
	"...hllhllhllh...",
	"...hllhllhllh...",
	"...hllhllhllh...",
	"...shllllllhs...",
	"...sbbbbbbbbs...",
	"...sbbbbbbbbs...",
	"....bbbbbbbb....",
	"....dddddddd....",
	"...bbbbbbbbbb...",
	"...bbbbbbbbbb...",
	".....ss..ss.....",
	".....ss..ss.....",
	".....kk..kk.....",
]
const COLORS := {
	"h": Color("c58d38"), "l": Color("f8d978"), "s": Color("ffe2cf"),
	"w": Color("ffffff"), "e": Color("268de0"), "p": Color("f4b4ac"),
	"m": Color("c47678"), "b": Color("72b8e5"),
	"d": Color("4286b9"), "k": Color("4c3742")
}

func _process(delta: float) -> void:
	elapsed += delta
	queue_redraw()

func _draw() -> void:
	draw_set_transform(Vector2.ZERO, 0, Vector2(pixel_size, pixel_size))
	draw_ellipse_shadow()
	var sprite: Array = BACK if facing.y < -0.3 else FRONT
	var bob := -1.0 if walking and sin(elapsed * 16.0) > 0 else 0.0
	for y in range(sprite.size()):
		var row: String = sprite[y]
		for x in range(row.length()):
			var key := row.substr(x, 1)
			if not COLORS.has(key):
				continue
			var shift := 0.0
			if walking and y >= sprite.size() - 3:
				shift = sin(elapsed * 16.0) * (1.0 if x < 8 else -1.0)
			draw_rect(Rect2(Vector2(x - 8, y - sprite.size() + bob + shift), Vector2.ONE), COLORS[key])
	draw_set_transform(Vector2.ZERO)

func draw_ellipse_shadow() -> void:
	var points := PackedVector2Array()
	for i in range(20):
		var angle := TAU * i / 20.0
		points.append(Vector2(cos(angle) * 6.5, sin(angle) * 1.8))
	draw_colored_polygon(points, Color(0, 0, 0, 0.28))
