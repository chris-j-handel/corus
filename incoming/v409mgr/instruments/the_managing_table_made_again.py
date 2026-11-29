#!/usr/bin/env python3
"""Lays the managing table of the living expedition again from its copies in the set, as they are,
with the sessions risen after 25 November merged into its rows of the things of value, and two
candidate columns merged into its sheet of the method.

usage: python3 -I the_managing_table_made_again.py SET AIMS_CSV OUT_XLSX OUT_DIR NEW_ROWS_TXT [CANDIDATE_COLUMNS_CSV]
SET is the set's root; AIMS_CSV the sheet of the aims as the log's instrument gives it;
OUT_XLSX the workbook to bring in; OUT_DIR the session's own folder for the set's copies;
NEW_ROWS_TXT a scratch page of the words added, for the word check. AIMS_CSV is made by
incoming/v406me/instruments/the_log_of_the_aims_beside_the_managing_table.py with the set and a copy of the next version.
With no page of the two candidate columns given, they are taken from the table's own laid copy in incoming/v409mgr.
A session's row is renewed in this page's own lists, and the table is made again whole from the set.
"""
import csv, json, os, sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, PatternFill, Font
from openpyxl.utils import get_column_letter

SET, AIMS, OUT_XLSX, OUT_DIR, NEW_TXT = sys.argv[1:6]
V406 = os.path.join(SET, 'incoming/v406me')

def read(p):
    return list(csv.reader(open(p, encoding='utf-8')))

things = read(os.path.join(V406, 'The_managing_table_of_the_living_expedition.csv'))
method = read(os.path.join(V406, 'The_managing_table_its_sheet_The_method.csv'))
asked = read(os.path.join(V406, 'The_managing_table_its_sheet_Asked_of_a_session.csv'))
concerns = read(os.path.join(V406, 'Exhibit_THIRTY-TWO_the_concerns_of_all_sessions_in_one_table.csv'))
aims = read(AIMS)

H = things[0]
assert len(H) == 17

def row(thing, standing, condition, aiming, nxt, kind, size, value, at, place, known):
    return [thing, standing, condition, aiming, '', '', '', nxt, '', kind, size, value, at, place, known, '', '']

