#!/usr/bin/env python3
"""subtitles.json -> styled ASS (Cardo 44px, bottom centre, dark plate)."""
import json, sys
cues = json.load(open(sys.argv[1]))
def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"
hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Sub,Cardo,44,&H00C8E6F3,&H00C8E6F3,&H730A0D14,&H00000000,0,0,0,0,100,100,0,0,3,10,0,2,200,200,96,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
out = [hdr]
for c in cues:
    out.append(f"Dialogue: 0,{ts(c['start'])},{ts(c['end'])},Sub,,0,0,0,,{'\\N'.join(c['lines'])}\n")
open(sys.argv[2], "w").write("".join(out))
