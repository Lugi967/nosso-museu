shader_type canvas_item;
// Acabamento da câmera: brilho suave em volta das luzes, sombras frias,
// altas luzes quentes e vinheta discreta.
uniform sampler2D screen : hint_screen_texture, repeat_disable, filter_linear_mipmap;
uniform float bloom = 0.55;
uniform float vignette = 0.40;
void fragment() {
	vec3 base = textureLod(screen, SCREEN_UV, 0.0).rgb;
	vec3 halo = vec3(0.0);
	for (int level = 2; level < 6; level++) {
		halo += max(textureLod(screen, SCREEN_UV, float(level)).rgb - vec3(0.52), vec3(0.0));
	}
	vec3 color = base + halo * 0.25 * bloom * (1.0 - base * 0.6);
	float light = dot(color, vec3(0.30, 0.59, 0.11));
	color = mix(color * vec3(0.92, 0.95, 1.10), color * vec3(1.05, 1.01, 0.94), smoothstep(0.15, 0.75, light));
	color = mix(vec3(light), color, 1.10);
	float edge = smoothstep(0.45, 1.05, length((UV - 0.5) * vec2(1.25, 1.15)) * 1.25);
	COLOR = vec4(mix(color, vec3(0.03, 0.02, 0.07), edge * vignette), 1.0);
}
