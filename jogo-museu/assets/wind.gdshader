shader_type canvas_item;
// Vento: a copa balança um pixel inteiro, em ondas; o tronco fica parado.
uniform float top;
uniform float tall;
uniform float phase;
void fragment() {
	float row = floor(UV.y / TEXTURE_PIXEL_SIZE.y) - top;
	float height = 1.0 - row / tall;
	float gust = sin(TIME * 1.1 + phase) + 0.6 * sin(TIME * 2.3 + phase * 1.7 + row * 0.10);
	float shift = height > 0.30 ? floor(gust * height * 0.75 + 0.5) : 0.0;
	vec2 blown = UV + vec2(shift, 0.0) * TEXTURE_PIXEL_SIZE;
	COLOR = texture(TEXTURE, blown);
	NORMAL_MAP = texture(NORMAL_TEXTURE, blown).rgb;
}
