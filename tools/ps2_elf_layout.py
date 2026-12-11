"""Pack the English ELF segment onto a fresh PS2 LOADFILE read block.

Keep runtime addresses and payload bytes unchanged. Apply as the final ELF
packaging step; use unpack_for_editing before legacy fixed-file-offset tools.
"""
import struct
from sp_disc import EXE, require, sha

CANONICAL_OFFSET = 0x3cb770
RUNTIME_VA = 0x81c970
BLOCK_SIZES = (0x10000, 0x8000, 0x4000, 0x2000, 0x1000)
SOURCE_URL = 'https://github.com/ps2dev/ps2sdk/blob/699ad5431159d79ba336abbd9e7564b82530f61e/iop/system/loadfile/src/eeelfloader.c'


def headers(exe):
    require(exe[:7] == b'\x7fELF\x01\x01\x01', 'Expected ELF32 little endian')
    po = struct.unpack_from('<I', exe, 28)[0]
    size, count = struct.unpack_from('<HH', exe, 42)
    require(size == 32 and po+size*count <= len(exe), 'Program header bounds')
    return [(po+i*size, struct.unpack_from('<8I', exe, po+i*size)) for i in range(count)]


def simulate_loadfile(exe, block):
    """Model the published LOADFILE ring-buffer read/transfer selection.

    Reject an invalid source window before simulating its DMA. This is a
    loader-model check, not BIOS execution or a physical-console test.
    """
    rows = headers(exe)
    require(rows[-1][0]+32 <= block, 'Header table exceeds initial read')
    loads = sorted((r for _, r in rows if r[0] == 1 and r[4]), key=lambda r:r[1])
    slots = [(0,b''),(0,b'')]; index = 0; cursor = 0; memory = {}; transfers = 0
    def read_next():
        nonlocal cursor
        data = exe[cursor:cursor+block]
        require(data, 'Unexpected EOF in loader model')
        slots[index] = (cursor,data); cursor += len(data)
    read_next()
    for row in loads:
        done = 0; result = bytearray()
        while done < row[4]:
            wanted = row[1]+done
            while wanted >= cursor:read_next()
            origin, data = slots[index]; local = wanted-origin
            if not 0 <= local < len(data):
                return dict(ok=False,block=block,segment_va=row[2],file_offset=wanted,
                            selected_buffer_offset=origin,selected_buffer_bytes=len(data),read_cursor=cursor)
            count = min(row[4]-done,len(data)-local)
            result.extend(data[local:local+count]); done += count
            index ^= 1; transfers += 1
        expected = exe[row[1]:row[1]+row[4]]
        require(bytes(result) == expected and len(result) == row[4], 'Loader payload mismatch')
        memory[row[2]] = sha(result)
    return dict(ok=True,block=block,transfers=transfers,loaded_payload_sha256=memory)


def layout(exe):
    rows = headers(exe)
    english = [(at,r) for at,r in rows if r[0] == 1 and r[2] == RUNTIME_VA and r[4]]
    require(len(english) == 1, 'English segment identity')
    at, row = english[0]
    require(row[3] == RUNTIME_VA and row[4] == row[5] and row[6:] == (7,128), 'English segment attributes')
    require(row[1]+row[4] <= len(exe), 'English segment exceeds file')
    markers = [(p,r) for p,r in rows if r[0] == 1 and r[2] == 0x81c600 and r[4:6] == (0,0)]
    require(len(markers) == 1, 'Native terminal marker identity')
    other_end = max(r[1]+r[4] for _,r in rows if r[0] == 1 and r[4] and r[2] != RUNTIME_VA)
    target = ((other_end+0xffff)//0x10000)*0x10000 + RUNTIME_VA%128
    require(target > CANONICAL_OFFSET and other_end <= CANONICAL_OFFSET, 'Unsupported ELF layout')
    return at,row,markers[0][0],target


def unpack_for_editing(exe):
    at,row,marker,target = layout(exe)
    if row[1] == CANONICAL_OFFSET:return exe
    require(row[1] == target, 'Unknown packed segment offset')
    require(not any(exe[CANONICAL_OFFSET:target]), 'Nonzero packaging gap')
    end = target+row[4]
    require(len(exe) == (end+15)//16*16 and not any(exe[end:]), 'Unexpected ELF trailer')
    out = bytearray(exe[:CANONICAL_OFFSET]+exe[target:end])
    struct.pack_into('<I',out,at+4,CANONICAL_OFFSET)
    struct.pack_into('<I',out,marker+4,len(out))
    return bytes(out)


def apply(exe):
    original = unpack_for_editing(exe)
    at,row,marker,target = layout(original)
    require(row[1] == CANONICAL_OFFSET and row[1]+row[4] == len(original), 'Canonical layout drift')
    require(struct.unpack_from('<I',original,marker+4)[0] == len(original), 'Terminal file offset drift')
    gap = target-CANONICAL_OFFSET
    out = bytearray(original[:CANONICAL_OFFSET]+bytes(gap)+original[CANONICAL_OFFSET:])
    end = len(out);out.extend(bytes((-end)%16))
    struct.pack_into('<I',out,at+4,target)
    struct.pack_into('<I',out,marker+4,end)
    result = bytes(out)
    require(unpack_for_editing(result) == original, 'Lossless packaging roundtrip')
    # The two file offsets are the only header changes; every loadable payload
    # and every RAM mapping/BSS size, entry point and executable word is exact.
    for (_,a),(_,b) in zip(headers(original),headers(result)):
        require(a[:1]+a[2:] == b[:1]+b[2:], 'Runtime mapping changed')
        if a[4]:require(original[a[1]:a[1]+a[4]] == result[b[1]:b[1]+b[4]], 'Loaded bytes changed')
    before = [simulate_loadfile(original,b) for b in BLOCK_SIZES]
    after = [simulate_loadfile(result,b) for b in BLOCK_SIZES]
    require(all(r['ok'] for r in after), 'Packed ELF fails loader model')
    return result,dict(source_url=SOURCE_URL,old_offset=CANONICAL_OFFSET,new_offset=target,
        inserted_padding_bytes=gap,trailing_padding_bytes=len(out)-end,before=before,after=after,
        runtime_payloads_and_addresses_identical=True,hardware_test='pending')


def build(disc):
    exe,report=apply(disc.read(EXE))
    return {EXE:exe},report
