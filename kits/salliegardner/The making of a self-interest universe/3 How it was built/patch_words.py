#!/usr/bin/env python3
"""v13: the film's words, reviewed. No drawing, sound or timing is touched: only words a reader meets.
Four tests, the partner's own: no fixed things, no clock, no cause-and-effect explaining, and no naming of a thing for what it is
said to serve (scaffold, walkway, bridge, provisional). A paper's own measure or name goes on whole, said as the paper's.
Built on the v12 page. Every replacement is written to words_record.json as was / now."""
import json, html, re, sys

SRC = '/home/claude/orbweb_test/index_v12_backup.html'
DST = '/home/claude/orbweb/index.html'
REC = '/home/claude/orbweb_build/words_record.json'
s = open(SRC, encoding='utf-8').read()
rec, bad = [], []

CLS = {'F': 'a fixed thing', 'C': 'a clock', 'E': 'cause and effect', 'S': 'named for what it serves', 'N': 'naming'}


def plain(x):
    x = re.sub(r'<[^>]+>', ' ', x)
    x = html.unescape(x).replace('\\u2019', '\u2019').replace('\\u00b7', '\u00b7').replace("\\'", "'")
    return re.sub(r'\s+', ' ', x).strip(" '\"")


def rep(cls, where, old, new, n=1, record=True, was=None, now=None):
    global s
    c = s.count(old)
    if c != n:
        bad.append((where, c, n, old[:100]))
        return
    s = s.replace(old, new)
    if record:
        rec.append({'what': CLS[cls], 'where': where, 'was': plain(was or old), 'now': plain(now or new)})


def cap(cls, old, new, where='Caption'):
    """a caption: once in the film's script, once as the key of her line"""
    global s
    o1, n1 = old.replace("'", "\\'"), new.replace("'", "\\'")
    a, b = "'" + o1 + "'", '["' + old + '",'
    ca, cb = s.count(a), s.count(b)
    if ca != 1 or cb != 1:
        bad.append((where, (ca, cb), (1, 1), old[:100]))
        return
    s = s.replace(a, "'" + n1 + "'").replace(b, '["' + new + '",')
    rec.append({'what': CLS[cls], 'where': where, 'was': old, 'now': new})
    if len(new) > len(old) + 12:
        print('  longer caption by', len(new) - len(old), ':', new[:70])


def voice(cls, old, new):
    global s
    a = ',"' + old + '"]'
    if s.count(a) != 1:
        bad.append(('Her story', s.count(a), 1, old[:100]))
        return
    s = s.replace(a, ',"' + new + '"]')
    rec.append({'what': CLS[cls], 'where': 'Her story', 'was': old, 'now': new})
    if len(new) > len(old) + 8:
        print('  longer story line by', len(new) - len(old), ':', new[:70])


# ============================================================ the page's description and picture label
D = 'Page description (for search)'
rep('S', D, 'an animated simulation of a garden spider building an orb web and catching prey in it.',
    'an animated simulation of a garden spider spinning an orb web and catching prey with it.')
rep('C', D, 'Play, scrub, change speed,', 'Play, scrub, change pace,')
rep('C', D, 'a coil of its count,', 'a coil of its nows,')
rep('F', D, 'or holds each number until its radius is tied again.', 'or each number rings on until its radius is tied again.')
rep('C', D, 'a side panel counts each stitch as a now box', 'a side panel shows each stitch as a now box')
rep('S', 'Picture description (screen readers)',
    'Animation of a spider building an orb web between two plant stems, then catching prey in it',
    'Animation of a spider spinning an orb web between two plant stems, then catching prey with it')

# ============================================================ header, script heading, now box
rep('S', 'Stage name', '<span id="stgn">Bridge line</span>', '<span id="stgn">First line</span>', record=False)
rep('N', 'Script view, heading', 'touch a line to go there', 'touch a line and the film goes to it')
rep('N', 'Now box', 'Reading the sheet&rsquo;s rows&hellip;', 'Bringing in the sheet&rsquo;s rows&hellip;')
rep('C', 'Now box', 'Out runs down the count and back runs up it.', 'Out runs down the numbers and back runs up them.')
rep('C', 'Now box', 'How a now is counted is under Sources.', 'How a now has its number is under Sources.')
rep('N', 'Now box', 'Touch a sticky thread on the web to read its nearest crossing.',
    'Touch a sticky thread on the web and its nearest crossing shows here.')

# ============================================================ lessons
rep('C', 'Lessons, heading', '<h2>Twelve things to watch</h2>', '<h2>Things to watch, in order</h2>')
rep('E', 'Lessons, opening',
    'An orb web is a surface that catches what touches it and carries word of the touch to one place, the hub. Each step below names what to watch her do, and what the count on the surface shows. The button opens the film there.',
    'An orb web is a surface: what touches it sticks, and the touch goes along the radii to the hub. Each step below names what to watch her do, and what the numbers on the surface show. The button opens the film with that moment.')
rep('C', 'Lesson 1', 'A surface starts as one line between two holds. Nothing is counted yet.',
    'A surface opens as one line between two stems. No stitch has a number yet.')
rep('F', 'Lesson 2', 'In the textbook path shown here, a second, slack line is drawn down into a Y. The fork of the Y becomes the hub.',
    'In the path shown here, the one most often told, a second, slack line hangs as a V and is pulled into a Y. The fork of the Y becomes the hub.')
rep('F', 'Lesson 2', 'Every line laid from here on runs to this point or around it, and this is where she will wait.',
    'Each line laid next goes to this point or around it, and she waits here.')
rep('S', 'Lesson 3', 'Each radius goes from the hub out to the frame, into the widest gap she can feel.',
    'Each radius goes from the hub out to the rim, into the widest gap she feels.')
rep('E', 'Lesson 3',
    'This film&rsquo;s web gets 26 radii. They are the straight ways between hub and rim: her runs follow them, and so do the tremors that reach her.',
    'This film&rsquo;s web has 26 radii, the straight ways between hub and rim. Her runs go along them, and the tremors coming to her go along them too.')
rep('S', 'Lesson 4, title', '<h3>A spiral to walk on</h3>', '<h3>A first spiral</h3>')
rep('F', 'Lesson 4', 'she lays a wide first spiral, one stitch on every radius.</p><p><b>On the surface</b>',
    'she lays a wide first spiral, one stitch on each radius.</p><p><b>On the surface</b>',
    was='From the hub out to the rim she lays a wide first spiral, one stitch on every radius.',
    now='From the hub out to the rim she lays a wide first spiral, one stitch on each radius.')
rep('S', 'Lesson 4',
    'It ties each radius to the next and gives her a way across. For a while both spirals are on the web together: the sticky one travels in along the first and takes its place, stretch by stretch.',
    'It ties each radius to the next, and she walks across on it. For a while both spirals are on the web together: the sticky one comes in along the first, and the first is taken up stretch by stretch.')
rep('C', 'Lesson 5, title', '<h3>The count</h3>', '<h3>A now with each stitch</h3>')
rep('F', 'Lesson 5', 'along the next radius, with a stitch at every crossing.</p>', 'along the next radius, with a stitch at each crossing.</p>',
    was='… along the next radius, with a stitch at every crossing.', now='… along the next radius, with a stitch at each crossing.')
rep('E', 'Lesson 5',
    'Odd and even crossings alternate from one radius to the next, so every prime but 2 sits on every other radius: the yellow diamonds.',
    'Odd and even crossings alternate from one radius to the next: each prime but 2 is on one of the 13 radii of odd crossings. The yellow diamonds are the primes.')
rep('C', 'Lesson 5, button', '>Show the count</button>', '>Show the nows</button>')
rep('F', 'Lesson 6', 'She settles head down at the hub with her feet on the radii, and waits for one of them to tremble.',
    'She is head down at the hub with her feet on the radii, waiting for one of them to tremble.')