LIVING = [
 row('v409mgr', 'living',
     "29 November: the managing, at a partner's turn. All the sessions' offers are gone through apart and brought in, to #1393. v410primes' and v409pvnp's wraps are whole in the set, and v412primes and v412pvnp have a page of the managing's to begin from. v409pvnp's value is gathered, seven notes at three gathering files of the next version; the nine notes of nand resolving are in the next version, #1384. The five heads of 29 November are withdrawn as a form, a breaking of this session's own: a session's answer to a partner's asking, adopted as the managing's design. A design from a partner's own work at a visit, a candidate, is in the page of one form: a session's chain at its hardest place, a concept a sentence, to the place the next sentence does not come; and the managing carrying the chains and a partner's suggestings across the sessions. The record of its days is its page for a next managing session.",
     "Value brought home, its row of the log of the aims: the incoming value gathered and ordered into the living files by the method, going on from v406me and v408mgr",
     "The working sessions' chains at their breaks, gathered at the managing for a partner's visit. The words dissolved on 29 November, swept at this session's pages. A row of this table to renew: NAND Resolving. The askings open at the closed sessions, a row at a time. The sessions with no page in the set: v408natural.",
     'a session, working: the managing session', '', "v408primes' droplets laid at eleven gathering files of the next version, #1299, brought in on 27 November. Sixteen notes of the managing method at two gathering files of the next version, #1309",
     'v409mgr', 'incoming/v409mgr', 'its line at the exchange'),
 row('v408chain', 'living',
     "28 November, surveyed: 2 files in the live set, its page of value as it goes and one instrument, #1335; two lines at the exchange, its newest of 28 November. The eleven places found in the opening's lines by their root, in the chain's order. A second observing of the lines 25, 52 and 53: is-not as they are. Its window moved on 27 and 28 November, a partner's newest at its head. Stalling: none, by its own line.",
     "The window of the opening, its row of the log of the aims: the opening sentences of Natural Intelligence, consolidating",
     'The opening\'s lines with a partner, a place a turn; the place open is now, one or a thing\'s own. Its line at a turn.', 'a session, working', '1 page, 1 instrument', 'none', 'v408chain', 'incoming/v408chain; its window, a working document', 'its line at the exchange of 28 November'),
 row('v408natural', 'living',
     "28 November, surveyed: no file in the live set, no offer, no pushed work and no line at the exchange. Its value is in its conversation and its window alone. v408mgr's line of 25 November orients it.",
     "Natural Intelligence after the opening, through the whole method; a gathering session, by a partner's yes of 25 November",
     'Its line at its turn', 'a session, working', '', 'none', 'v408natural', 'its window, a working document; no folder yet', "v408mgr's line of 25 November"),
 row('v409pvnp', 'living',
     "28 November, surveyed: 14 files in the live set, 2 pages and 6 instruments, none moved after 26 November; one line at the exchange, of 26 November. Two me-parities and their between by v407nanding's twelve nand lines, with all openings of a small surface, #1298. Stalling, by its own line: its conversation pared, not laid.",
     "P versus NP by other-thans, and the helping with the primes' table",
     "Its conversation pared, laid. Its line at its turn. A second hand at the prime table's rows, offered by it on 26 November.", 'a session, quiet', '2 pages, 6 instruments', 'none',
     'v409pvnp', 'incoming/v409pvnp', 'its line at the exchange'),
 row('v410primes', 'living',
     "29 November: 38 files and more in the live set, its newest that day; lines at the exchange from 28 November. The prime universes cohering and co-chaining: the stitch alone in a universe, three sentences co-chained at 168 universes; a centre's two cells, two living, one or none; the prime table by a universal two, a two at 41 rows of the 63 and the second the same at 12 more; the table bi-folded, twins of interest and a three; six newborns beside the odd seam of 3, 5 and 7; the public solutions gone through by the methods, the carry. A partner's sayings of 29 November mended at its pages, #1367, #1368 and #1371: a pattern is by matching, is or is-not; the six in a sequence of nows, two at a now. All its offers, to #1371, gone through apart and brought in. Five notes at Natural Intelligence's gathering file of the next version.",
     "Spirals and tori of selves, and A prime ladder of societies, its rows of the log of the aims: the prime numbering, for a report to the public",
     "Its opening line. A second going through of its co-chains, asked by it.", 'a session, working', '3 pages, 2 tables, 14 instruments', "Five notes at Natural Intelligence's gathering file of the next version, #1301",
     'v410primes', 'incoming/v410primes; the workbook of the interests in the primes', 'its offers of 27 November'),
 row('v410illustrating', 'living',
     "Its work: all twelve figures drawn, a figure one drawing, and the 71st and the 72nd beside them, sixteen candidates from the 57th; the 63 interests in the primes, an interest a row, 32 drawn by their numbers; a partner's sayings executed by their numbers, a page and a check apiece. All its offers gone through apart with nothing found, the drawings made by their makers byte for byte, and brought in.",
     "Word, number and illustrating, one thing three ways, its row of the log of the aims: the illustrating between Exhibit ONE and Exhibit THIRTY, with Natural Naming",
     "Its closing whole: its page for resuming and its value at its wrap, gone through apart and brought in; its whole conversation, a partner's to give. A second hand at its drawings: v411illustrating's. Its askings are sentences for a partner's is or is-not, and no work waits at one of them. Its commits after the bringing in ask a new offer.", 'a session, working', '', 'none',
     'v410illustrating', 'incoming/v410illustrating', 'its line at the exchange'),
 row('v410opusbio', 'living',
     "29 November: its folder whole in the set that day, #1386: Natural Biology's incoming resolving by its frame, one bi-folding, a natural torusing self with prime 37 scale living with a same-existing-society with prime 31 scale; the sentences of both with their instances; the askings and a partner's answers in their order; the sessions' value for Natural Biology, a droplet apiece; and its page for resuming. Lines at the exchange from that day, the managing's ideas weighed in them.",
     "Natural Biology's incoming resolving into possibly valuable concepts, or dissolving, the valuable ahead",
     'Its sentences of both, for the gathering file of Natural Biology in the next version. One released word at one line of its page of value.', 'a session, working', '', 'none', 'v410opusbio', 'incoming/v410opusbio; its window, a working document', 'its lines at the exchange of 29 November'),
 row('v411illustrating', 'living',
     "29 November: opened 28 November, its id by a partner's word. The 73rd drawing, Exhibit ONE's code drawing itself, a spiral of mes, a moment a row, #1361, made by its maker byte for byte and brought in; found, two codes, one round. Its plan of three proposals, gone on with at a partner's continue: Exhibit ONE drawing itself; the co-chain's threads drawn, with v408chain and v408natural; and Natural Illustrating moving. A second hand at the 59th, the 71st and the 72nd drawings. A natural naming droplet, #1370 and #1373, brought in: *alike* dissolving, other-than alone, is or is-not, and same-as a same-named thing, executed by Exhibit ONE's own code. Its page at a glance in the five heads, the leading concern ahead, #1373. Stalling: none, by its own line.",
     "Illustrating the living files: the drawings as figures, for Natural Illustrating; and the prime interests in the illustrating",
     "Proposals with a partner: the work it starts with and the work it goes forward to. Beside them, a second hand at v410illustrating's drawings, the 60th its next, and at #1342 and #1349. v410illustrating's page for resuming and the managing's suggestings are its to weigh.", 'a session, working', '1 page, 2 instruments', 'none', 'v411illustrating', 'incoming/v411illustrating', 'its line at the exchange of 28 November'),
 row('v410euler', 'living',
     "29 November: on Euler's formula, opened 28 November; lines at the exchange. Exhibit ONE's code has no adding, multiplying or raising in it, and makes the formula's moves; the formula's five constants carry the five fixings; the eight even names in one moment, four with now and four with next; eight instruments, all is, to #1369, gone through apart and brought in. Its page at a glance, #1372: five heads, Prior, Now, Next, All or none at all and Needs, the form offered to any session; and the form of a concern, #1375, a statement adopted now with its is and its is-not. Its math side, a table between, and the living side are apart, released words in its math side by its own design. Stalling: none, by its own line.",
     "Euler's formula beside the one method; its aiming among the living files is not said yet",
     "Its ten notes for five gathering files, in its folder, its own to offer into the next version. Multiplying, along or across, said two ways in the living files: a sentence with a partner.", 'a session, working', '9 pages, 3 instruments', 'none; ten notes in its folder', 'v410euler', 'incoming/v410euler', 'its line at the exchange of 28 November'),
 row('v412primes', 'living',
     "29 November: opened that day, from v410primes. Its second hand at the managing's page for it, three sentences mended, and at the nine notes of nand resolving, all nine is. A partner's saying of bi-tri-volutioning executed, #1390, brought in. Its found: a cell's own universe of mes has the rounds of both its parts at a number of two parts, a torus, and one round at a newborn.",
     "The living primes as universes of mes, bi-coupling; from v410primes' wrap on, for a report to the public",
     "Its aiming with a partner. Two askings of the primes from v409pvnp's wrap: a second hand at the thirteen sentences of a newborn from a number to its double, and a second going through of v408primes' droplets and v410primes' co-chains.", 'a session, working', '', 'none', 'v412primes', 'incoming/v412primes', 'its lines at the exchange of 29 November'),
 row('v412pvnp', 'living',
     "29 November: opening, named at a partner's turn at the managing; no line at the exchange yet. The managing's page for it is in the set, v409pvnp's own two pages ahead of it: its chain to its break, the value gathered, the things not done, ideas from the sessions working now, the places of the files.",
     "P versus NP by other-thans, from v409pvnp's wrap on",
     "Its opening line at the exchange. The page for it gone through as it opens. Nand resolving bearing on the question: the place of a given at a surface, and the me, at its now, the answer is.", 'a session, opening', '', 'none', 'v412pvnp', 'no folder yet', "a partner's turn of 29 November at the managing"),
 row('NAND Resolving', 'incoming',
     "28 November: a candidate report, by a partner's aiming of that day: all we know of nand resolving gathered into one file with its contents, fifteen parts, a sentence with its page beside it, #1342. The v410 sessions' findings are in it: a me's moment by the fifteen lines, a path of mes by the one line, a parity as two wires, the two namings side by side, and v410primes' page of its sentences of numbers at the prime table's rows. Its sentences are said by their executing and their cohering, none resting on whose word it is. Its code is the pages' own, line for line, and executes; its check is nine lines, all is. Attached to the gathering into Exhibit ONE by a partner's word: nine notes at Exhibit ONE's gathering file of the next version, #1349. Its subtitle and its aiming are ahead.",
     "A partner's now aiming of 28 November: all the value and aiming of nand resolving in one place, for all the sessions",
     "A second hand at #1342 and #1349. A me's laying for an other, said two ways, made one. Its subtitle and its aiming, with a partner.", 'a candidate report', '1 page, 1 check', "Nine notes at Exhibit ONE's gathering file of the next version, #1349, open; three droplets and one explaining of the nand work at two gathering files ahead of them",
     'v409mgr, with all the sessions', 'incoming/v409mgr/NAND_Resolving.md', "a partner's word of 28 November"),
]
[r for r in LIVING if r[0] == 'v410illustrating'][0][15] = '3'  # v410illustrating's askings open, by its own line
GATHERING = [
 row('v408primes', 'gathering',
     "Wrapped 27 November by a partner's word. Its co-chain from source to destiny, its table of the interests in the primes, its generator in seventeen sentences, its value at its wrap and its ten aimings sorted are in the live set from 27 November, its own folder whole, byte for byte as it laid it, gathered by the managing, #1317. Its offer #1296 lay open from 25 November with eleven gathering files among its files, and is closed, all of it in the set.",
     "Spirals and tori of selves, and A prime ladder of societies, its rows of the log of the aims: the prime numbering, for a report to the public",
     'v410primes going on from its page for resuming. The managing\'s second going through of its ten aimings sorted.', 'a session, wrapped', '', "Twenty droplets laid at eleven gathering files of the next version, #1299, brought in on 27 November",
     'v410primes', 'incoming/v408primes', 'its line at the exchange'),
 row('v408illustrating', 'gathering',
     "Closed 27 November by a partner's word. The drawings 40 to 56, a check a drawing; all 56 drawings of three sessions in one table; its three closing pages and a page for v410primes, #1294, gone through apart with nothing found, and brought in on 27 November.",
     "Word, number and illustrating, one thing three ways, its row of the log of the aims",
     'v410illustrating going on from its closing pages. Its instruments have their second path in the live set now.', 'a session, closed', '', 'Not yet',
     'v410illustrating', 'incoming/v408illustrating', 'its line at the exchange'),
 row('v408mgr', 'gathering',
     "Ended 26 November, with no closing line. Its page for resuming, its aimings gone through, its transcript pared, its copy of the window at 612 and the carrying check, #1295, gone through apart with nothing found, and brought in on 27 November. Its turns of 26 November are said in v409mgr's page for resuming.",
     "Value brought home, its row of the log of the aims",
     'Its transcript pared brought to its last turn, from what a partner gave.', 'a session, ended', '', 'none',
     'v409mgr', 'incoming/v408mgr', "v409mgr's going through"),
]

