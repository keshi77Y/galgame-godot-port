"""Check the case pages locally. Only --publish writes Git refs on origin."""
import argparse
import posixpath
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path("skills/galgame-port")
REPO = "https://github.com/keshi77Y/galgame-port"
MARK = re.compile(r"^<!-- case: ([a-z0-9]+(?:-[a-z0-9]+)*) -->$", re.M)
LINK = re.compile(r"(\]\()([^\s)]+)(\))")


def render(path, text):
    """Rebase local Markdown destinations from the installed guide to repository root."""
    def rebase(match):
        link = match[2]
        if link.startswith(("#", "https://", "http://")):
            return match[0]
        local, sep, anchor = link.partition("#")
        target = posixpath.normpath((path.parent / local).as_posix())
        if target.startswith(("../", "/")) or not (ROOT / target).is_file():
            raise ValueError(f"Broken case link in {path}: {link}")
        return "](" + target + sep + anchor + ")"

    body = LINK.sub(rebase, MARK.sub("", text)).replace("\n\n\n", "\n\n")
    return (f"[← 总 Skill 首页]({REPO}/tree/main)　·　[全部方法]({SKILL.as_posix()}/SKILL.md)"
            f"　·　[English]({REPO}/blob/main/README.en.md)\n\n" + body)


def pages():
    entry = (ROOT / SKILL / "SKILL.md").read_text(encoding="utf8")
    homes = [(ROOT / name).read_text(encoding="utf8") for name in ("README.md", "README.en.md")]
    result = {}
    for guide in sorted((ROOT / SKILL / "references").glob("*/cases/*.md")):
        text = guide.read_text(encoding="utf8")
        tags = MARK.findall(text)
        if not tags and "<!-- case:" not in text:
            continue
        if len(tags) != 1 or tags[0] in result:
            raise ValueError(f"Invalid or duplicate case ID in {guide.name}")
        key = tags[0]
        path = guide.relative_to(ROOT)
        if f"]({guide.relative_to(ROOT / SKILL).as_posix()})" not in entry:
            raise ValueError(f"Not linked from SKILL.md: {guide.name}")
        for home in homes:
            if f"]({REPO}/tree/case/{key})" not in home or f"]({path.as_posix()})" not in home:
                raise ValueError(f"Missing branch or main link: {key}")
        result[key] = render(path, text)
    for home in homes:
        listed = set(re.findall(re.escape(REPO) + r"/tree/case/([^)]+)\)", home))
        if not result or listed != set(result):
            raise ValueError("Home page and case list differ")
    return result


def git(*args, data=None):
    return subprocess.run(["git", *args], cwd=ROOT, input=data, stdout=subprocess.PIPE,
                          check=True).stdout.decode("utf8").strip()


def publish(cases):
    if git("branch", "--show-current") != "main" or git("status", "--porcelain"):
        raise ValueError("Publish from a clean main checkout")
    git("fetch", "--quiet", "origin", "refs/heads/main:refs/remotes/origin/main",
        "refs/heads/case/*:refs/remotes/origin/case/*")
    base = git("rev-parse", "HEAD")
    if base != git("rev-parse", "origin/main"):
        raise ValueError("Push or update main first")
    remote = dict(line.split() for line in git(
        "for-each-ref", "--format=%(refname:strip=3) %(objectname)", "refs/remotes/origin/case"
    ).splitlines())
    tree = git("ls-tree", base).splitlines()
    refs = []
    for key, page in cases.items():
        branch = f"case/{key}"
        old = remote.get(branch)
        title = f"Render {branch} from main"
        parents = ["-p", base]
        if old:
            if (git("log", "-1", "--format=%s", old) != title or
                    git("diff", "--name-only", old + "^1", old) != "README.md"):
                raise ValueError(f"Review independent changes on {branch} before publishing")
            parents.extend(["-p", old])
        blob = git("hash-object", "-w", "--stdin", data=page.encode("utf8"))
        entries = [f"100644 blob {blob}\tREADME.md" if line.endswith("\tREADME.md")
                   else line for line in tree]
        obj = git("mktree", data=("\n".join(entries) + "\n").encode("utf8"))
        if old and obj == git("rev-parse", old + "^{tree}"):
            continue
        commit = git("commit-tree", obj, *parents, "-m", title)
        if git("diff", "--name-only", base, commit) != "README.md":
            raise ValueError(f"Unexpected difference: {branch}")
        refs.append(f"{commit}:refs/heads/{branch}")
    if refs:
        git("push", "--atomic", "origin", *refs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true")
    cases = pages()
    for slug in cases:
        print("case/" + slug)
    if parser.parse_args().publish:
        publish(cases)
