#!/usr/bin/env python3
"""color_palette - Generate color palettes (complementary, analogous, triadic, shades)."""
import sys, colorsys

def hex_to_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0,2,4))

def rgb_to_hex(r, g, b):
    return f"#{int(r):02x}{int(g):02x}{int(b):02x}"

def rgb_to_hsl(r, g, b):
    return colorsys.rgb_to_hls(r/255, g/255, b/255)

def hsl_to_rgb(h, l, s):
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return int(r*255), int(g*255), int(b*255)

def complementary(h, l, s):
    return [((h + 0.5) % 1.0, l, s)]

def analogous(h, l, s):
    return [((h + d) % 1.0, l, s) for d in (-0.083, 0.083, -0.167, 0.167)]

def triadic(h, l, s):
    return [((h + d) % 1.0, l, s) for d in (0.333, 0.667)]

def shades(h, l, s, n=5):
    return [(h, l * (i / n), s) for i in range(1, n + 1)]

def preview(hex_color):
    r, g, b = hex_to_rgb(hex_color)
    return f"\033[48;2;{r};{g};{b}m    \033[0m {hex_color}"

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: color_palette.py <HEX> [complementary|analogous|triadic|shades]"); return
    color = args[0]
    mode = args[1] if len(args) > 1 else 'all'
    r, g, b = hex_to_rgb(color)
    h, l, s = rgb_to_hsl(r, g, b)
    print(f"Base: {preview(color)}")
    palettes = {'complementary': complementary, 'analogous': analogous, 'triadic': triadic, 'shades': shades}
    if mode == 'all': targets = palettes
    else: targets = {mode: palettes[mode]}
    for name, fn in targets.items():
        colors = fn(h, l, s)
        print(f"\n{name.title()}:")
        for ch, cl, cs in colors:
            cr, cg, cb = hsl_to_rgb(ch, cl, cs)
            print(f"  {preview(rgb_to_hex(cr, cg, cb))}")

if __name__ == '__main__': main()
