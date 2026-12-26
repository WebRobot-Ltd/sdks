#!/usr/bin/env python3
"""The generator declares old minimum versions that have known vulnerabilities: raise them. Run by generate-sdks.sh."""
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")


def edit(name, *changes):
    path = ROOT / name
    text = path.read_text()
    for pattern, new in changes:
        text, n = re.subn(pattern, new, text)
        if not n:
            sys.exit(f"{name}: nothing matches {pattern!r}: the generator changed, check the minimum by hand")
    path.write_text(text)


# urllib3 without known vulnerabilities needs Python 3.10
edit("python-sdk/requirements.txt", (r"urllib3 >= [\d.]+", "urllib3 >= 2.8.0"), (r"pydantic >= [\d.]+", "pydantic >= 2.4.0"))
edit("python-sdk/test-requirements.txt", (r"pytest >= [\d.]+", "pytest >= 9.0.3"),
     (r"tox >= [\d.]+\n", ""))   # nothing uses tox, and on Python 3.10 it brings a vulnerable filelock
edit("python-sdk/setup.py", (r"urllib3 >= [\d.]+", "urllib3 >= 2.8.0"), (r"pydantic >= [\d.]+", "pydantic >= 2.4.0"),
     (r'PYTHON_REQUIRES = ">= [\d.]+"', 'PYTHON_REQUIRES = ">= 3.10"'))
edit("python-sdk/pyproject.toml", (r"urllib3 \(>=[\d.]+", "urllib3 (>=2.8.0"), (r"pydantic \(>=[\d.]+", "pydantic (>=2.4.0"),
     (r'requires-python = ">=[\d.]+"', 'requires-python = ">=3.10"'), (r'pytest = ">= [\d.]+"', 'pytest = ">= 9.0.3"'),
     (r'tox = ">= [\d.]+"\n', ""))
edit("php-sdk/composer.json", (r'"guzzlehttp/guzzle": "[^"]+"', '"guzzlehttp/guzzle": "^7.15.2"'),
     (r'"guzzlehttp/psr7": "[^"]+"', '"guzzlehttp/psr7": "^2.12.3"'), (r'"phpunit/phpunit": "[^"]+"', '"phpunit/phpunit": "^9.6.33"'))
# the Go client uses the standard library only, yet the generator lists checksums of old modules
if (ROOT / "go-sdk/go.sum").exists():
    os.remove(ROOT / "go-sdk/go.sum")
