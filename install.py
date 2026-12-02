"""Install the AI Coach instructions for Codex or Hermes from this checkout."""

import argparse
import os
from pathlib import Path
from tempfile import TemporaryDirectory


def install(platform, skills_dir):
    source = Path(__file__).resolve().parent / "skills" / platform.capitalize() / "SKILL.md"
    instructions = source.read_bytes()
    target = skills_dir / "ai-coach"
    installed = target / "SKILL.md"
    skills_dir.mkdir(parents=True, exist_ok=True)

    # Publish the whole skill only after the file is ready for the host to read.
    with TemporaryDirectory(dir=skills_dir, prefix=".ai-coach-") as temporary:
        staged = Path(temporary) / "ai-coach"
        staged.mkdir()
        (staged / "SKILL.md").write_bytes(instructions)
        try:
            staged.rename(target)
        except OSError:
            if installed.is_file() and installed.read_bytes() == instructions:
                return f"Already installed: {installed}"
            if target.exists() or target.is_symlink():
                raise FileExistsError(f"Skill directory already exists: {target}. Compare it with {source} before updating.")
            raise
    return f"Installed: {installed}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("platform", choices=("codex", "hermes"))
    parser.add_argument("--skills-dir", type=Path, help="host's skills directory (the parent of ai-coach)")
    args = parser.parse_args()
    skills_dir = args.skills_dir
    if skills_dir is None:
        if args.platform == "hermes":
            skills_dir = Path(os.environ.get("HERMES_HOME") or Path.home() / ".hermes") / "skills"
        else:
            skills_dir = Path.home() / ".agents" / "skills"
    try:
        print(install(args.platform, skills_dir.expanduser()))
    except OSError as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