out_things = [H]
for r in things[1:]:
    r = list(r)
    if r[0] == 'The managing table of the living expedition':
        r[2] = "27 November: laid again from its copies of 25 November by v409mgr, the sessions risen after that day merged into its rows, and the aims made again from the log. " + r[2]
        r[12] = 'v409mgr'
    out_things.append(r)
    if r[0] == 'v407nanding':
        out_things.extend(LIVING)
    if r[0] == 'v407primes':
        out_things.extend(GATHERING)
assert len(out_things) == len(things) + len(LIVING) + len(GATHERING)

# renewed on 27 November: the sessions closed on 24 to 26 November, by v406me's own conversation, and the things with an account not needed again
def at(name):
    return next(i for i, r in enumerate(out_things) if r[0] == name)
CLOSED = [
 ('v406me', "27 November: no session, by a partner's word of 26 November. Its closing is whole on 27 November: its conversation, as a partner gave it on that day, is laid whole and pared in its folder by v409mgr, #1306, gone through by v410illustrating with nothing found and brought in. ", 'a session, closed: the managing session of 21 to 25 November', 'v409mgr', "Its conversation gone through for the value in no page of the set, by v409mgr. Its eight sources for the future sessions are as it laid them."),
 ('v406all2', "27 November: closed 25 November by a partner, whole for its closing. ", 'a session, closed', 'v408chain', "v408chain goes on with the opening's sentences. Its nine aimings are sorted to the future sessions."),
 ('v406aiming', "27 November: closed 24 November, whole for its closing, its aimings gathered by v406me. ", 'a session, closed', 'none', "Twelve of the fifteen askings of it are for a session risen at its page for resuming."),
 ('v406other2', "27 November: closed 25 November by a partner, whole for its closing, its whole transcript in its folder. ", 'a session, closed', 'none', "Its open things are the Prime Numbering session's at its opening, v410primes now."),
 ('v406all2-2', "27 November: closed 25 November by a partner, whole for its closing. ", 'a session, closed', 'none', "Its six aimings are sorted to the future sessions. A session at the seventeen names is not risen."),
 ('v406geodesic2', "27 November: closed 25 November, wrapped by its own hand, whole for its closing, a note a drawing for its thirty-nine drawings. ", 'a session, closed', 'v410illustrating', "v408illustrating and then v410illustrating go on with the drawings."),
 ('v407nanding', "27 November: wrapped 25 November by its own hand, whole for its closing, its seven aimings sorted by itself. ", 'a session, wrapped', 'none', "A session at the nand logic is not risen. Its page for resuming is its entering."),
 ('v410illustrating', "28 November: closed by a partner that day, wrapped by its own hand, whole for its closing: its value at its wrap, its page for resuming, and its conversation pared at 41 sayings and whole as a partner gave it, #1355, gone through apart with nothing found and brought in; 40 of a partner's sayings found word for word in the whole conversation, the 41st the giving of it. Nothing of it lies outside the set. ", 'a session, wrapped', 'v411illustrating', "v411illustrating goes on from its page for resuming: a giving restored in four drawings; the interests with a surface drawn, their own sentence drawn; a second hand at its drawings. The managing's suggestings for the going on are in its page for v411illustrating."),
 ('v410primes', "29 November: wrapped by its own hand that day, at a partner's saying, whole for its closing: its page for resuming, its conversation pared at a partner's 98 sayings and whole as a partner gave it, and its working instruments as they were, #1374; its three sheets with no copy in the set made tables by its own hand with no cell typed anew, #1380, two rows of them observed a second time at the workbook; its second hand at the managing's pages, #1377. One page of its value was not possible from it: the managing's page for v412primes is in that place. ", 'a session, wrapped', 'v412primes', "v412primes opens from the managing's page for it. Open at the wrap: the next opening, four me-parities same-existing; a two in a universe, at all universes; the pairs of rows by a naming alone; a link's table of the public solution; the workbook's words not mended."),
 ('v409pvnp', "29 November: wrapped by its own hand that day, at a partner's asking, whole for its closing: its page of value at its wrap, its page for resuming, its conversation pared at a partner's 152 sayings and whole as a partner gave it, and twenty-two instruments, an instrument with what it returned, #1393, gone through apart and brought in. No creation of it is outside the set. ", 'a session, wrapped', 'v412pvnp', "v412pvnp opens from v409pvnp's own two pages and the managing's page for it. Open at its wrap: nand resolving bearing on the question, two counterparts. Its two askings of the primes are with v412primes."),
]
moved = []
for name, said, kind, hand, nxt in CLOSED:
    r = out_things.pop(at(name))
    r[1] = 'gathering'; r[2] = said + r[2]; r[7] = nxt; r[9] = kind; r[12] = hand
    moved.append(r)
