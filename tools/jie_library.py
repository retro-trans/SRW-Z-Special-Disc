"""Apply the three source-bound Jee -> Jie encyclopedia corrections."""
from sp_disc import ROOT
from lowen_library import build as rebuild, NAMES

SPEC = ROOT/'work/translation/en/public/jie_library.json'


def build(disc):
    return rebuild(disc, SPEC)
