#!/bin/sh
# Renews the three drawings: their widget sources, their words, and their SVG files.
set -e
here=$(cd "$(dirname "$0")" && pwd)
cd "$here"
python3 make_the_title_drawing.py
python3 make_the_walk_at_41.py
python3 make_twins_and_a_third.py
python3 jsx_to_svg.py the_title_drawing.widget.txt ../drawings/Logic_math_and_prime_numbers_are_now_living.svg
python3 jsx_to_svg.py the_walk_at_41.widget.txt ../drawings/The_walk_by_turns_to_the_crossing_at_41.svg
python3 jsx_to_svg.py twins_and_a_third.widget.txt ../drawings/Twin_primes_and_a_third_number_on_a_sixs_surface.svg