rep('C', 'Lesson 6',
    'The count is at 0. Whatever touches the sticky spiral hangs between two radii, one carrying odd crossings and one even, and its tremor comes in along those two.',
    'Now is 0. A thing touching the sticky spiral hangs between two radii, one with odd crossings and one with even, and its tremor comes in along those two.')
rep('N', 'Lesson 7', 'A fly lands. She turns to face it, tugs the radii,', 'A fly touches the web. She faces it, tugs the radii,')
rep('C', 'Lesson 7',
    'The first fly hangs at crossing 92, an other-than prime, and the second at 79, a prime. Out runs down the count on one radius, and back runs up it.',
    'The first fly hangs by crossing 92, an other-than prime, and the second by 79, a prime. Out runs down the numbers on one radius, and back runs up them.')
rep('F', 'Lesson 8', 'Touch any sticky thread of the finished web.', 'Touch any sticky thread of the whole web.')
rep('N', 'Lesson 8', 'The now box reads the nearest crossing, the two radii that carry the touch to the hub light up,',
    'The now box shows the nearest crossing, the two radii taking the touch to the hub light up,')
rep('F', 'Lesson 8, button', '>Show the finished web</button>', '>Show the whole web</button>')
rep('S', 'Lesson 9, title', '<h3>Taken down, built again</h3>', '<h3>Taking down, webbing again</h3>')
rep('C', 'Lesson 9',
    'Tomorrow she will likely take the web down, eat the silk and build again, often on the old frame. The film&rsquo;s last seconds fade what is eaten and leave the frame.',
    'Tomorrow she will likely take the web down, eat the silk and web again, often on the old rim threads. The film&rsquo;s last moments fade what is eaten, and the rim threads go on.')
rep('E', 'Lesson 9',
    'The spiral and its count last a day. The frame is used again, and some of the silk comes back as silk. Each new web is spun afresh, so its crossings, and the primes among them, fall where that web&rsquo;s own radii and spacing put them.',
    'The spiral and its numbers are with one web, for a day. The rim threads go on to the next web, and some of the silk comes back as silk. Each next web is spun afresh: its crossings, and the primes among them, are with that web&rsquo;s own radii and spacing.')
rep('F', 'Lesson 9, button', '>Show what goes and what stays</button>', '>Show what goes and what goes on</button>')
rep('N', 'Lesson 10', '<p><b>Read</b> The flat web can be read a second way: as a look straight down a tube of one width.',
    '<p><b>See</b> The flat web can be seen a second way: as a look straight down a tube of one width.')
rep('N', 'Lesson 10, picture description', 'and the crossings of one radius stand in a straight line along the wall.',
    'and the crossings of one radius are in a straight line along the wall.')
rep('E', 'Lesson 10',
    'Each radius becomes a straight line along the wall, so the crossings on it stand one behind another, 26 apart in the count for lap after lap. The first spiral runs up the tube toward the eye; at the rim she turns, and the sticky spiral runs back down, coiling the same way. Laps evenly spaced on the web close up toward the eye. Both readings fit the same drawing.',
    'Each radius becomes a straight line along the wall: the crossings on it are one behind another, 26 apart in number, lap after lap. The first spiral runs up the tube toward the eye; at the rim she folds inward, and the sticky spiral runs back down, coiling the same way. Laps evenly spaced on the web come closer together toward the eye. Both ways of seeing fit the one drawing.')
rep('N', 'Lesson 10, button', '>Show the turn at the rim</button>', '>Show the fold at the rim</button>')
rep('C', 'Lesson 11',
    'A number sounds at that many cycles a second, raised by octaves until it can be heard, so the count ends on 440, the standard A that orchestras tune by. Nought is silent.',
    'A number n sounds as n swings to each single swing of 1, raised by octaves until it is heard: 440 is the A that orchestras tune to. Nought is silent.')
rep('C', 'Lesson 11',
    'In the low rows the five neighbours are a chord: 4, 5, 6 and 7 are the tones of the natural seventh. As the count climbs they close up, and from 110 on they are one note beating once a second. Now and its far side with 440 move against each other and meet at 220, the waist. Even numbers sound round, odd ones hollow, and a prime rings. Step one now at a time, or touch a thread, and its row is held.',
    'In the low rows the five numbers of a row are a chord: 4, 5, 6 and 7 are the tones of the natural seventh. As the numbers climb the five come closer, and from 110 on they are one note, beating once with each swing of 1. Now and its far side with 440 come toward each other and are one at 220, the waist. Even numbers sound round, odd ones hollow, and a prime chimes. Step one now at a time, or touch a thread, and its row sounds on.')
rep('C', 'Lesson 11, button', '>Hear the count begin</button>', '>Hear the nows open</button>')
rep('C', 'Lesson 12, title', '<h3>Four pictures, one clock</h3><p><b>Watch</b>', '<h3>Four pictures, one now</h3><p><b>Watch</b>',
    was='Four pictures, one clock', now='Four pictures, one now')
rep('C', 'Lesson 12',
    'Side by side with the web run three other pictures of the same moment. The count&rsquo;s coil sets the nows on a spiral of square roots: now n stands &radic;n from the middle, each step one unit long. The tube is the tenth lesson running live, with her as an open ring on its wall. The score is the eleventh written out: now across, pitch up, a line at the row that sounds. Where there is not room for all three, Next brings them one at a time.',
    'Side by side with the web go three other pictures of the same moment. The coil of nows sets them on a spiral of square roots: now n is &radic;n from the middle, each step one unit long. The tube is the tenth lesson going live, with her as an open ring on its wall. The score is the eleventh written out: now across, pitch up, a line at the row that sounds. With room for fewer than three, Next brings them one at a time.')
rep('C', 'Lesson 12',
    'On the web the sticky spiral&rsquo;s count is laid from the rim inward; on the coil the same count runs from the middle out, bright as far as it is laid. The diamond is the now and the ring its far side with 440, which comes in from the rim as she does; they meet at 220. The dotted line passes through 296 and 414, the nearest any two of the 440 points come to standing in line with the middle: 118 steps and one turn apart, 0.0001&deg; off. The short ticks mark every sixteenth now from 1; no two of them stand in line.',
    'On the web the sticky spiral&rsquo;s nows go from the rim inward; on the coil the same nows go from the middle outward, bright as far as they are laid. The diamond is the now and the ring its far side with 440, which comes in from the rim as she does; they are one at 220. The dotted line passes through 296 and 414, the nearest any two of the 440 points come to being in line with the middle: 118 steps and one winding apart, 0.0001&deg; off. The short ticks mark each sixteenth now from 1; no two of them are in line.')
rep('F', 'Lesson 13, title', '<h3>Held until tied again</h3><p><b>Hear</b>', '<h3>Ringing on until tied again</h3><p><b>Hear</b>',
    was='Held until tied again', now='Ringing on until tied again')
rep('F', 'Lesson 13',
    'Press Sound a second time for the held setting. Each radius is now a string. When she ties a number to it, that number sounds, and it goes on sounding until she ties the next number to the same radius. Six times she turns back before a lap is whole, and there a number is held for only 2, 4, 6 or a few more nows. In the whole laps it is held for 26. Each time the count passes a prime, every number still sounding steps back: to a half, a third, a quarter of its strength.',
    'Press Sound a second time for the ringing setting. Each radius is now a string. As she ties a number to it, that number sounds, and it rings on until she ties the next number to the same radius. Six times she folds back before a lap is whole, and with those folds a number rings on for only 2, 4, 6 or a few more nows. In the whole laps it rings on for 26. As the nows pass each prime, each number still sounding steps back: to 1/2, 1/3, 1/4 of its strength.')
