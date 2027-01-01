# The list our partner asked for on 30 December: stops where she is the inseparator.
# Each story follows our partner's own example: what her animator would need to give her, her ordinary thought, "What would I do with it then?", and off she goes.
import json, re
core=[]
def add(n, place, at, story, two, one, gave, open_):
    core.append(dict(n=n, place=place, at=at, story=story, two=two, one=one, gave=gave, open=open_))

add(1,"On the twig, before her first line",0.0,
 "My animator said my way of knowing which way to turn at intersections is all so simple and elegant, compared to how they would need to do it: to give me a memory at the twig, and in it a map of a web. And I thought: how could there be a map, when I do not even know what it is going to look like? Each time I do this, the breeze and the sun make it come out different. What would I do with a map then? Off we go.",
 "The map and the web",
 "Her web comes to her as she goes",
 "A memory at the twig with a map of a web. True of this film: the whole web is worked out before her first step. A map is also science's own word, a hypothesis not settled, as v463 science spider gives it.",
 "Our partner's own words, of 30 December, with punctuation only. Whether Then now we begin stands before Off we go is our partner's. What observers report of breeze and sun on her web is asked of v463.")

add(2,"The fork of her Y",27.4,
 "My animator said my way of finding my hub is so simple, compared to how they had to do it: fix a nought at a corner of the picture, and give my hub two numbers from it. And I thought: how could my hub be fixed beforehand, when it is only where my three lines pull alike? What would I do with two numbers then? Off we go.",
 "The centre and the lines to it",
 "Her centre is her lines pulling alike",
 "A nought fixed at a corner of the picture, and two numbers for each place. True of this film.",
 "Three lines pulling alike is hers and her animator's: no report was read for it.")

add(3,"The far end of a radius, 1 of 21",55.8,
 "My animator said my way of telling out from home is so simple, compared to how a machine would do it: with a gauge on each line, and a number for the pull set beforehand. And I thought: going out, the line ahead of me pulls, and the line behind me hangs slack. I tie, I turn, and they have changed places. What would I do with a gauge then? Off we go.",
 "Sensing a pull, and then acting on it",
 "Her turn is her telling",
 "A gauge, and a number set beforehand. True of machines that wind thread, and not of this film, which draws her lines with no pull in them.",
 "Her two threads, as this session now takes them: the line back to where she started and the line on to where she is aiming, under her feet. No report has her telling a switch of pull, as v463 found. It is hers and her animator's.")

add(4,"The rim: outward becomes inward",150.4,
 "My animator said the watchers need three places of a thing to say whether its going is changing: here, one back, and two back. They keep the three in a book. And I thought: that is all I have too. Here, one tie back, and two ties back, and they are in my ties. What would I do with a book then? Off we go.",
 "The going and the record of the going",
 "Her ties are her record",
 "A book of where she has been. True of this film before her sticky spiral: her path is lists written ahead. From here on, each next of hers comes from her own ties.",
 "The captain's story, in our partner's form. The captain notes that the living file has next from prior and now, one prior, and the film has two.")

add(5,"The waist, now 220",215.1,
 "My animator said my way of stopping and beginning again is so simple, compared to how they must do it: keep my place in a number each time you stop me, or I would be lost. And I thought: how could I be lost? Far behind me is where I started. Far ahead is where I am aiming. I hold those two in my feet. I can rest, and begin again, and it all comes to me as I go: how, what, and when. What would I do with a number then? But of course this is how it must be. Off I go to the next.",
 "The stop and the going on",
 "She goes whole through a stop",
 "Her place kept in a number at each stop. True of this film. Science beside it, as v463 science spider gives it from an abstract: spiders of two kinds, stopped in mid-web, went on with the same part, the same work and the same way round.",
 "This is her knowing itself, in our partner's words of 30 December. The captain offers, bolder: A stop is a nought, and I go whole through a nought.")

add(6,"After her tugs",267.2,
 "My animator said my way of finding a fly is so simple, compared to how they had to do it: they had to tell me where it was. And the watchers compare the size of the shaking at each of my eight legs. And I thought: I pull my radii, and I feel what comes back. What would I do with eight sizes then? Off we go.",
 "Measuring the shaking, and then working out where the fly is",
 "Her pulling is her finding",
 "The fly's place, told to her. True of this film: her turn at her hub is laid by the film. Science beside it, as v463 science spider gives it: in a model of the garden cross spider's web, comparing wave size between her eight legs gives direction and distance.",
 "I feel what comes back is v463's wording.")

add(7,"Taking down",306.1,
 "My animator said one idea of the watchers is that my web remembers for me. And I thought: here I take it down, and I eat it, and my next one comes out different. I keep where I started and where I am aiming, and I web again. What would I do with a web that remembers then? Off we go.",
 "A web that remembers and a spider that remembers",
 "She goes on",
 "A store, in her threads or in her. Science's own two ideas, as v463 science spider gives them: an argument, and no finding.",
 "Her rest and her beginning again, at their largest: one web to the next.")

bench=[
 ("A clock","Her first sticky tie, second 157","Story 8 of the tab before this one"),
 ("A number for her spacing","On her first radius again, now 60, second 195","Story 10 of the tab before"),
 ("A sum: that is math","On her first radius again, now 86, second 201","Story 11 of the tab before. Our partner's, as v463 science spider drafted it"),
 ("A list of what to read at each tie","The rim, or a fold","Story 7 of the tab before"),
 ("A path written ahead","A far end of a radius","Story 5 of the tab before"),
 ("Two ideas of where it is kept: her threads, or her","On the twig. It is long","Story 2 of the tab before. v463 science spider's, on our partner's passages. A cut of 95 words is offered by v463"),
 ("Two nexts: trying what is new, and keeping to what is aimed","Place open","The captain's droplet, in the tab before"),
 ("A push from behind, and the far end ahead","Place open","The captain's droplet, in the tab before, with one sentence bumped after v463's check"),
 ("Her finding of the space, before she rests","On the twig","v463 science spider's droplet, in the exchange"),
 ("Four kinds of lasting: her taut lines and her soft ones","Her sticky spiral","v463 science spider's droplet, on our partner's saying, in the exchange"),
 ("Her animator, a machine","After the film's end","Story 15 of the tab before"),
 ("The breeze and her first thread","The line has snagged, second 7","Story 3 of the tab before"),
]
pat=re.compile(r"\b(likely|often|most|mostly|usually|nearly|almost|about|roughly|some|many|few|several|sometimes|rarely|rarer|seldom|much|just|fairly|quite|very|hardly|barely|a while|or so|a bit|perhaps|maybe|probably|tends?|typically|tomorrow|far faster|two or three|since|every|count|counts|counting|take turns)\b", re.I)
tot=0; secs=0
for s in core:
    w=len(s['story'].split()); sents=len(re.findall(r'[.?!](?:\s|$)',s['story'])); sec=round(w/3.43+0.4*(sents-1))
    s['words']=w; s['sec']=sec; tot+=w; secs+=sec
    print(f"{s['n']} {s['place'][:40]:40s} at {s['at']:6.1f}  {w:3d} words {sec:3d} s  flagged: {[m.group(0) for m in pat.finditer(s['story'])]}")
print('core',len(core),'words',tot,'holding s',secs,'film with these holds, minutes',round((317+secs)/60,1),'bench',len(bench))
json.dump(dict(core=core,bench=bench),open('/home/claude/orbweb_build/voice/inseparator_stops.json','w'),ensure_ascii=False,indent=1)