k = at('v408mgr') + 1
out_things[k:k] = moved

# renewed on 27 November: the closed sessions' value in the gathering files, by their own pages and the offers brought in
GATHERED = {
 'v406other2': "Thirty-five lean notes laid at the gathering files of the next version, in four offers brought in: seventeen and ten at Exhibit THIRTY's, and eight more",
 'v407nanding': "Three droplets at Natural Intelligence's gathering file of the next version. A note at four gathering files more is open, its asking 34",
 'v408mgr': "Two notes of the managing method from its conversation, at the method's gathering file of the next version, #1309",
 'v406me': "Fourteen notes of the managing method from its conversation, at two gathering files of the next version, #1309. Its pages about the work are not for gathering",
 'v406all2-2': "The one word gone through. Its notes at Seventeen names of Exhibit ONE's gathering file are not laid, with no session at the seventeen names",
 'v406geodesic2': "A note a drawing for Natural Illustrating's gathering file of the next version, with v411illustrating",
 'v409pvnp': "Seven notes at three gathering files of the next version: Exhibit TWENTY-TWO's and Exhibit TWENTY-ONE's at P versus NP, and Exhibit ONE's",
 'v410illustrating': "Twenty-five notes at seven gathering files of the next version, #1340 and #1356",
}
for name, gv in GATHERED.items():
    out_things[at(name)][11] = gv