rep('C', 'Lesson 13',
    'Up to 26 neighbours ring together, each one cycle a second from the next, and what they make together repeats once a second. After a long run with no prime many ring at full strength and the beating is thick; the next prime thins it. The far side with 440 is heard only near the waist, where few primes lie between it and now. On the finished web a fly&rsquo;s tremor runs in along the two radii beside it and steps back at each prime crossing it passes. The first fly&rsquo;s meets none. The second&rsquo;s meets 131, 157 and 313 on one radius and none on the other.',
    'Up to 26 numbers in a row ring together, and what they sound together comes round once with each swing of 1. After a long stretch with no prime many ring at full strength and the beating is thick; the next prime thins it. The far side with 440 is heard only near the waist, with few primes between it and now. On the whole web a fly&rsquo;s tremor runs in along the two radii beside it and steps back at each prime crossing it passes. The first fly&rsquo;s passes none. The second&rsquo;s passes 131, 157 and 313 on one radius and none on the other.')
rep('N', 'Lessons, closing',
    'The count is this film&rsquo;s own, and the rows beside it are the sheet&rsquo;s. The last four are readings, of the drawing, of the rows, of the count and of the strings, not reports.',
    'The numbering is this film&rsquo;s own, and the rows beside it are the sheet&rsquo;s. The last four are observings, of the drawing, of the rows, of the nows and of the strings, and no reports.')

# ============================================================ sources
rep('F', 'Sources, heading', '<h2>What the film rests on</h2>', '<h2>What is reported, paper by paper</h2>')
rep('N', 'Sources, opening',
    'This film is a drawing of published observations, not a recording. Each line gives what is shown, what the paper reports, and the paper. Unless a line says otherwise, the spider studied was',
    'This film is a drawing of published observations, and no recording. Each line has what is shown, what the paper reports, and the paper. With no other species named, the spider studied was')
rep('N', 'Sources, section', '<h3>Reading the film</h3>', '<h3>How the film tells</h3>')
W = 'Sources, How the film tells'
rep('C', W, '<dt>The clock is not hers</dt><dd>Most araneids take about an hour to build a web (',
    '<dt>Her pace and the film&rsquo;s</dt><dd>Most araneids are reported spinning one web in about an hour (')
rep('F', W, '). A female fastens the sticky line about every', '). A female ties the sticky line about every')
rep('C', W,
    '); the film runs several times faster. The tremor in the last stage is drawn far slower than it travels: in a model of the web it crossed in a few milliseconds at most (',
    '); the film goes several times faster. The tremor in the last stage is drawn far slower than it goes: in a model of the web it went across in a few milliseconds at most (')
rep('S', W,
    'Mortimer et al. 2019</a>).</dd>\n<dt>Building from nothing is the rare case</dt><dd>Spiders usually re-use the frame of the web before (',
    'Mortimer et al. 2019</a>). The hours and seconds here are the papers&rsquo; own measures.</dd>\n<dt>Webbing from one line is the rarer case</dt><dd>Spiders usually web again on the rim threads of the web before, the papers&rsquo; frame (',
    was='Building from nothing is the rare case: Spiders usually re-use the frame of the web before',
    now='[added] The hours and seconds here are the papers’ own measures. Webbing from one line is the rarer case: Spiders usually web again on the rim threads of the web before, the papers’ frame')
rep('S', 'Sources, section', '<h3>Building</h3>', '<h3>Webbing</h3>')
W = 'Sources, Webbing'
rep('S', W,
    '<dt>Bridge line</dt><dd>A line carried on the wind is described for webs outdoors. In laboratory frames the spiders walked their first lines round instead, and letting a thread fly almost never worked (',
    '<dt>First line</dt><dd>A line carried on the wind is described for webs outdoors; it is usually called the bridge line. In laboratory frames the spiders walked their first lines round instead, and letting a thread fly worked in almost none (')
rep('F', W,
    'The Y drawn here is the classic account. It was never seen in the recorded webs: there a first hub of four to seven lines emerged by routes that differed from web to web (',
    'The Y drawn here is the account most often told. The recorded webs did not show it: with them a first hub of four to seven lines came by routes differing from web to web (')
rep('S', W,
    '<dt>Provisional lines</dt><dd>A provisional line is reeled up on the way back to the hub while the lasting line is laid, and the remains stay as white fluff at the hub (',
    '<dt>A thread and its next</dt><dd>On the way back to the hub a first thread is reeled up as the next is laid, and what is reeled up goes on as white fluff at the hub. The paper calls the first thread provisional (')
rep('S', W,
    '<dt>Frame and radii</dt><dd>She leaves the hub by the radius above the gap, a new radius goes just below an existing one, and a frame thread is made together with a radius. Not shown: the first hub is moved to its final place as the first proper radius is built (',
    '<dt>Rim and radii</dt><dd>She leaves the hub by the radius above the gap, a new radius goes just below an existing one, and a rim thread, the papers&rsquo; frame thread, is made together with a radius. Not shown: the first hub is moved once more as the first radius proper is laid (')
rep('N', W,
    'The papers call it the auxiliary or temporary spiral. Built from the centre outward, usually without a U-turn: 4 webs in 100 had one (',
    'The papers call it the auxiliary or temporary spiral. It is laid from the centre outward, usually with no fold-back, the papers&rsquo; U-turn: 4 webs in 100 had one (')
rep('N', W,
    '<dt>Turn at the rim</dt><dd>She turned around between the two spirals in 97 of 100 webs, and the sticky spiral then kept the coiling of the first spiral (',
    '<dt>Fold at the rim</dt><dd>She turned around between the two spirals in 97 of 100 webs, and the sticky spiral then coiled as the first spiral had (')
rep('S', W,
    'The first spiral is her bridge between radii. Each of its laps serves several sticky laps and is then bitten away piece by piece, leaving curled scraps on the radii (',
    'She goes from radius to radius across the first spiral. Several sticky laps are laid along each of its laps, and it is then bitten away piece by piece, leaving curled scraps on the radii (')
rep('F', W,
    '<dt>The measuring leg</dt><dd>The spacing of the sticky spiral follows measurements taken by particular legs, and a regrown, shorter leg changes it: ',
    '<dt>A leg&rsquo;s reach</dt><dd>The spacing of the sticky spiral goes with the reach of particular legs, and with a regrown, shorter leg the spacing differs: ')
rep('N', W,
    '<dt>U-turns</dt><dd>Webs of this species averaged about eleven U-turns in the sticky spiral, most along the outer edge (',
    '<dt>Fold-backs</dt><dd>Webs of this species averaged about eleven in the sticky spiral, the papers&rsquo; U-turns, most along the outer edge (')
rep('F', W, '). The film has six, placed by its own rule.</dd>', '). The film has six, with its own geometry.</dd>')
rep('S', W, '<dt>Hub at the end</dt><dd>The hub is rebuilt last (', '<dt>The hub, last</dt><dd>The hub is laid anew last (')
rep('E', W, '). How the centre is bitten out was too small for the tracking to record (',
    '). The tracking did not resolve the biting out of the centre (')
W = 'Sources, The web at work'
rep('E', W, 'She rests on the hub with all eight feet on the lines, which gives her eight separate sensors of vibration (',
    'She waits on the hub with all eight feet on the lines, each foot a separate sensor of vibration (')
rep('S', W, 'and the sticky spiral&rsquo;s part is to hold on. Measured', 'and the sticky spiral retains what is stopped. Measured')
rep('N', W,
    '<dt>Tremor and turn</dt><dd>In a computer model of this species&rsquo; web, the lengthwise wave in the radii told the direction of the source (',
    '<dt>Tremor and facing</dt><dd>In a computer model of this species&rsquo; web, the direction of the source showed in the lengthwise wave in the radii (')
