extends "res://scripts/character_sprite.gd"
## Protagonista controlada pela pessoa que joga; parada, ela demonstra emoções.

const REST_BEFORE_EMOTE := 5.0
const REST_EMOTES := ["happy","wink","shy","love","laugh","kiss"]
var rest := 0.0
var next_emote := 0

func _process(delta: float) -> void:
	rest = 0.0 if walking else rest+delta
	if rest > REST_BEFORE_EMOTE:
		rest = 0.0
		facing = Vector2.DOWN
		show_emote(REST_EMOTES[next_emote])
		next_emote = (next_emote+1)%REST_EMOTES.size()
	queue_redraw()
