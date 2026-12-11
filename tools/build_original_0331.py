"""Package the unchanged v0.3.31 diagnostic as an original-disc control."""
from sp_disc import ROOT, SOURCE, SOURCE_SHA, file_sha, require
from build_native_code_diagnostic import make_patch


def main():
    target = ROOT / 'work/output/SRW Z Special Disc Diagnostic v0.3.31.iso'
    target_sha = '94f7a63cd80b33ab96239e5d3b9eaf9b76af348d5cecd643802c794328c0b49d'
    patch = ROOT / 'work/output/SRWZ-SP-Diagnostic-v0.3.31-from-original.xdelta'
    print('Checking unchanged v0.3.31 control image...', flush=True)
    require(file_sha(target) == target_sha, 'Control image hash mismatch')
    receipt = make_patch(SOURCE, target, patch, SOURCE_SHA, target_sha)
    print(__import__('json').dumps(receipt, indent=2), flush=True)


if __name__ == '__main__':
    main()