rep('C', W, 'then dashes; the timing ends when a leg touches the fly.', 'then dashes; the paper&rsquo;s timing ends with a leg touching the fly.')
rep('F', W, 'carrying in the jaws, fastening at the hub. There, flies were usually wrapped',
    'carrying in the jaws, tying on at the hub. With that species, flies were usually wrapped')
rep('N', W, 'Pull was read from how far the threads were displaced, not measured as force (',
    'Pull was taken from how far the threads were displaced, and not measured as force (')
rep('C', W, '<dt>Down and up</dt><dd>Timed in this species: about', '<dt>Down and up</dt><dd>Measured in this species: about')
rep('E', W, 'In models, waiting head down and a larger lower half get the spider to prey soonest (',
    'In models, a spider waiting head down, with the larger part of its web below, comes to prey soonest (')
rep('S', W, 'and the old web was eaten within an hour before the new one was built; label',
    'and the old web was eaten within an hour before the new one was spun; label')
rep('F', W, 'The frame is usually kept (', 'The rim threads, the papers&rsquo; frame, usually go on to the next web (')
rep('C', W,
    'The film&rsquo;s last seconds fade the threads that are eaten and leave the frame; which threads stay is simplified to the frame alone.',
    'The film&rsquo;s last moments fade the threads that are eaten, and the rim threads go on; which threads go on is simplified to the rim threads alone.')
W = 'Sources, The now box'
rep('E', W,
    'They are that sheet&rsquo;s reading, laid beside the film. No study of spiders reports them, and nothing in the spider&rsquo;s movement here depends on them.',
    'They are that sheet&rsquo;s own, laid beside the film. No study of spiders reports them, and the spider&rsquo;s moving here is the same with or without them.')
rep('C', W,
    '<dt>How a now is counted</dt><dd>By this film&rsquo;s own rule. Within each stage the first stitch is now 0 and every later stitch is one more. The six U-turn stitches of the sticky spiral are not counted. With the web at work she rests at 0, and a fly is numbered by the crossing beside it on the radius she runs along.',
    '<dt>How a now has its number</dt><dd>This film&rsquo;s own numbering. With each stage the first stitch is now 0 and each later stitch is one more. The six fold-back stitches of the sticky spiral have no number. With the web at work she waits at 0, and a fly has the number of the crossing beside it on the radius she runs along.')
rep('E', W,
    '<dt>Why the sticky spiral runs 0 to 440</dt><dd>In this film the sticky spiral is laid in 440 pieces between neighbouring radii, with six U-turns. That count follows from the spacing the film uses on its 26 radii, not from a spider. Run again with other chance values, the film&rsquo;s rules give 440 or 442 pieces on the same 26 radii.',
    '<dt>The sticky spiral, 0 to 440</dt><dd>In this film the sticky spiral is laid in 440 pieces, each between two radii side by side, with six fold-backs. The 440 is with the spacing the film has on its 26 radii, and is no spider&rsquo;s. With other chance values the film&rsquo;s geometry comes to 440 or 442 pieces on the same 26 radii.')
rep('N', W,
    'They are the sheet&rsquo;s columns, shown as it gives them. Two before, one before, one after and two after are the neighbours in the count.',
    'They are the sheet&rsquo;s columns, shown as the sheet has them. Two before, one before, one after and two after are the numbers beside it.')
rep('E', W,
    'In this film every piece of sticky thread joins two neighbouring radii, so odd and even crossings alternate from one radius to the next, and because the web has 26 radii, an even number, they never change sides. Every prime but 2 therefore falls on 13 of the 26 radii. With an odd number of radii the two kinds would swap at every lap.',
    'In this film each piece of sticky thread joins two radii side by side: odd and even crossings alternate from one radius to the next. The web has 26 radii, an even number: with each lap a radius of odd crossings has an odd crossing again. Each prime but 2 is on one of 13 of the 26 radii. With an odd number of radii the two kinds swap with each lap.')
rep('N', W,
    'In this film 84 of the 145 steps of the first spiral, and 390 of the 440 pieces of the sticky spiral, are laid by going in along one radius, across, and out along the next. The two radii of each such move carry crossings of opposite kind, one odd and one even.',
    'In this film 84 of the 145 steps of the first spiral, and 317 of the 440 pieces of the sticky spiral, are laid going in along one radius, across, and out along the next. Another 73 sticky pieces go across the first spiral with one along or none, and 50 go straight across. The two radii of each move have crossings of opposite kind, one odd and one even.',
    now='In this film 84 of the 145 steps of the first spiral, and 317 of the 440 pieces of the sticky spiral, are laid going in along one radius, across, and out along the next. Another 73 sticky pieces go across the first spiral with one along or none, and 50 go straight across. The two radii of each move have crossings of opposite kind, one odd and one even. [a number put right: 390 pieces go across the first spiral, 317 of them with both an in and an out]')
rep('N', W,
    'the pair 17 and 19 shares a radius across a U-turn. Between two neighbouring laps of the first spiral lie one to four sticky crossings, mostly three. These are counts of the film&rsquo;s own web.',
    'the pair 17 and 19 shares a radius across a fold-back. Between two laps of the first spiral next to each other lie one to four sticky crossings, mostly three. These numbers are of the film&rsquo;s own web.')
rep('E', W,
    '<dt>Where the flies land</dt><dd>The film puts the first fly below the hub and the second above it, to show the fast run down and the slower climb. Their crossings, 92 and 79, follow from where those two spots fall in the count. That one is an other-than prime and the other a prime comes from the film&rsquo;s geometry, not from a spider.',
    '<dt>Where the flies touch</dt><dd>The film has the first fly below the hub and the second above it: a fast run down, and a slower climb. Their crossings, 92 and 79, are the numbers at those two spots. That one is an other-than prime and the other a prime is with the film&rsquo;s geometry, and is no spider&rsquo;s.')
rep('C', W,
    'Touching a sticky thread reads the nearest crossing from the film&rsquo;s count, and lists the crossings along its radius from the hub outward. The spider in the film does not answer it. The dots moving in along the two radii show the path a tremor is reported to take, far slower than the real thing.',
    'With a touch on a sticky thread the now box shows the nearest crossing with its number, and lists the crossings along its radius from the hub outward. The spider in the film does not answer it. The dots moving in along the two radii show the path a tremor is reported going, far slower than a real one.')
rep('C', W,
    'Its lines on what she does repeat the captions, which rest on the papers above. The tenth is a reading of the drawing; see The web read as a tunnel, below. The eleventh is heard; see The rows as chords. The twelfth sets four pictures side by side; see Four pictures, one clock. The thirteenth is heard with the held setting; see Held until tied again.',
    'Its lines on what she does repeat the captions, whose papers are above. The tenth is an observing of the drawing; see The web seen as a tunnel, below. The eleventh is heard; see The rows as chords. The twelfth sets four pictures side by side; see Four pictures, one now. The thirteenth is heard with the ringing setting; see Ringing on until tied again.')
rep('N', W, 'Ahead of it stand one after and two after,', 'Ahead of it are one after and two after,')
rep('N', 'Sources, section', '<h3>The web read as a tunnel</h3>', '<h3>The web seen as a tunnel</h3>')
rep('N', 'Sources, four places', '<dt>Whose reading this is</dt>', '<dt>Whose observing this is</dt>', 4)
W = 'Sources, The web seen as a tunnel'
rep('F', W,
    'Lesson ten follows a reading offered for this film: a flat spiral drawing taken as the view straight down a tube of constant width. It was made first of the square-root spiral named after Theodorus, where the seventeenth point stops 8.85&deg; short of standing in front of the first,',
    'Lesson ten follows an observing offered for this film: a flat spiral drawing seen as the view straight down a tube of one width. It was made first of the square-root spiral named after Theodorus, whose seventeenth point is 8.85&deg; short of being in front of the first,')
