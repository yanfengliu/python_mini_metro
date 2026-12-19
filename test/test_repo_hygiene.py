"""Repository hygiene checks: Python version parity across environment, ruff, and CI."""

from __future__ import annotations

import re
import tomllib
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestRepoHygiene(unittest.TestCase):
    def test_python_version_consistency(self) -> None:
        env_text = (REPO_ROOT / "environment.yml").read_text(encoding="utf-8")
        env_matches = re.findall(
            r"^\s*-\s*python=([0-9]+\.[0-9]+)\s*$", env_text, re.MULTILINE
        )
        self.assertEqual(
            len(env_matches),
            1,
            f"expected exactly one python=<major.minor> pin in environment.yml, got {env_matches!r}",
        )
        major_minor = env_matches[0]
        major, minor = major_minor.split(".")
        expected_ruff_target = f"py{major}{minor}"

        python_version_file = REPO_ROOT / ".python-version"
        if python_version_file.is_file():
            pinned = python_version_file.read_text(encoding="utf-8").strip()
            parts = pinned.split(".")
            self.assertGreaterEqual(len(parts), 2)
            self.assertEqual(
                f"{parts[0]}.{parts[1]}",
                major_minor,
                f".python-version ({pinned!r}) != environment.yml ({major_minor!r})",
            )

        pyproject = tomllib.loads(
            (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
        )
        ruff_target = pyproject.get("tool", {}).get("ruff", {}).get("target-version")
        self.assertEqual(
            ruff_target,
            expected_ruff_target,
            f"pyproject.toml [tool.ruff].target-version ({ruff_target!r}) != {expected_ruff_target!r}",
        )

        workflow_text = (REPO_ROOT / ".github" / "workflows" / "test.yml").read_text(
            encoding="utf-8"
        )
        ci_versions = re.findall(
            r'^\s*python-version:\s*["\']?([0-9]+\.[0-9]+)["\']?\s*$',
            workflow_text,
            re.MULTILINE,
        )
        self.assertGreaterEqual(
            len(ci_versions),
            2,
            f"expected at least 2 python-version pins in .github/workflows/test.yml, got {ci_versions!r}",
        )
        for found in ci_versions:
            self.assertEqual(
                found,
                major_minor,
                f".github/workflows/test.yml python-version ({found!r}) != environment.yml ({major_minor!r})",
            )


if __name__ == "__main__":
    unittest.main()
