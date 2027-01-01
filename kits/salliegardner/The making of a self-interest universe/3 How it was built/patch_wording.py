#!/usr/bin/env python3
"""v19: the method's wording. The film's captions, her story and the lessons say what is and what is not, with then, none and all,
between, along, across and around; words of how often, how likely and how many are kept under Sources with their papers.
  - a step from one support to the next is across everywhere in the film (the captions and her story said across, By move said between);
    between stays the word for where a thing is with one on each side;
  - twelve captions, five lines of her story and seven lessons lose their more-or-less words;
  - three loosely worded sentences of lesson thirteen are said exactly.
Built on the v18 page. The pictures are as in v18 but for the middle word of By move's key."""
import re, html, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/orbweb_test/index_v18_backup.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()
WAS_NOW = []


def rep(a, b, n=1, where=None):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:90])
    s = s.replace(a, b)
    if where:
        WAS_NOW.append((where, a, b))


# ---------------------------------------------------------------- captions (each stands twice: as the caption, and as the key of her story's line)
rep("paying out a second line much longer than the gap: it hangs slack.", "paying out a second line, longer than the gap: it hangs slack.", 2, 'Caption, Hub')
rep("That is one path, the one most often told. Spiders recorded in the laboratory came to their first hub by many routes.",
    "That is one path, the one told. Spiders recorded in the laboratory came to their first hub by paths other-than this one.", 2, 'Caption, Hub')
rep("then walks out along the radius above it, a few steps along the rim, and ties on a thread.", "then walks out along the radius above it, on along the rim, and ties on a thread.", 2, 'Caption, Rim and radii')
rep("Each new radius goes in just below the last, left then right", "Each new radius goes in next below the last, left then right", 2, 'Caption, Rim and radii')
rep("With the last radius in, she winds a few tight laps at the hub.", "With the last radius in, she winds tight laps at the hub.", 2, 'Caption, First spiral')
rep("Next the sticky spiral comes in along it: for a while both are on the web.", "Next the sticky spiral comes in along it: both are on the web, then the first is not.", 2, 'Caption, First spiral')
rep("bites out the tangled centre and lays it anew with a few lines…", "bites out the tangled centre and lays it anew…", 2, 'Caption, Completing the hub')
rep("Its tremor runs in along the radii beside it, far faster than drawn here, and she faces it.", "Its tremor runs in along the radii beside it, faster than it is drawn here, and she faces it.", 2, 'Caption, The web at work')
rep("Then two or three sharp tugs on the radii.", "Then sharp tugs on the radii.", 2, 'Caption, The web at work')
rep("She faces up and climbs: in this species climbing was measured at about half the speed of running down.", "She faces up and climbs: in this species climbing is slower than running down.", 2, 'Caption, The web at work')
rep("Insects often escape from an orb web before the spider reaches them.", "Not all that an orb web stops are held until the spider comes.", 2, 'Caption, The web at work')
rep("Tomorrow she will likely take the web down, eat the silk, and web again, often on the old rim threads.", "Then she takes the web down, eats the silk, and webs again, on old rim threads or on new.", 2, 'Caption, The web at work')

# ---------------------------------------------------------------- her story
rep("One route to a first hub. They say my kind has many.", "One route to a first hub, the one told. They say my kind has others.", 1, 'Her story')
rep("Two or three sharp tugs. I feel for what comes back.", "Sharp tugs. I feel for what comes back.", 1, 'Her story')
rep("Another, above me. I face up and climb, half as fast.", "Another, above me. I face up and climb, slower than I run down.", 1, 'Her story')
rep("It tears free before I come to it. They often do.", "It tears free before I come to it. Not all are held.", 1, 'Her story')
rep("Tomorrow I will likely take this web down, eat the silk, and web again, often on the old rim threads.", "Then I take this web down, eat the silk, and web again, on old rim threads or on new.", 1, 'Her story')

# ---------------------------------------------------------------- lessons
rep("In the path shown here, the one most often told, a second, slack line", "In the path shown here, the one told, a second, slack line", 1, 'Lesson 2')
rep("For a while both spirals are on the web together: the sticky one comes in along the first", "Both spirals are on the web together, then the first is not: the sticky one comes in along the first", 1, 'Lesson 4')
rep("<b>Watch</b> Tomorrow she will likely take the web down, eat the silk and web again, often on the old rim threads.", "<b>Watch</b> Then she takes the web down, eats the silk and webs again, on old rim threads or on new.", 1, 'Lesson 9')
rep("The spiral and its numbers are with one web, for a day. The rim threads go on to the next web, and some of the silk comes back as silk.",
    "The spiral and its numbers are with one web, then are not. The rim threads go on to the next web, and eaten silk is found again in later silk.", 1, 'Lesson 9')