rep('N', W,
    'On a radius, neighbouring crossings stand in line; 363 of the 415 neighbouring pairs are exactly 26 apart in the count, and the rest lie among the part-laps. The two spirals become one coil laid out and back, which agrees with the report that the sticky spiral keeps the coiling of the first (',
    'On a radius, crossings next to each other are in line; 363 of the 415 such pairs are exactly 26 apart in number, and the rest lie among the part-laps. The two spirals become one coil laid out and back, agreeing with the report that the sticky spiral coils as the first does (')
rep('E', W,
    'The coil is not evenly wound: laps evenly spaced on the web close up toward the eye. In this film it is left-handed, by the way the film happened to be drawn, and 30 of the 440 sticky pieces, the part-laps, run the other way. A flat drawing cannot tell a flat web from a tube, so nothing here shows that a web is one.',
    'The coil is not evenly wound: laps evenly spaced on the web come closer together toward the eye. In this film it is left-handed, as the film happens to be drawn, and 30 of the 440 sticky pieces, among the part-laps, go the other way. A flat drawing is the same for a flat web and for a tube: nothing here shows that a web is one.')
rep('E', W, 'In the square-root spiral no two points ever stand in line with the centre, however far it is carried on: ',
    'In the square-root spiral no two points are in line with the centre, as far as it is carried on: ')
rep('E', W,
    'the two that come nearest are points 296 and 414, which are 118 steps and one full turn apart and 0.0001&deg; from standing in line. Its turns are not equal spans either: the first takes 16.6 steps and each later one about 19.7 more. In the web it is the other way round: a full lap is 26 stitches every time, and crossings on one radius stand exactly in line, because she fastens the spiral to the radii.',
    'the two that come nearest are points 296 and 414, 118 steps and one full winding apart and 0.0001&deg; from being in line. Its windings are unequal spans too: the first has 16.6 steps and each later one about 19.7 more. With the web it is the other way round: each full lap is 26 stitches, and crossings on one radius are exactly in line: she ties the spiral to the radii.')
W = 'Sources, The rows as chords'
rep('E', W,
    'That the rows are chords, and the pacing of nows a composing, is a reading offered for this film. The sound is a first draft of it and stays off until Sound is turned on. No study of spiders reports it, and nothing the spider does here depends on it.',
    'That the rows are chords, and the pacing of nows a composing, is an observing offered for this film. The sound is a first draft of it and is off until Sound is pressed. No study of spiders reports it, and the spider&rsquo;s moving here is the same with or without it.')
rep('C', W,
    '<dt>The rule</dt><dd>Each number in a row sounds at that many cycles a second, as the living files take 440 for a pitch. A number below 110 is doubled, an octave at a time, until it reaches 110, and nought is silent. The standard tuning pitch is the A at 440 cycles a second (',
    '<dt>How a number sounds</dt><dd>A number n sounds as n swings to each single swing of 1, as the living files take 440 for a pitch. A number below 110 is doubled, an octave at a time, until it comes to 110, and nought is silent. The tuning A is given as 440 cycles a second (')
rep('C', W, 'ISO 16:1975</a>).</dd>',
    'ISO 16:1975</a>): with that A, the single swing of 1 lasts one second. That second is a clock&rsquo;s; each interval heard is a ratio of two numbers, with no clock.</dd>',
    was='(ISO 16:1975).', now='(ISO 16:1975): with that A, the single swing of 1 lasts one second. That second is a clock’s; each interval heard is a ratio of two numbers, with no clock. [added]')
rep('F', 'Sources, two places', '<dt>What follows from the rule</dt>', '<dt>What follows</dt>', 2)
rep('E', W,
    '). So from 110 up a now beats once a second against its neighbour one apart, while in the low rows the same five neighbours are a chord:',
    '). From 110 up a now and the number one apart from it beat once with each swing of 1; in the low rows the same five are a chord:')
rep('F', W,
    'In every row but nought, now and its far side with 440 differ by twice the radius from the waist. In lowest terms the two are a simple ratio only where the now shares factors with 440,',
    'In each row but nought, now and its far side with 440 differ by twice the radius from the waist. In lowest terms the two are a simple ratio only with a now sharing factors with 440,')
rep('C', W,
    'odd overtones for odd numbers and a short ring for a prime, after a note on music in the living files; and how much of a row sounds at speed: the whole row when stitches are half a second apart or more, now and its far side alone in a fast run. Faster than about eleven stitches a second, some pass unsounded. A row that is stepped to or touched is held for seven seconds.',
    'odd overtones for odd numbers and a short chime for a prime, after a note on music in the living files; and how much of a row sounds as the pace quickens: the whole row with stitches coming slowly, now and its far side alone in a fast run, and in the fastest runs some stitches pass unsounded. A row that is stepped to or touched sounds on for a while and fades.')
rep('C', 'Sources, section', '<h3>Four pictures, one clock</h3>', '<h3>Four pictures, one now</h3>')
W = 'Sources, Four pictures, one now'
rep('E', W,
    'one script of nows told in several pictures that run together. The coil, the tube and the score are readings offered for the film. None is a report about spiders, and nothing the spider does here depends on them.',
    'one script of nows told in several pictures going together. The coil, the tube and the score are observings offered for the film. None is a report about spiders, and the spider&rsquo;s moving here is the same with or without them.')
rep('C', W,
    'All four pictures are drawn from the film&rsquo;s one timeline at the same instant, and the view adds nothing to that timeline. The coil is the square-root spiral of the tunnel section carried on to 440 points: 6.33 turns, out to 20.98 steps from the middle. In each stage of building the count starts again at nought, so the bright part of the coil starts again too; once the web is finished the whole count stays lit. The tube follows the rule of lesson ten and shows only the threads on the web at that moment. The score sets each number at the pitch the sound gives it, between 110 and 440.',
    'All four pictures are drawn from the film&rsquo;s one script with the same now, and the view adds nothing to that script. The coil is the square-root spiral of the tunnel section carried on to 440 points: 6.33 windings, out to 20.98 steps from the middle. With each stage of webbing the nows open again at nought, and the bright part of the coil opens again with them; with the web whole, all the nows are lit. The tube is lesson ten&rsquo;s, and shows only the threads on the web with that moment. The score sets each number at its pitch in the sound, between 110 and 440.')
rep('N', W,
    '296 and 414 come nearest to standing in line with the middle: 0.00011&deg; apart, 13 times nearer than the next pair, 153 and 348. They are 118 steps and one turn apart, and their distances from the middle differ by 3.142 steps. Every sixteenth point from 1 gives 28 marks;',
    '296 and 414 come nearest to being in line with the middle: 0.00011&deg; apart, 13 times nearer than the next pair, 153 and 348. They are 118 steps and one winding apart, and their distances from the middle differ by 3.142 steps. Each sixteenth point from 1 is marked, 28 marks;')
rep('E', W,
    'The near miss at 118 steps is arithmetic on square roots and depends on nothing but the count: among any 440 such points some pair must come nearest. The living files tell 118 as an out and a back. That the coil&rsquo;s nearest return is also 118 steps is a match of numbers, kept here because matches were asked for, and nothing here shows it is more than that. The coil does not show the web&rsquo;s radii: on the web a radius gathers, lap after lap, every 26th now into one straight line, while on the coil such nows wander round, turning less from each to the next: from 295&deg; down to 73&deg; for the comb that starts at 14.',
    'The near miss at 118 steps is arithmetic on square roots, and is with the numbers alone: among any 440 such points one pair is nearest. The living files tell 118 as an out and a back. That the coil&rsquo;s nearest coming-again is also 118 steps is a match of numbers; matches were asked for, and it is shown as a match and no more. The coil does not show the web&rsquo;s radii: on the web a radius has, lap after lap, each 26th now in one straight line, and on the coil such nows wander round, winding less from each to the next: from 295&deg; down to 73&deg; for the comb opening at 14.')
