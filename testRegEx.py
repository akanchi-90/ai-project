import re

def test(pattern, should_match, should_not_match):
    for s in should_match:
        print("✅" if re.fullmatch(pattern, s) else "❌ should match:", repr(s))
    for s in should_not_match:
        print("✅" if not re.fullmatch(pattern, s) else "❌ should NOT match:", repr(s))
test(r"cat.*", ["cat", "cats", "catalog"], ["dog", "ca", "scat"])
