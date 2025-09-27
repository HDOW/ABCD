import time
import sys
import itertools
import os
import shutil
import pyfiglet

# Warna ANSI
COLOR_CODES = [
    "\033[91m",  # merah
    "\033[92m",  # hijau
    "\033[93m",  # kuning
    "\033[94m",  # biru
    "\033[95m",  # ungu
    "\033[96m",  # cyan
    "\033[97m",  # putih
]
RESET = "\033[0m"

# Lirikee + durasi tampilee (detik)
lyrics = [
    ("Do you ever feel the need", 1.0),
    ("to", 0.1),
    ("get away from me?", 1.0),
    ("Do I bore you?", 1.0),
    ("Or do you want to", 1.0),
    ("take me from this crowded place?", 1.1),
    ("to", 0.1),
    ("Somewhere we can find some peace", 1.1),
    ("And the world", 0.8),
    ("is ours ", 0.9),
    ("to", 0.05),
    ("kee..", 0.001),
    ("ee", 0.001),
    ("eee", 0.001),
    ("eeeep..", 0.4),
    ("", 0.8),
    ("Heemmm...", 0.6),

]

def clear_screen():
    """clear layar terminal"""
    os.system("cls" if os.name == "nt" else "clear")

def animated_ascii_per_char(text, font="slant", delay=0.0001, color="\033[97m"):
    """print teks ASCII art muncul per huruf, posisi center"""
    ascii_text = pyfiglet.figlet_format(text, font=font)
    lines = ascii_text.splitlines()

    # Ambil lebar terminal
    term_width = shutil.get_terminal_size().columns

    for row in lines:
        centered_row = row.center(term_width)  # posisi ke tengah
        for char in centered_row:
            sys.stdout.write(color + char + RESET)
            sys.stdout.flush()
            time.sleep(delay)
        sys.stdout.write("\n")

def main():
    color_cycle = itertools.cycle(COLOR_CODES)
    for line, duration in lyrics:
        clear_screen()
        color = next(color_cycle)
        animated_ascii_per_char(line, font="slant", color=color)
        time.sleep(duration)

if __name__ == "__main__":
    main()