rep('F', W,
    'her lines where she speaks, the 441 scenes of the count one to a line, and at their moments the lessons, the six turn-backs and the two flies. It follows the film, and a line that is touched takes the film to that moment. It is worked out from the film&rsquo;s own timeline each time the page opens, so it cannot disagree with the film. A scene is one stitch of the sticky spiral; the lap is the crossing&rsquo;s place on its radius counted out from the hub; the moves are the film&rsquo;s own move names in fewer words. The sheet The movie script: 441 scenes holds the same scenes with more columns. It is a separate copy of fixed values and does not follow the film.',
    'her lines with her speaking, the 441 scenes of the nows one to a line, and with their moments the lessons, the six fold-backs and the two flies. It goes with the film, and with a touch on a line the film goes to that moment. It is worked out from the film&rsquo;s own script each time the page opens: the two are one. A scene is one stitch of the sticky spiral; the lap is the crossing&rsquo;s number along its radius from the hub outward; the moves are the film&rsquo;s own move names in fewer words. The sheet The movie script: 441 scenes has the same scenes with more columns. It is a separate copy written out once: it does not go on with the film, and its words are an earlier version&rsquo;s.')
rep('F', 'Sources, section', '<h3>Held until tied again</h3>', '<h3>Ringing on until tied again</h3>')
W = 'Sources, Ringing on until tied again'
rep('F', W,
    'That a number is held until its radius is tied again, and fades as primes are passed, is a reading offered for this film: the six part-laps make some notes 2 or 4 nows long beside others of 26, and the primes are taken as what dulls a travelling wave. The held setting is a first draft of it and stays off until Sound is pressed twice. No study of spiders reports it, and nothing the spider does here depends on it.',
    'That a number rings on until its radius is tied again, and fades as primes are passed, is an observing offered for this film: with the six part-laps some notes are 2 or 4 nows long beside others of 26, and a wave going through primes fades with them. The ringing setting is a first draft of it and is off until Sound is pressed twice. No study of spiders reports it, and the spider&rsquo;s moving here is the same with or without it.')
rep('F', W,
    '<dt>The rule</dt><dd>Each radius sounds the latest number tied to it, at the pitch the struck setting gives that number. Its strength is one over one more than the primes the count has passed since it was tied. The far side with 440 sounds at one over one more than the primes that lie between it and now, and the far side with 120 the same on its own ring of 120. On the finished web a fly&rsquo;s number sounds for as long as the fly is on the web.',
    '<dt>How a number rings on</dt><dd>Each radius sounds the latest number tied to it, at that number&rsquo;s pitch in the striking setting. Its strength is one over one more than the primes the nows have passed from its tying. The far side with 440 sounds at one over one more than the primes between it and now, and the far side with 120 the same on its own ring of 120. On the whole web a fly&rsquo;s number sounds for as long as the fly is on the web.')
rep('C', W, 'On her run the crossing she has just passed sounds. The strings stop when she rebuilds the hub.',
    'On her run the crossing she has just passed sounds. The strings go quiet as she lays the hub anew.')
rep('E', W,
    'Across the six turn-backs a number is tied over after 2 to 32 nows, always an even count, six numbers at each of 2, 4, 6, 8 and 10. In the whole laps it is tied over after 26, which holds for 363 of the 441 numbers, and the last 26 are never tied over. While it is held for 26 nows the count passes 2 to 7 primes, so such a number ends at a third to an eighth of its strength. From 113 to 126 no prime is passed, and by 126 fourteen numbers ring at full strength. Every tone is a whole number of cycles a second, so whatever rings together repeats once a second, and faster while every number ringing has been doubled. Each radius holds numbers of one parity. Twelve of the thirteen even radii carry no prime, and the thirteenth carries only 2.',
    'Across the six fold-backs a number is tied over after 2 to 32 nows, each an even number, six numbers at each of 2, 4, 6, 8 and 10. In the whole laps it is tied over after 26, as 363 of the 441 numbers are, and the last 26 are not tied over. Ringing on for 26 nows, a number is passed by 2 to 7 primes and ends at 1/3 to 1/8 of its strength. From 113 to 126 no prime is passed, and by 126 fourteen numbers ring at full strength. Each tone is a whole number of swings to the single swing of 1: all that ring together come round once with each swing of 1, and sooner with each ringing number doubled. Each radius has numbers of one parity. Twelve of the thirteen even radii have no prime, and the thirteenth has only 2.')
rep('N', W, 'A fading at prime crossings is this reading&rsquo;s own.', 'A fading at prime crossings is this observing&rsquo;s own.')
rep('C', W, 'The once-a-second pulse of the held web is the arithmetic of whole numbers.',
    'The pulse of the ringing web, once with each swing of 1, is the arithmetic of whole numbers.')
rep('C', W,
    'That the latest number on a radius is the one that sounds; that strength falls as one over a count of primes; that the nexts of the now box stay silent until they are tied; that the tremor and her run sound one crossing at a time; that a tone comes in over fifteen thousandths of a second and goes out over eighty, so that nothing clicks; and how loud the whole is. Before the count, and once the hub is rebuilt, the held setting sounds as the struck one does. A now that is stepped to or touched is held for seven seconds, as the strings stood when that number was tied.',
    'That the latest number on a radius is the one sounding; that strength falls as one over one more than the primes passed; that the nexts of the now box are silent until they are tied; that the tremor and her run sound one crossing at a time; that each tone comes in and goes out gently, with no click; and how loud the whole is. Before the nows, and with the hub laid anew, the ringing setting sounds as the striking one does. A now that is stepped to or touched rings on for a while, as the strings were with that number tied.')
rep('E', 'Sources, Coverage', 'not the text itself, so check an exact number against the paper before reusing it.',
    'and not the text itself: check an exact number against the paper before reusing it.')
rep('F', 'Sources, Coverage', 'The older German accounts of this species by Peters, on which several of these papers build, were not read.',
    'The older German accounts of this species by Peters, which several of these papers go on from, were not read.')

# ============================================================ controls
rep('C', 'Controls', '<label><span>Speed</span>\n      <select id="spd" aria-label="Speed">',
    '<label><span>Pace</span>\n      <select id="spd" aria-label="Pace">', was='Speed', now='Pace')

# ============================================================ stage names
rep('S', 'Stage name', "stage('bridge','Bridge line','Bridge')", "stage('bridge','First line','First line')",
    was='Bridge line', now='First line')
rep('S', 'Stage name', "stage('radii','Frame and radii')", "stage('radii','Rim and radii')", was='Frame and radii', now='Rim and radii')
rep('N', 'Stage name', "stage('finish','Finishing the hub',' ')", "stage('finish','Completing the hub',' ')",
    was='Finishing the hub', now='Completing the hub')

# ============================================================ captions and her lines
cap('S', 'She pulls it tight, fastens her end, and crosses: reeling in the drift line ahead, laying a stronger bridge behind her.',
    'She pulls it tight, ties her end, and crosses: reeling in the drift line ahead, laying a stronger line behind her.')
voice('S', 'I pull it tight and cross, laying a bridge.', 'I pull it tight and cross, laying a stronger line.')
cap('E', 'Back across, paying out a second line much longer than the gap, so it hangs slack.',
    'Back across, paying out a second line much longer than the gap: it hangs slack.')
cap('E', 'She walks out to its middle, and her weight draws it down into a V.', 'She walks out to its middle, and under her it hangs as a V.')
voice('E', 'At its middle my weight draws it into a V.', 'At its middle it hangs under me as a V.')
cap('F', 'That is the textbook path. Spiders recorded in the laboratory reached their first hub by many different routes.',
    'That is one path, the one most often told. Spiders recorded in the laboratory came to their first hub by many routes.')