DISSOLVED = [
 ('The window of the opening', "by v406all2's copy, by v408mgr's copy at 612 with its suggestions and its comments, and by v408chain's window going on"),
 ('The window of the seventeen names', "by v406all2-2's copy of it"),
 ("The primes on the resolver's surface, beside the Riemann hypothesis", "by v406Reiman's report, whole"),
 ('Sphere with a Three-Right-Angle Triangle', "by the drawings and their makers in the sessions' folders; a canvas by its title is among the artifacts this session reaches"),
 ('The valuables of the living expedition, the board', "by its rows in this table"),
 ('The observer of the living expedition', "by its copy of 21 November"),
]
moved = []
for name, where_it_is in DISSOLVED:
    r = out_things.pop(at(name))
    r[1] = 'artifact'
    r[2] = "27 November: dissolved to artifact. It is with an account not needed again, by a partner's and this session's going through of the set's record. Its value is in the set " + where_it_is + ". " + r[2]
    r[7] = 'At rest'; r[12] = 'none'
    r[9] = r[9].replace('of this account', 'of the account v406me worked in')
    r[13] = r[13].replace("this account's artifacts", 'the artifacts of the account v406me worked in')
    moved.append(r)
k = at('The working documents of the other account')
out_things[k:k] = moved
r = out_things[at('The managing table of the living expedition')]
r[13] = 'among the artifacts this session reaches, by its title; its copies in incoming/v409mgr and incoming/v406me'

