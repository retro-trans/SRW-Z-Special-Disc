"""Execute the unchanged startup substitution code in a bounded MIPS model.

Runs the actual formatter/search/copy instructions, not replacements in Python.
This checks the local startup routine only, not BIOS/IOP or console behavior.
"""
import struct
from unicorn import Uc, UcError, UC_ARCH_MIPS, UC_MODE_MIPS64, UC_MODE_LITTLE_ENDIAN
from unicorn import UC_HOOK_CODE, UC_HOOK_MEM_WRITE
from unicorn.mips_const import UC_MIPS_REG_A0, UC_MIPS_REG_A1, UC_MIPS_REG_A2
from unicorn.mips_const import UC_MIPS_REG_SP, UC_MIPS_REG_GP, UC_MIPS_REG_PC
from ps2_elf_layout import headers
from sp_disc import require

SITES = ((0x4728f4, 6, 276), (0x472930, 6, 276),
         (0x472934, 4, 87), (0x472954, 4, 21))


def file_offset(exe, va, length=1):
    for _, h in headers(exe):
        if h[0] == 1 and h[2] <= va and va + length <= h[2] + h[4]:
            return h[1] + va - h[2]
    raise ValueError('Unmapped file-backed address: ' + hex(va))


def trace(exe):
    machine = Uc(UC_ARCH_MIPS, UC_MODE_MIPS64 | UC_MODE_LITTLE_ENDIAN)
    # Address zero deliberately unmapped. All game file-backed segments fit.
    machine.mem_map(0x100000, 0x800000)
    for _, h in headers(exe):
        if h[0] == 1 and h[4]:
            machine.mem_write(h[2], exe[h[1]:h[1]+h[4]])
    machine.reg_write(UC_MIPS_REG_SP, 0x8ff000)
    machine.reg_write(UC_MIPS_REG_GP, 0x800000)
    searches, copies, writes = [], [], []

    def call(uc, address, size, _):
        if address in (0x1a5800, 0x1a5640):
            row = dict(pc=address, destination=uc.reg_read(UC_MIPS_REG_A0),
                       source=uc.reg_read(UC_MIPS_REG_A1), count=uc.reg_read(UC_MIPS_REG_A2))
            (searches if address == 0x1a5800 else copies).append(row)

    def write(uc, access, address, size, value, _):
        writes.append((address, size))

    machine.hook_add(UC_HOOK_CODE, call)
    machine.hook_add(UC_HOOK_MEM_WRITE, write)
    error = None
    try:
        # Skip unrelated memory-card driver init; include all digit formatters.
        machine.emu_start(0x1998f0, 0x1999d0, count=100000)
    except UcError as exc:
        error = str(exc)
    result = dict(completed=machine.reg_read(UC_MIPS_REG_PC) == 0x1999d0 and error is None,
                  error=error, pc=machine.reg_read(UC_MIPS_REG_PC), searches=searches, copies=copies)
    if not result['completed']:
        return result
    require(len(searches) == len(copies) == 4, 'Startup call count drift')
    allowed = [(0x4728d0,0x4728d8), (0x4728d8,0x4728e0), (0x4728e0,0x4728e8),
               (0x7f877c,0x7f877e), (0x7f8780,0x7f8782),
               (0x7f8784,0x7f8786), (0x7f8788,0x7f878a)]
    for (pointer, count, expected), search, copy in zip(SITES, searches, copies):
        target = struct.unpack_from('<I', exe, file_offset(exe, pointer, 4))[0]
        off = file_offset(exe, target)
        end = exe.index(b'\0', off)
        marker = exe[off:end].find(bytes.fromhex('8258') * (count//2))
        require(marker >= 0 and copy['destination'] == target+marker, 'Wrong substitution target')
        require(search['destination'] == target and copy['count'] == count, 'Startup argument drift')
        actual = bytes(machine.mem_read(target, end-off+1))
        digits = ''.join(chr(ord(c)+0xfee0) for c in str(expected)).encode('cp932')
        require(len(digits) == count, 'Expected digit width drift')
        predicted = exe[off:off+marker] + digits + exe[off+marker+count:end+1]
        require(actual == predicted, 'Message changed outside its runtime placeholder')
        allowed.append((target+marker,target+marker+count))
    require(all(any(lo <= p and p+n <= hi for lo,hi in allowed) for p,n in writes),
            'Startup write outside formatted buffers, driver flags or placeholders')
    result.update(substitutions_verified=4, only_expected_writes=True)
    return result