cap('S', 'Two more lines go out the long way round, by the stems. Each starts as a provisional line…',
    'Two more lines go out the long way round, by the stems. Each goes out as one thread…')
voice('S', 'Two more lines out the long way, provisional…', 'Two more lines out the long way, each a thread…')
cap('S', '…then, walking back along it, she reels it up and lays the lasting line behind her.',
    '…then, walking back along it, she reels that thread up and lays a new one behind her.')
voice('S', '…reeled up as I walk back, the lasting line behind me.', '…reeled up as I walk back, a new thread behind me.')
cap('S', 'Circling the hub, she feels for the widest gap between radii, then walks out along the radius above it, a few steps along the frame, and fastens a provisional line.',
    'Circling the hub, she feels for the widest gap between radii, then walks out along the radius above it, a few steps along the rim, and ties on a thread.')
cap('S', 'Walking back to the hub she reels that line up and lays the lasting radius behind her.',
    'Walking back to the hub she reels that thread up and lays the radius behind her.')
voice('S', 'Walking back, I lay the lasting radius behind me.', 'Walking back, I lay the radius behind me.')
cap('E', 'Each new radius goes in just below the last, left and right by turns, so the pull on the hub stays balanced.',
    'Each new radius goes in just below the last, left then right: the hub is pulled evenly from both sides.')
voice('E', 'Left, right, each below the last: my hub stays balanced.', 'Left, right, each below the last: my hub pulled evenly.')
cap('S', 'A frame thread: she fastens a line far out on one radius…', 'A rim thread: she ties a line far out on one radius…')
voice('S', 'A frame thread: I fasten far out on one radius…', 'A rim thread: I tie on far out on one radius…')
cap('S', 'Coming home along the new frame she fastens a line near its upper end and carries it in: a radius.',
    'Coming home along the new rim thread she ties a line near its upper end and carries it in: a radius.')
cap('F', 'With the last radius in, a few tight laps bind the hub.', 'With the last radius in, she winds a few tight laps at the hub.')
voice('F', 'The last radius is in. Tight laps bind my hub.', 'The last radius is in. I wind tight laps at my hub.')
cap('S', 'Then a wide first spiral, from the hub out to the rim, one stitch on every radius. It is a walkway for the next job, and it will not stay.',
    'Then a wide first spiral, from the hub out to the rim, one stitch on each radius. Next the sticky spiral comes in along it: for a while both are on the web.')
voice('S', 'A wide first spiral out to the rim: my way back in for the next job.', 'A wide first spiral out to the rim. I come back in along it next.')
cap('E', 'Further out the radii are too far apart to step across, so she goes in to the lap before, across it, and out again.',
    'Further out the radii are wider apart than her step: she goes in to the lap before, across it, and out again.')
voice('E', 'Too far to step across here: in, across, and out again.', 'Wider than my step here: in, across, and out again.')
cap('E', 'At the rim she turns around: outward becomes inward and the lap reverses, so the sticky spiral coils the same way as the first spiral it follows.',
    'At the rim she folds inward: outward becomes inward, her going round reverses, and the sticky spiral coils as the first spiral it comes in along.')
voice('N', 'At the rim I turn around. Outward becomes inward.', 'At the rim I fold inward. Outward becomes inward.')
cap('F', 'In along the radius, across the first spiral, out along the next radius: a front leg finds the last sticky lap, and she fastens the line one reach inside it.',
    'In along the radius, across the first spiral, out along the next radius: a front leg finds the last sticky lap, and she ties the line one reach inward of it.')
voice('F', 'My leg finds the last sticky lap. I fasten one reach inside.', 'My leg finds the last sticky lap. I tie on one reach inward.')
cap('F', 'Lap after lap it is the same three moves: along a radius, across the first spiral, along the next radius, with a stitch at every crossing, and so around the web.',
    'Lap after lap it is the same three moves: along a radius, across the first spiral, along the next radius, with a stitch at each crossing, and on around the web.')
voice('F', 'Along, across, along, and a stitch at every crossing.', 'Along, across, along, and a stitch at each crossing.')
cap('E', "There is more room below the hub than above it, so she doubles back, filling the lower web with part-laps. Where exactly she turns is this film's own rule.",
    "There is more room below the hub than above it, and there she folds back, laying part-laps in the lower web. The places of the folds are this film's own.")
voice('E', 'More room below my hub, so I double back with part-laps.', 'More room below my hub: I fold back there, with part-laps.')
cap('E', 'Inside the last lap of the first spiral the radii are close enough to step straight across.',
    'Inward of the last lap of the first spiral the radii are within her step: she goes straight across.')
voice('E', 'In here I can step straight across.', 'Within my step here: straight across.')
cap('S', 'Where the sticky line catches up with the first spiral she bites that stretch away behind her, and uses the next lap in.',
    'Where the sticky line comes to the first spiral she bites that stretch away behind her, and goes on along the next lap in.')
voice('N', 'Where the sticky line meets the first spiral, I bite the first away.', 'Where the sticky line comes to the first spiral, I bite the first away.')
cap('S', 'The spiral stops short of the hub, leaving a free zone. She walks in, bites out the tangled centre and rebuilds it with a few lines…',
    "The sticky spiral ends before the hub: the papers' free zone. She walks in, bites out the tangled centre and lays it anew with a few lines…")
voice('S', 'I stop short of the hub and rebuild its tangled centre…', 'I end before the hub, and lay its tangled centre anew…')
cap('F', '…and settles head-down at the hub, feet on the radii, waiting for one of them to tremble.',
    '…and is head down at the hub, feet on the radii, waiting for one of them to tremble.')
voice('F', '…and settle head down, feet on the radii, waiting.', '…and I am head down, feet on the radii, waiting.')
cap('F', 'The finished web is now her sense of touch: she waits head down at the hub, eight feet on the lines.',
    'The whole web is now her sense of touch: she waits head down at the hub, eight feet on the lines.')
cap('F', 'A fly flies into it. The radii take the blow, and the sticky spiral holds on.',
    'A fly flies into it. The radii take the blow, and the fly sticks on the spiral.')
voice('F', 'Something flies in. Radii take the blow, the spiral holds.', 'Something flies in. Radii take the blow, and it sticks.')
cap('N', 'The fly struggles. Its tremor runs in along the radii beside it, far faster than drawn here, and she turns to face it.',
    'The fly struggles. Its tremor runs in along the radii beside it, far faster than drawn here, and she faces it.')
voice('N', 'It struggles. The tremor runs in and I turn to face it.', 'It struggles. The tremor runs in and I face it.')
cap('E', 'Then two or three sharp tugs on the radii. The echo that comes back is thought to tell her just where the fly hangs.',
    'Then two or three sharp tugs on the radii. An echo comes back: with it, the papers think, she finds where the fly hangs.')
cap('E', 'She subdues it with a bite and a wrapping of silk, cuts it out of the web, and carries it back to the hub to eat.',
    'She bites it and wraps it in silk, cuts it out of the web, carries it back to the hub, and eats.')
cap('N', 'A related orb weaver, Cyclosa, has been found to pull harder on the radii that lead to where it caught prey before.',
    'A related orb weaver, Cyclosa, has been found pulling harder on the radii going to the side where it caught prey before.')
cap('E', 'A second fly lands above her. She must turn right round and climb, and in this species climbing was timed at about half the speed of running down.',
    'A second fly touches the web above her. She faces up and climbs: in this species climbing was measured at about half the speed of running down.')