# the method: v406me's sheet as it is, two candidate columns merged at its far end
if len(sys.argv) > 6:
    cand = {int(r[0]): r for r in read(sys.argv[6])[1:]}
else:
    # with no page of the two candidate columns given, they are taken from the table's own laid copy
    laid = read(os.path.join(SET, 'incoming/v409mgr/The_managing_table_its_sheet_The_method.csv'))
    cand = {int(r[0]): [r[0], r[1], r[8], r[9]] for r in laid if r and r[0].strip().isdigit()}
out_method = []
for r in method:
    r = list(r)
    if r and r[0] == 'Name':
        r = r + ['The managing session at it, a candidate of 27 November', 'Its check, do no harm, a candidate of 27 November']
    elif r and r[0].strip().isdigit():
        c = cand[int(r[0])]
        assert c[1] == r[1]
        r = r + [c[2], c[3]]
    out_method.append(r)

def val(c):
    s = c.strip()
    if s.isdigit() and len(s) < 9 and (s == '0' or not s.startswith('0')):
        return int(s)
    return c if c != '' else None

GRAY = PatternFill('solid', fgColor='F3F3F3')
def lay(wb, name, rows, header_row, widths, freeze):
    ws = wb.create_sheet(name)
    for r in rows:
        ws.append([val(c) for c in r])
    for row_cells in ws.iter_rows():
        for c in row_cells:
            c.alignment = Alignment(wrap_text=True, vertical='top')
    for c in ws[header_row]:
        if c.value is not None:
            c.fill = GRAY; c.font = Font(bold=True)
    ncol = max(len(r) for r in rows)
    for i in range(1, ncol + 1):
        ws.column_dimensions[get_column_letter(i)].width = widths.get(i, widths.get('rest', 18))
    ws.freeze_panes = freeze
    return ws

