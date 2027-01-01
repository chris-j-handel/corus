#!/usr/bin/env python3
# v27: the rule "the same three moves" goes out of the film. A caption, lesson five, lesson fifteen and her own telling now say what holds of each of her
# 440 numbered moves on the film's own record: she goes across from one radius to the next, with a stitch at each crossing. The film's description names it
# an animation.
# usage: patch_three.py <v26 file> <out file> <was/now json>
import sys, json
s = open(sys.argv[1], encoding='utf-8').read(); pairs = []
def rep(old, new, where=None, n=1):
    global s
    c = s.count(old); assert c == n, (c, old[:90]); s = s.replace(old, new)
    if where: pairs.append([where, old, new])
rep("Lap after lap it is the same three moves: along a radius, across the first spiral, along the next radius, with a stitch at each crossing, and on around the web.",
    "Lap after lap she goes across from radius to radius, with a stitch at each crossing, and on around the web.", 'Caption, Sticky spiral', 2)   # the caption, and its place in the list that gives each caption her line
rep("From the rim inward she lays the sticky spiral with the same three moves: along a radius, across the first spiral, along the next radius, with a stitch at each crossing.",
    "From the rim inward she lays the sticky spiral across from radius to radius, with a stitch at each crossing.", 'Lesson 5, A now with each stitch')
rep("Lap after lap it was the same three moves: along, across, along, and a stitch at each crossing.", "Lap after lap I went across from radius to radius, with a stitch at each crossing.", 'Her telling, as done')
rep("Lap after lap it is the same three moves: along, across, along, and a stitch at each crossing.", "Lap after lap I go across from radius to radius, with a stitch at each crossing.", 'Her telling, as now')
rep("Lap after lap, the same three moves: along, across, along, and a stitch at each crossing.", "Lap after lap, across from radius to radius, with a stitch at each crossing.", 'Her telling, as aimed at')
rep("Along, across, along, and a stitch at each crossing.", "Across from radius to radius, and a stitch at each crossing.", 'Her story', 2)
rep("at 1&times; the bright word goes along, across, along with each stitch.", "at 1&times; the bright word goes with each step of hers.", 'Lesson 15, Along, across, around')
rep("of the six, of her three moves and of the two cues", "of the six, of her track by move and of the two cues", 'Lessons, closing note')
rep("By move: her track in the hues of its three moves.", "By move: her track in the hues of along, across and around.")
rep("Aiming a self-interest universe: an animated simulation of a garden spider spinning an orb web and catching prey with it.",
    "Aiming a self-interest universe: an animation of a garden spider spinning an orb web and catching prey with it.", "The film's description")
old = "its 26th version, of 29 December 2026 (UTC). Its rows, its drawing and its 441 nows are as in each version before it. This version&rsquo;s are: its title and subtitle set in a box, her introduction and her closing, and its opening with each setting on."
new = "its 27th version, of 29 December 2026 (UTC). Its rows, its drawing and its 441 nows are as in each version before it. This version&rsquo;s is a wording: a caption, lessons five and fifteen and her telling now say that she goes across from radius to radius. On the film&rsquo;s own web that holds of each of her 440 numbered moves."
rep(old, new, 'Sources, Which film this is')
assert 'three moves' not in s and 'along, across, along' not in s.lower(), (s.count('three moves'), s.lower().count('along, across, along'))
open(sys.argv[2], 'w', encoding='utf-8').write(s); json.dump(pairs, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('written', sys.argv[2], len(s), 'chars;', len(pairs), 'was/now pairs')