voice('E', 'Another, above me. I turn right round and climb, half as fast.', 'Another, above me. I face up and climb, half as fast.')
cap('C', 'It tears free before she gets there. Insects often escape from an orb web within seconds, before the spider can reach them.',
    'It tears free before she comes to it. Insects often escape from an orb web before the spider reaches them.')
voice('N', 'It tears free before I get there. They often do.', 'It tears free before I come to it. They often do.')
cap('E', 'That is the reported reason for the shape of the web: more of it lies below the hub, where she arrives soonest, and she waits facing down.',
    'The papers set these side by side: more of the web lies below the hub, she comes soonest to what is below her, and she waits facing down.')
voice('E', 'Perhaps that is why my web is larger below, and I face down.', 'My web is larger below, I am soonest below, and I face down.')
cap('S', 'Tomorrow she will likely take the web down, eat the silk, and build again, often keeping the old frame.',
    'Tomorrow she will likely take the web down, eat the silk, and web again, often on the old rim threads.')
voice('S', 'Tomorrow I will likely take this web down, eat the silk, and build again, often on the old frame.',
      'Tomorrow I will likely take this web down, eat the silk, and web again, often on the old rim threads.')

# ============================================================ storyboard faces
for cls, a, b in [('S', 'Crossing, a bridge laid behind', 'Crossing, a stronger line laid behind'), ('E', 'Her weight draws a V', 'Under her, a V'),
                  ('N', 'Radii, left and right by turns', 'Radii, left then right'), ('S', 'Out, along the frame, fasten', 'Out, along the rim, tie'),
                  ('S', 'A frame thread, carried through the hub', 'A rim thread, carried through the hub'),
                  ('F', 'Tight laps bind the hub', 'Tight laps at the hub'),
                  ('N', 'Turn at the rim: the first sticky laps', 'Fold at the rim: the first sticky laps')]:
    rep(cls, 'Storyboard', "face('" + a + "'", "face('" + b + "'", was=a, now=b)

# ============================================================ move names beside her
M = 'Move name'
rep('F', M, "},0,'fasten');", "},0,'tie');", 7, was='fasten', now='tie')
rep('F', M, "mode='fasten'", "mode='tie'", record=False)
rep('F', M, "'pull tight, fasten'", "'pull tight, tie'", was='pull tight, fasten', now='pull tight, tie')
rep('S', M, "mode='along the frame'", "mode='along the rim'", was='along the frame', now='along the rim')
rep('S', M, "mode='along the new frame'", "mode='along the new rim thread'", was='along the new frame', now='along the new rim thread')
rep('N', M, "mode='turns back'", "mode='folds back'", was='turns back', now='folds back')
rep('N', M, "mode='turns around'", "mode='folds inward'", was='turns around', now='folds inward')
rep('N', M, "mode='turns to face it'", "mode='faces it'", 2, was='turns to face it', now='faces it')
rep('F', M, "'closing the hole'", "'laying the centre'", 3, was='closing the hole', now='laying the centre')
rep('C', M, "mode='too late'", "mode='it tears free'", was='too late', now='it tears free')
rep('N', M, "/radius|lap|stitch|across|turns back/", "/radius|lap|stitch|across|folds back/", record=False)
rep('N', 'Script view, move names',
    "'turns back':['turns back','turns back'],'turns around':['turns around at the rim','turns around at the rim']",
    "'folds back':['folds back','folds back'],'folds inward':['folds inward at the rim','folds inward at the rim']",
    was='turns back · turns around at the rim', now='folds back · folds inward at the rim')

# ============================================================ other words the film says
rep('N', 'Storyboard, caption', 'Choose one to start the film from there.', 'Choose one and the film opens with it.')
rep('F', 'Sources, caption', 'What each part of the film rests on, paper by paper, and how far each paper was read.',
    'What is reported for each part of the film, paper by paper, and how far each paper was read.')
rep('C', 'Lessons, caption', 'Twelve things to watch, in order. Each one opens the film at that moment.',
    'Things to watch, in order. Each one opens the film with that moment.')
rep('F', 'Now box', "', hub first, every crossing is '", "', hub first, each crossing is '", was='… hub first, every crossing is odd.', now='… hub first, each crossing is odd.')
rep('C', 'Now box', "'U-turn, not counted'", "'fold-back, no number'", was='U-turn, not counted', now='fold-back, no number')
rep('F', 'Sound button',
    "SND.on?(SND.hold?'Sound: held':'Sound: struck'):'Sound'", "SND.on?(SND.hold?'Sound: ringing':'Sound: striking'):'Sound'",
    was='Sound: struck · Sound: held', now='Sound: striking · Sound: ringing')
rep('F', 'Sound button, hint',
    "'Each number is held until its radius is tied again. Press to turn sound off':'Each stitch strikes its row. Press for the held setting'):'Sound is off. Press for struck rows, and again for held strings'",
    "'Each number rings on until its radius is tied again. Press again for no sound':'Each stitch strikes its row. Press for the ringing setting'):'Sound is off. Press for striking rows, and again for ringing strings'",
    was='Each number is held until its radius is tied again. Press to turn sound off · Press for the held setting · Press for struck rows, and again for held strings',
    now='Each number rings on until its radius is tied again. Press again for no sound · Press for the ringing setting · Press for striking rows, and again for ringing strings')
rep('N', 'Side by side, label', "'296 to 414: 118 steps, one turn','296 to 414: one turn'", "'296 to 414: 118 steps, one winding','296 to 414: one winding'",
    was='296 to 414: 118 steps, one turn', now='296 to 414: 118 steps, one winding')
rep('C', 'Side by side, label', "'The count\\u2019s coil \\u00b7 0 in the middle, 440 at the rim','The count\\u2019s coil'",
    "'The coil of nows \\u00b7 0 in the middle, 440 at the rim','The coil of nows'", was='The count’s coil', now='The coil of nows')
rep('C', 'Side by side, picture description', "the spider on her web, the count\\u2019s coil, the web as a tube", "the spider on her web, the coil of nows, the web as a tube",
    record=False)
S_ = 'Script view'
rep('N', S_, "'The now meets its far side with 440.'", "'The now and its far side with 440 are one.'")
rep('N', S_, "'On the coil, 414 stands in line with this, 118 steps on.'", "'On the coil, 414 is in line with this, 118 steps on.'")
rep('N', S_, "'On the coil, this stands in line with 296, 118 steps back.'", "'On the coil, this is in line with 296, 118 steps back.'")
rep('N', S_, "' fly lands here, and she cuts it out.'", "' fly touches here, and she cuts it out.'",
    was='Later the first fly lands here, and she cuts it out.', now='Later the first fly touches here, and she cuts it out.')
rep('N', S_, "' fly lands here, and tears free before she reaches it.'", "' fly touches here, and tears free before she comes to it.'",
    was='Later the second fly lands here, and tears free before she reaches it.', now='Later the second fly touches here, and tears free before she comes to it.')
rep('C', S_, "'The count: '+tn.length", "'The nows: '+tn.length", was='The count: 441 scenes, 0 to 440', now='The nows: 441 scenes, 0 to 440')
rep('C', S_, "'She turns back. This stitch is not counted.'", "'She folds back. This stitch has no number.'")
rep('N', S_, "+' lands by crossing '+", "+' touches by crossing '+", was='A fly lands by crossing 92.', now='A fly touches by crossing 92.')

# ---------------------------------------------------------------- done
if bad:
    print('NOT WRITTEN.', len(bad), 'replacement(s) did not match:')
    for b in bad:
        print('  ', b)
    sys.exit(1)
m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
dl = len(html.unescape(m.group(1)))
assert dl < 600, dl
open(DST, 'w', encoding='utf-8').write(s)
json.dump(rec, open(REC, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(s), 'bytes;', len(rec), 'recorded changes; description', dl, 'characters')
