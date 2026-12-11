extends "res://scripts/character_sprite.gd"
## Convidado do museu: olha para a visitante e bate palmas quando ela passa.

var clapping := false

func observe(target: Vector2, sight_distance: float) -> void:
	var offset := target-position
	clapping = visible and offset.length() <= sight_distance
	if clapping:
		show_emote("clap",0.3)
	elif not offset.is_zero_approx():
		facing = offset
	queue_redraw()
