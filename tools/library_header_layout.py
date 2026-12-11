"""Center the three library headings using installed English glyph advances."""
import struct
from sp_disc import EXE, sha, require
from inspect_english_runtime import B_BASE
from bazaar_backlog import foff

START, END = 0x21717c, 0x2171c4
WIDTH_MAP = 0x81f1a0
LABELS = {0x4b0368: 'Robot Library', 0x4b03a0: 'Characters', 0x4b0350: 'Glossary'}
PREIMAGE = 'f71ffb0a24a64936ca5ee44acbde2328ca066698f3d2df390fa95201779c0bb9'


def program():
    # Replace strlen-based centering inline. The three guarded headings are
    # ASCII; the installed width map is also used by the English menu printer.
    # Preserve the native center: x=-290 + (16 source bytes * 21 / 4) = -206.
    return struct.pack('<18I',
        0x8e910000,  # lw s1,0(s4): heading
        0x02202021,  # move a0,s1
        0x3c080082,  # lui t0,0x82
        0x2508f1a0,  # addiu t0,t0,-0xe60: width map
        0x00001021,  # move v0,zero: pixel width
        0x90830000,  # loop: lbu v1,0(a0)
        0x10600005,  # beqz v1,done
        0x24840001,  # delay: next character
        0x01034821,  # addu t1,t0,v1
        0x9129ffe0,  # lbu t1,-32(t1)
        0x1000fffa,  # b loop
        0x00491021,  # delay: add glyph advance
        0x241600a8,  # done: 168-pixel reference span
        0x02c2b023,  # subu s6,s6,v0
        0x0016b043,  # sra s6,s6,1: signed half difference
        0x00000000,
        0x0c000000 | 0x214e50 >> 2,  # unchanged heading format accessor
        0x327000ff)  # delay: preserve heading alpha


def apply(exe):
    old = exe[START-B_BASE:END-B_BASE]; new = program()
    require(len(new) == END-START, 'Header code allocation')
    require(sha(old) == PREIMAGE or old == new, 'Header code preimage')
    widths = exe[foff(WIDTH_MAP):foff(WIDTH_MAP)+96]
    require(sha(widths) == 'cbdaa41b6927f5bc5ea20da970329a84e955d0f091186abdbcf705eb8fb302c1', 'Header glyph map drift')
    require(sha(exe[0x47a690-B_BASE:0x47a6b0-B_BASE]) == '0a9f38375f17aaacfb67b711babb1ea7ecb5c3840197785d92089999428df348', 'Header format drift')
    labels = []
    for va, label in LABELS.items():
        require(exe[va-B_BASE:va-B_BASE+len(label)+1] == label.encode()+b'\0', 'Heading identity')
        width = sum(widths[ord(c)-32] for c in label)
        x = 30+(168-width)//2
        require(x >= 24 and x+width <= 204, 'Heading outside title interior')
        labels.append(dict(text=label,screen_x=x,pixel_width=width,center=114))
    out = exe[:START-B_BASE]+new+exe[END-B_BASE:]
    require(len(out) == len(exe), 'Executable size')
    return out, dict(code_range=[START,END],labels=labels,
        original_font_style_size_and_y_preserved=True,all_other_executable_bytes_identical=True)


def build(disc):
    exe, report = apply(disc.read(EXE))
    return {EXE:exe}, report
