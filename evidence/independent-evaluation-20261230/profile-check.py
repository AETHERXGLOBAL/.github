"""Check the two product entries in a checkout of the AETHER X GLOBAL organization profile."""
import sys
from pathlib import Path
root=Path(sys.argv[1])
profile=(root/"profile/README.md").read_text()
portfolio=(root/"PUBLIC_PORTFOLIO_STATUS.md").read_text()
assert "## Engineering participation" in profile
assert "## Try one of our open-source tools" in profile
assert "1.0.0" not in profile
assert "1.0.0" not in portfolio.split("## Repository-governance audit")[0]
for repo,version,number in [("execsurface","1.0.1",118),("reprocert","1.1.0",7)]:
    for text in [profile,portfolio]:
        rows=[line for line in text.splitlines() if line.startswith("|") and "/"+repo+")" in line]
        assert len(rows)==1 and "v"+version in rows[0]
        assert f"https://github.com/AETHERXGLOBAL/{repo}/issues/{number}" in text
        assert "independent" in text.lower()
    assert f"https://github.com/AETHERXGLOBAL/{repo}/releases/tag/v{version}" in portfolio
    print("PASS",repo,version,"trial, status and release targets")
assert "https://github.com/AETHERXGLOBAL/reprocert/issues/17" in profile
for text in [profile,portfolio]:
    assert "9cd07979c8558292abf533df711a6f3b9bf04dac/evidence/public-1.0.1-20261230/paired" in text
assert "## External-adoption boundary" in portfolio and "INCONCLUSIVE" in portfolio
assert "internal replay" in portfolio
print("PASS paired evidence, historical boundary and reporting routes")
