# How to redraw the sheets

→ gathered into `gathering-value/The_Prime_and_Other-than_Numbers.md` at 8.2; the page stays whole, read as prior.

## What is here

- `sheet0_code.py` draws sheet 0, first contact.
- `sheet_code.py` draws sheet 1. It also holds the colours, sizes and helpers that every other sheet uses.
- `sheet2_code.py` to `sheet10_code.py` draw sheets 2 to 10. Each sheet's code first runs `sheet_code.py`.
- `flow_audit.py` reads the lettering of every sheet but sheet 6 and says which module uses which word. Sheet 6 is made from what it finds.
- `module7_video.py`, `module7_video_timed.py`, `module8_video.py`, `module13_video.py`, `module16_video.py`, `module16_stairs_video.py` and `turning_video.py` make the moving pictures.
- `redraw_all.py` redraws all the sheets in one go.

## The quick way, on any computer

1. Have Python 3 with `numpy`, `matplotlib` and `pillow`.
2. In this folder run: `python redraw_all.py`
3. The pictures appear in a new folder `redrawn/` beside the script.

The script works in a temporary folder of its own and changes nothing else. It was tried for this pack on a clean setup, where the session's figure helpers could not be found: all eleven sheets came out the same size as the pictures in `sheets/`; 10 of them the same point for point, and sheet 2 with no more than a faint step of tone in some points, which the eye does not see. That was with matplotlib 3.11; another version may set a line of words a hair differently.

## The way it was done in the session

Each sheet's code looks for the others in a folder named `.cache` inside the work folder (the work folder is named by the environment variable `CS_WORKDIR`). In a Claude session with the Claude Science tools:

1. Put the `.py` files of this folder into the work folder's `.cache`.
2. To redraw a sheet, run its code and save the figure:
   `exec(compile(open(code).read(), code, "exec"), globals())`, then `save_sheet(fig, "sheet_5_modules.png", SAVE_DPI, KEEP5)`.
3. Sheet 1 is saved with `KEEP_SHEET1`, sheet 0 with `KEEP0`, and sheets 2 to 10 with `KEEP2` to `KEEP10`.

There the code finds the figure-style helpers of the session by itself. Without them the code still draws, but the lettering can fall in another font and the lines of words no longer fit. `redraw_all.py` sets the same drawing settings itself, with the font that comes with matplotlib (DejaVu Sans), and takes the frame line off; so use the script, or set those settings first.

## Things to know before changing a sheet

- **Back up first.** Copy the code to `..._before_X.py`, then change the copy in place by exact replacement, and check that each replacement happened once.
- **One scale for all sheets.** Every sheet is drawn at 34.388 pixels to one unit of the drawing (320 dots per inch, 7.2 inches for 67 units). Lettering is 9, 8 and 7 point; sheet 0 alone has two larger sizes for its title.
- **Lines of words are set by measuring.** A statement is cut into lines by measuring each word at the size it is drawn, and the lines are then written into the code as they stand. A run of single digits, such as 1 0 1 1, is kept on one line.
- **Added height is a whole number of pixels**, so that adding below never shifts what is above. The bottom of a sheet is then written as the old bottom less so many pixels divided by `START_PX_PER_UNIT`. Sheets 0, 1, 7, 8, 9 and 10 are kept this way; do the same on the others at their next change.
- **Do no harm check.** Draw the sheet from the code as it stood and from the code as changed, and compare the two pictures as drawn, point for point: the first of the two that `save_sheet` returns, before the palette is chosen. Only the part that was meant to change may differ. The saved files cannot be compared this way when the content changes, since the palette of 256 colours is chosen anew for each picture.
- **Running a sheet's code overwrites short names** such as `s`, `a`, `b`, `x`, `y`, `i`, `n`. Names in a cell were given a `my_` start; loop names inside a module's code carry the module's number, such as `m24_i`.
- **A picture over 8000 pixels tall is shrunk by the chat app.** Sheets 2, 7, 8 and 9 are nearly there; new modules go on sheet 10. A new sheet's file and the name of its list of modules must be given to `flow_audit.py`.
- **After adding or taking off lettering:** run `flow_audit()`, write its three results into `sheet6_code.py` as `FLOW_COLS`, `FLOW_ROWS` and `FLOW_GROUPS`, mend `FLOW_NOTES`, and redraw sheet 6. The foot strip of sheet 1 and the headings of sheets 0 and 5 are worded so that they hold when a further sheet is added.
