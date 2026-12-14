"""Prime Numbers: The Universal Method of Intelligence.

Redraw the sheets from the code in this folder.

Run:    python redraw_all.py
Needs:  Python 3 with numpy, matplotlib and pillow.
Makes:  a folder 'redrawn' beside this file, holding the pictures.

The script works in a temporary folder of its own and changes nothing else.
"""
import os
import pathlib
import shutil
import tempfile

import matplotlib

matplotlib.use("Agg")

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "redrawn"

# the code of each sheet, the picture it makes, and the list of flat colours it is saved with
SHEETS = (
    ("sheet0_code.py", "sheet_0_first_contact.png", ("KEEP0", "KEEP")),
    ("sheet_code.py", "rotation_axis_rings.png", ("KEEP_SHEET1", "KEEP")),
    ("sheet2_code.py", "sheet_2_modules.png", ("KEEP2", "KEEP")),
    ("sheet3_code.py", "sheet_3_modules.png", ("KEEP3", "KEEP")),
    ("sheet4_code.py", "sheet_4_modules.png", ("KEEP4", "KEEP")),
    ("sheet5_code.py", "sheet_5_modules.png", ("KEEP5", "KEEP")),
    ("sheet6_code.py", "sheet_6_flow.png", ("KEEP6", "KEEP")),
    ("sheet7_code.py", "sheet_7_modules.png", ("KEEP7", "KEEP")),
    ("sheet8_code.py", "sheet_8_modules.png", ("KEEP8", "KEEP")),
    ("sheet9_code.py", "sheet_9_modules.png", ("KEEP9", "KEEP")),
    ("sheet10_code.py", "sheet_10_modules.png", ("KEEP10", "KEEP")),
)


# the drawing settings the sheets were made with, set here so that the lettering falls the same on any computer
STYLE = {
    "font.family": ["DejaVu Sans"],  # the font that comes with matplotlib; the lines of words were measured in it
    "font.size": 9.0,
    "axes.labelsize": 9.0,
    "axes.titlesize": 9.0,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 7.0,
    "ytick.labelsize": 7.0,
    "axes.linewidth": 0.6,
    "patch.linewidth": 0.6,
    "axes.spines.right": False,
    "axes.spines.top": False,
    "axes.titlelocation": "left",
    "legend.frameon": False,
    "xtick.major.size": 3.0,
    "xtick.major.width": 0.6,
    "ytick.major.size": 3.0,
    "ytick.major.width": 0.6,
    "savefig.dpi": 400.0,
}


def main():
    matplotlib.rcParams.update(STYLE)
    OUT.mkdir(exist_ok=True)
    work = pathlib.Path(tempfile.mkdtemp(prefix="prime_numbers_"))
    try:
        (work / ".cache").mkdir()
        for f in HERE.glob("*.py"):
            if f.name != pathlib.Path(__file__).name:
                shutil.copyfile(f, work / ".cache" / f.name)
        # each sheet's code looks for the others in <CS_WORKDIR>/.cache
        os.environ["CS_WORKDIR"] = str(work)
        for code, name, keeps in SHEETS:
            ns = {"__name__": "sheet"}
            source = (work / ".cache" / code).read_text(encoding="utf-8")
            exec(compile(source, code, "exec"), ns)
            fig = ns["fig"]
            for ax in fig.axes:  # the sheets have no frame line
                for spine in ax.spines.values():
                    spine.set_visible(False)
                ax.set_xticks([])
                ax.set_yticks([])
            keep = next(ns[k] for k in keeps if k in ns)
            ns["save_sheet"](fig, str(OUT / name), ns["SAVE_DPI"], keep)
            ns["plt"].close("all")
            print("drawn:", name)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    print("the sheets are in", OUT)


if __name__ == "__main__":
    main()