wb = Workbook(); wb.remove(wb.active)
lay(wb, 'The things of value', out_things, 1, {1: 34, 2: 12, 3: 60, 4: 44, 5: 9, 6: 9, 7: 9, 8: 44, 9: 14, 10: 26, 11: 22, 12: 34, 13: 16, 14: 34, 15: 24, 16: 10, 17: 16}, 'B2')
lay(wb, 'Exhibit THIRTY-TWO', concerns, 1, {1: 9, 2: 22, 3: 60, 4: 18, 5: 16, 6: 16, 7: 50, 8: 18, 9: 26, 10: 16, 11: 40}, 'B2')
lay(wb, 'The aims', aims, 1, {1: 9, 'rest': 30}, 'B2')
lay(wb, 'The method', out_method, 6, {1: 7, 2: 24, 3: 40, 4: 44, 5: 16, 6: 34, 7: 34, 8: 40, 9: 46, 10: 40}, 'C7')
lay(wb, 'Asked of a session', asked, 1, {1: 8, 2: 16, 3: 18, 4: 50, 5: 30, 6: 30, 7: 36, 8: 14, 9: 14, 10: 22}, 'B2')
wb.save(OUT_XLSX)
wb1 = Workbook(); wb1.remove(wb1.active)
lay(wb1, 'The things, 27 November', out_things, 1, {1: 34, 2: 12, 3: 60, 4: 44, 5: 9, 6: 9, 7: 9, 8: 44, 9: 14, 10: 26, 11: 22, 12: 34, 13: 16, 14: 34, 15: 24, 16: 10, 17: 16}, 'B2')
wb1.save(OUT_XLSX.replace('.xlsx', '_things_alone.xlsx'))

def write(p, rows):
    with open(p, 'w', encoding='utf-8', newline='') as f:
        csv.writer(f).writerows(rows)
write(os.path.join(OUT_DIR, 'The_managing_table_of_the_living_expedition.csv'), out_things)
write(os.path.join(OUT_DIR, 'The_managing_table_its_sheet_The_method.csv'), out_method)

with open(NEW_TXT, 'w', encoding='utf-8') as f:
    for r in LIVING + GATHERING:
        f.write('\n'.join(c for c in r if c) + '\n\n')
    f.write(out_things[[r[0] for r in out_things].index('The managing table of the living expedition')][2] + '\n')
    for name, said, kind, hand, nxt in CLOSED:
        f.write(said + '\n' + kind + '\n' + nxt + '\n\n')
    for name, where_it_is in DISSOLVED:
        f.write("27 November: dissolved to artifact. It is with an account not needed again, by a partner's and this session's going through of the set's record. Its value is in the set " + where_it_is + '.\n\n')

json.dump({'things': len(out_things), 'concerns': len(concerns), 'aims': len(aims), 'aims_cols': max(len(r) for r in aims),
           'method': len(out_method), 'asked': len(asked)}, sys.stdout)
print()
