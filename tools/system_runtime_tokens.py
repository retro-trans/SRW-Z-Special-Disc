"""Preserve the native save-size search tokens inside translated UI strings."""
from menu_encoding import menu_encode

# Startup at VA 0x1998E0 finds full-width 9 in these messages, then copies
# 6/6/4/4 bytes of formatted full-width digits into the matching position.
# These are mutable runtime placeholders, not ordinary displayed digits.
SAVE_SIZE_FIELDS = {
    'exe/3ad220': 3,
    'exe/3ad5f0': 3,
    'exe/3ad670': 2,
    'exe/3ad870': 2,
}
NATIVE_NINE = bytes.fromhex('8258')


def encode_system_field(ident, value):
    encoded = menu_encode(value)
    digits = SAVE_SIZE_FIELDS.get(ident)
    if digits is None:
        return encoded
    token = menu_encode('9' * digits)
    if value.count('9') != digits or value.count('9' * digits) != 1 or encoded.count(token) != 1:
        raise ValueError('Missing or ambiguous native save-size placeholder: ' + ident)
    encoded = encoded.replace(token, NATIVE_NINE * digits)
    if encoded.count(NATIVE_NINE) != digits:
        raise ValueError('Unexpected additional startup search marker: ' + ident)
    return encoded
