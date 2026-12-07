#!/usr/bin/env python3
# Adds Turkish letters to the Adafruit GFX font headers of esp32-weather-epd.
# Copyright (C) 2026  EMalikArslan
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""Add the Turkish letters to the generated font headers.

Written on 2026-12-07 for the fork
<https://github.com/EMalikArslan/esp32-weather-epd-TR>.

The font headers hold the characters 0x20..0xFF of ISO-8859-1. Six Turkish
letters are not part of that set. ISO-8859-9 (Latin-5) puts them where
ISO-8859-1 has the Icelandic letters, so this script replaces those six glyphs
in every header and leaves all other glyphs exactly as they are:

    0xD0  Eth    -> G with breve          0xF0  eth    -> g with breve
    0xDD  Y acute -> I with dot above     0xFD  y acute -> dotless i
    0xDE  Thorn  -> S with cedilla        0xFE  thorn  -> s with cedilla

The glyphs are rendered the same way as fonts/fontconvert/fontconvert.c does
(FreeType, 141 dpi, monochrome, TrueType interpreter version 35).

Usage (from the repository root):
    python3 fonts/add_turkish_glyphs.py          patch the headers in place
    python3 fonts/add_turkish_glyphs.py --check  report only, write nothing

Requires freetype-py (pip install freetype-py). Running it again is harmless.
"""

import ctypes
import pathlib
import re
import sys

import freetype

DPI = 141  # same as fontconvert.c
FIRST, LAST = 0x20, 0xFF

# code in the header -> (Unicode code point to draw, name used in the comment)
TURKISH = {
    0xD0: (0x011E, "G breve"),
    0xDD: (0x0130, "I dot above"),
    0xDE: (0x015E, "S cedilla"),
    0xF0: (0x011F, "g breve"),
    0xFD: (0x0131, "dotless i"),
    0xFE: (0x015F, "s cedilla"),
}

ROOT = pathlib.Path(__file__).resolve().parent.parent
TTF_DIR = ROOT / "fonts" / "ttf"
HEADER_DIR = ROOT / "platformio" / "lib" / "esp32-weather-epd-assets" / "fonts"

GLYPH_LINE = re.compile(
    rb"^  \{ *(\d+), *(\d+), *(\d+), *(\d+), *(-?\d+), *(-?\d+) \}(.*)$"
)


def use_truetype_interpreter_35():
    """fontconvert.c selects interpreter version 35 for crisper 1-bit glyphs."""
    version = ctypes.c_uint(35)
    freetype.FT_Property_Set(
        freetype.get_handle(), b"truetype", b"interpreter-version",
        ctypes.byref(version),
    )


def render(face, codepoint):
    """Return (width, height, xAdvance, xOffset, yOffset, packed bitmap)."""
    face.load_char(codepoint, freetype.FT_LOAD_TARGET_MONO)
    face.glyph.render(freetype.FT_RENDER_MODE_MONO)
    bitmap = face.glyph.bitmap
    width, height, pitch, buffer = bitmap.width, bitmap.rows, bitmap.pitch, bitmap.buffer
    packed = bytearray((width * height + 7) // 8)
    n = 0
    for y in range(height):
        for x in range(width):
            if buffer[y * pitch + x // 8] & (0x80 >> (x & 7)):
                packed[n // 8] |= 0x80 >> (n & 7)
            n += 1
    return (width, height, face.glyph.advance.x >> 6, face.glyph.bitmap_left,
            1 - face.glyph.bitmap_top, bytes(packed))


def parse(header):
    """Split a header into its name, bitmap bytes, glyph rows and tail."""
    lines = header.split(b"\n")
    name = re.match(rb"const uint8_t (\w+)Bitmaps\[\] PROGMEM = \{", lines[0]).group(1)
    table_start = lines.index(b"const GFXglyph " + name + b"Glyphs[] PROGMEM = {")
    bitmaps = bytes(int(v, 16) for v in re.findall(
        rb"0x([0-9A-F]{2})", b"\n".join(lines[1:table_start])))
    rows, i = [], table_start + 1
    while (match := GLYPH_LINE.match(lines[i])):
        offset, width, height, advance, x_offset, y_offset = map(int, match.groups()[:6])
        data = bitmaps[offset:offset + (width * height + 7) // 8]
        rows.append([width, height, advance, x_offset, y_offset, data, match.group(7)])
        i += 1
    if len(rows) != LAST - FIRST + 1:
        raise ValueError("expected %d glyphs, found %d" % (LAST - FIRST + 1, len(rows)))
    return name, rows, lines[i:]


def build(name, rows, tail):
    """Write the header back in the layout fontconvert.c produces."""
    bitmaps = b"".join(row[5] for row in rows)
    out = [b"const uint8_t " + name + b"Bitmaps[] PROGMEM = {"]
    for i in range(0, len(bitmaps), 12):
        chunk = b", ".join(b"0x%02X" % v for v in bitmaps[i:i + 12])
        out.append(b"  " + chunk + (b"," if i + 12 < len(bitmaps) else b" };"))
    out += [b"", b"const GFXglyph " + name + b"Glyphs[] PROGMEM = {"]
    offset = 0
    for width, height, advance, x_offset, y_offset, data, comment in rows:
        out.append(b"  { %5d, %3d, %3d, %3d, %4d, %4d }%s"
                   % (offset, width, height, advance, x_offset, y_offset, comment))
        offset += len(data)
    approx = b"// Approx. %d bytes" % (offset + (LAST - FIRST + 1) * 7 + 7)
    tail = [approx if line.startswith(b"// Approx.") else line for line in tail]
    return b"\n".join(out + tail)


def patch(header_path, face, check_only):
    """Patch one header. Returns (untouched glyphs that differ from a fresh
    render, whether the file changed)."""
    original = header_path.read_bytes()
    name, rows, tail = parse(original)
    if build(name, rows, tail) != original:
        raise ValueError("cannot reproduce the layout of %s" % header_path.name)
    different = 0
    for code in range(FIRST, LAST + 1):
        row = rows[code - FIRST]
        if code in TURKISH:
            codepoint, label = TURKISH[code]
            end = b" };" if code == LAST else b","
            row[:6] = render(face, codepoint)
            row[6] = end + b"   // 0x%02X U+%04X %s" % (code, codepoint, label.encode())
        elif tuple(row[:6]) != render(face, code):
            different += 1
    patched = build(name, rows, tail)
    if patched != original and not check_only:
        header_path.write_bytes(patched)
    return different, patched != original


def main():
    check_only = "--check" in sys.argv[1:]
    use_truetype_interpreter_35()
    changed = 0
    for font_file in sorted(TTF_DIR.iterdir()):
        font_name = font_file.stem.replace("-", "_")
        face = freetype.Face(str(font_file))
        missing = [label for codepoint, label in TURKISH.values()
                   if face.get_char_index(codepoint) == 0]
        if missing:
            # The font cannot show Turkish text; its headers are left as they are.
            print("%-22s skipped, no glyph for: %s" % (font_name, ", ".join(missing)))
            continue
        headers = sorted((HEADER_DIR / font_name).glob(font_name + "_*pt8b.h"))
        different = 0
        for header_path in headers:
            size = int(re.search(r"_(\d+)pt8b\.h$", header_path.name).group(1))
            face.set_char_size(size << 6, 0, DPI, 0)
            header_different, header_changed = patch(header_path, face, check_only)
            different += header_different
            changed += header_changed
        note = "" if different == 0 else (
            "  (%d untouched glyphs differ from a render with this FreeType)" % different)
        print("%-22s %2d headers%s" % (font_name, len(headers), note))
    print("%d header(s) %s" % (changed, "would change" if check_only else "changed"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