rep("with those folds a number rings on for only 2, 4, 6 or a few more nows.", "with those folds a number rings on for an even number of nows other-than 26, from 2 to 32.", 1, 'Lesson 13')
rep("After a long stretch with no prime many ring at full strength and the beating is thick; the next prime thins it.",
    "Each number tied since the last prime rings at full strength; after a stretch with no prime the beating is thick, and the next prime thins it.", 1, 'Lesson 13')
rep("The far side with 440 is heard only near the waist, with few primes between it and now.", "The far side with 440 rings at full strength only by the waist, from 217 to 223, with no prime between it and now.", 1, 'Lesson 13')
rep("The two before are filled dots just behind her on the thread she is laying", "The two before are filled dots behind her on the thread she is laying", 1, 'Lesson 14')

# ---------------------------------------------------------------- along, across, around: one word for one step
rep("MVW=['along','between','around']", "MVW=['along','across','around']")
rep("<li><h3>Along, between, around</h3>", "<li><h3>Along, across, around</h3>", 1, 'Lesson 15, title')
rep('<span class="m1">Along</span> is each step on a line toward the hub or away from it, a radius above all. <span class="m2">Between</span> is each step from one support to the next: stem to stem',
    '<span class="m1">Along</span> is each step on a line toward the hub or away from it. <span class="m2">Across</span> is each step from one support to the next, over what is between them: stem to stem', 1, 'Lesson 15')
rep("at 1&times; the bright word goes along, between, along with each stitch.", "at 1&times; the bright word goes along, across, along with each stitch.", 1, 'Lesson 15')
rep("A stitch of either spiral has one step between, and 26 stitches go once around. Out on the web no single step is around: there around is what along and between add up to, lap after lap. In the sticky spiral each step is along or is between. Laying the rim and radii all three are in her path. With the web at work each step is along: a dash out on one radius and home on it.",
    "A stitch of either spiral has one step across, and 26 stitches go once around. Out on the web none of her steps is around: there around is what along and across add up to, lap after lap. In the sticky spiral all her steps are along or across. Laying the rim and radii all three are in her path. With the web at work all her steps are along and none at all is across or around: a dash out on one radius and home on it.", 1, 'Lesson 15')

# ---------------------------------------------------------------- sources
rep('and <span class="m2">between</span> out on the web. Each named move has the family of most of its length: 19 are along, among them out and in along the radius; 8 are between, among them across the gap, along the rim and across the first spiral; one is around, around the hub.',
    'and <span class="m2">across</span> out on the web. Each named move has the family of most of its length: 19 are along, among them out and in along the radius; 8 are across, among them across the gap, along the rim and across the first spiral; one is around, around the hub. Between is no move of hers: in this film it is the word for where a thing is with one on each side, as each sticky piece is between two radii.')
rep("First line, all between; Hub, 63.5 along and 36.5 between; Rim and radii, 81.6 along, 15.3 between and 3.1 around; First spiral, 46.5, 51.7 and 1.8; Sticky spiral, 44.1 along and 55.9 between;",
    "First line, all across; Hub, 63.5 along and 36.5 across; Rim and radii, 81.6 along, 15.3 across and 3.1 around; First spiral, 46.5, 51.7 and 1.8; Sticky spiral, 44.1 along and 55.9 across;")
rep("The lessons say what is and what is not; each measure taken on the film&rsquo;s own web is kept here, at its entry.",
    "The lessons, the captions and her story say what is and what is not, with then, none and all, between, along, across and around. Each measure taken on the film&rsquo;s own web is kept here, at its entry, and so is each word of how often, how likely or how many, with its paper.")

m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
assert len(html.unescape(m.group(1))) < 600
open(DST, 'w', encoding='utf-8').write(s)
print('written', len(s), 'characters;', len(WAS_NOW), 'was-and-now pairs')
if len(sys.argv) > 3:
    import json
    json.dump(WAS_NOW, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
