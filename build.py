#!/usr/bin/env python3
"""Builds the MixerCraft website.

    python build.py --sources sources --out site

`--sources` is a folder holding clones of the MixerCraft, MixerCraft-Profiles and MixerCraft-Plugins
repositories. The version, changelog, controllers, plugins, feature list and developer guides are read from
them, so the site follows the repositories. Pages written for the site are in `content/`, and the page
layouts are in `templates/`.
"""
import argparse
import datetime
import html
import io
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import tarfile
import zipfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import markdown

HERE = Path(__file__).resolve().parent
CONFIG = json.loads((HERE / "site.json").read_text(encoding="utf-8"))
GITHUB = CONFIG["github"]
APP, PROFILES, PLUGINS = "MixerCraft", "MixerCraft-Profiles", "MixerCraft-Plugins"
esc = html.escape


# ---------- reading ----------


def read(path):
    return path.read_text(encoding="utf-8-sig")


def front_matter(text):
    """Split `--- key: value ---` from the top of a page."""
    meta = {}
    m = re.match(r"---\n(.*?)\n---\n?", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip()
        text = text[m.end():]
    return meta, text


def section_of(text, heading):
    """The part of a Markdown document under `## heading`, up to the next heading of that level."""
    out, inside, fenced = [], False, False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        if not fenced and re.match(r"##? ", line):
            if inside:
                break
            inside = line.lstrip("# ").strip() == heading
            continue
        if inside:
            out.append(line)
    if not out:
        warn(f"the section “{heading}” was not found")
    return "\n".join(out).strip() + "\n"


def warn(message):
    print(f"::warning::{message}")


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True).stdout


def version_key(v):
    return tuple(int(n) for n in v.split("."))


def releases(repo):
    """Released versions, newest first, from the repository's tags: [(version, date)]."""
    out = []
    for line in git(repo, "for-each-ref", "refs/tags", "--format=%(refname:short) %(creatordate:short)").splitlines():
        tag, _, date = line.partition(" ")
        if re.fullmatch(r"v\d+\.\d+\.\d+", tag):
            out.append((tag[1:], date))
    if not out:
        sys.exit("No version tags were found. Clone the MixerCraft repository with its tags.")
    return sorted(out, key=lambda r: version_key(r[0]), reverse=True)


def changelog(repo, released):
    """[(version, date, Markdown)] for versions that are out."""
    dates = dict(released)
    parts = re.split(r"^## +(\S+)[^\n]*$", read(repo / "CHANGELOG.md"), flags=re.M)
    return [(v, dates[v], body.strip()) for v, body in zip(parts[1::2], parts[2::2]) if v in dates]


def controllers(repo):
    """Every profile with its details and how many controls it has."""
    out = []
    for path in sorted((repo / "profiles").glob("*.json"), key=lambda p: p.name.lower()):
        try:
            profile = json.loads(read(path))
        except ValueError as e:
            warn(f"skipped the profile {path.name}: {e}")
            continue
        meta_path = repo / "metadata" / path.name
        meta = json.loads(read(meta_path)) if meta_path.is_file() else {}
        groups = profile.get("groups") or []
        out.append({
            "name": path.stem,
            "maker": meta.get("manufacturer") or path.stem.split()[0],
            "model": meta.get("model") or path.stem,
            "description": meta.get("description", ""),
            "tags": meta.get("tags", []),
            "groups": len(groups),
            "image": repo / "img" / f"{path.stem}.png",
            "file": path,
        })
    return out


def package_files(path):
    """The files of a plugin package, by name, without its wrapping folder. Nothing is unpacked to disk."""
    wanted = re.compile(r"(?:^|/)(?:plugin\.json|PAGE\.md|README\.md|[^/]+\.(?:svg|png))$", re.I)
    files = {}
    if path.suffix == ".mc":
        with zipfile.ZipFile(path) as z:
            for info in z.infolist():
                if wanted.search(info.filename) and "node_modules/" not in info.filename and info.file_size < 2_000_000:
                    files[info.filename] = z.read(info)
    else:
        with tarfile.open(path) as t:
            for info in t:
                if info.isfile() and wanted.search(info.name) and "node_modules/" not in info.name and info.size < 2_000_000:
                    files[info.name] = t.extractfile(info).read()
    top = min((n for n in files if posixpath.basename(n) == "plugin.json"), key=lambda n: n.count("/"), default=None)
    if top is None:
        raise ValueError("it has no plugin.json")
    prefix = top[: -len("plugin.json")]
    return {n[len(prefix):]: b for n, b in files.items() if n.startswith(prefix)}


def plugins(repo):
    """Every plugin package with its details and information page."""
    out = []
    for path in sorted((repo / "plugins").iterdir(), key=lambda p: p.name.lower()):
        if path.suffix not in (".mc", ".midiMixerPlugin"):
            continue
        try:
            files = package_files(path)
            manifest = json.loads(files["plugin.json"].decode("utf-8-sig"))
            extra = manifest.get("mixercraft") or {}
            icon = posixpath.normpath(str(manifest.get("icon") or ""))
            page = files.get("PAGE.md") or files.get("README.md") or b""
            out.append({
                "id": manifest["id"],
                "name": manifest["name"],
                "version": str(manifest.get("version", "")),
                "author": str(manifest.get("author") or ""),
                "description": extra.get("description", ""),
                "min": extra.get("minVersion", ""),
                "tags": extra.get("tags", []),
                "slug": re.sub(r"[^a-z0-9]+", "-", manifest["name"].lower()).strip("-"),
                "icon": (Path(icon).suffix.lower(), files[icon]) if icon in files else None,
                "page": page.decode("utf-8", "replace"),
                "file": path.name,
            })
        except (KeyError, ValueError, OSError, zipfile.BadZipFile, tarfile.TarError) as e:
            warn(f"skipped the plugin {path.name}: {e}")
    return sorted(out, key=lambda p: p["name"].lower())


# ---------- Markdown ----------


class Site:
    """The pages made so far, and what is needed to make more."""

    def __init__(self, sources, out):
        self.sources, self.out = sources, out
        self.layout = read(HERE / "templates" / "base.html")
        self.values = {}
        self.pages = {}
        self.search = []
        # Repository documents that have a page here: links to them stay on the site.
        self.source_pages = {}

    def source(self, spec):
        repo, _, path = spec.partition("/")
        return self.sources / repo / path

    def markdown(self, text, base=None, trusted=True):
        """Markdown to HTML. `base` is the repository file it came from, for its relative links."""
        # Repository documents are wrapped at a fixed width and use lists straight after a paragraph.
        text = re.sub(r"(?m)^(?!\s*(?:[-*]|\d+\.) )(\S.*)\n(?=(?:[-*]|1\.) )", r"\1\n\n", text)
        # GitHub allows three spaces under a numbered item; Python-Markdown wants four.
        text = re.sub(r"(?m)^   (?=```|\S)", "    ", text)
        md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists", "admonition"],
                               extension_configs={"toc": {"permalink": False}})
        if not trusted:
            md.preprocessors.deregister("html_block")
            md.inlinePatterns.deregister("html")
        body = md.convert(text)
        if not trusted:
            body = re.sub(r'(href|src)="(?!https?:|mailto:|#)[^"]*"', r'\1="#"', body)
        body = re.sub(r'(href|src)="([^"]*)"', lambda m: f'{m[1]}="{self.link(html.unescape(m[2]), base, m[1])}"', body)
        body = body.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")
        body = re.sub(r"<p>\s*(<img [^>]*>)\s*</p>", lambda m: self.figure(m[1]), body)
        return body, md.toc_tokens

    def link(self, url, base, attr):
        if url.startswith("shot:"):
            return url
        if base and not re.match(r"[a-z]+:|#|/", url):
            path, _, anchor = url.partition("#")
            repo, _, folder = posixpath.dirname(base).partition("/")
            target = posixpath.normpath(posixpath.join(folder, unquote(path)))
            page = self.source_pages.get(f"{repo}/{target}")
            if page:
                return page + (f"#{anchor}" if anchor else "")
            kind = "raw" if attr == "src" else "blob"
            return esc(f"{GITHUB}/{repo}/{kind}/main/{quote(target)}" + (f"#{anchor}" if anchor else ""))
        if url.startswith("https://mixercraft.github.io/") and url.count("/") == 3:
            return url[len("https://mixercraft.github.io"):]
        return esc(url)

    def figure(self, tag):
        """`![alt](shot:name "caption")` is a screenshot from assets/shots that opens full size."""
        src = re.search(r'src="shot:([^"]+)"', tag)
        if not src:
            return f"<p>{tag}</p>"
        alt = re.search(r'alt="([^"]*)"', tag)[1]
        title = re.search(r'title="([^"]*)"', tag)
        return shot(src[1], alt, title[1] if title else "")

    # ---------- writing ----------

    def fill(self, text, values):
        merged = {**self.values, **values}
        return re.sub(r"\{\{(\w+)\}\}", lambda m: str(merged[m[1]]), text)

    def page(self, url, title, description, body, nav="", kind="page", searchable=None):
        """Write one page. `url` is its address on the site, such as `/docs/mixer/`."""
        body = self.fill(body, {})
        heading = title if url == "/" else f"{title} | MixerCraft"
        text = self.fill(self.layout, {
            "title": esc(heading), "description": esc(description), "url": CONFIG["url"] + url,
            "body": body, "kind": kind,
            **{f"on_{n}": ' aria-current="page"' if n == nav else "" for n in ("features", "controllers", "plugins", "tutorials", "docs", "changelog")},
        })
        path = self.out / url.lstrip("/")
        if url.endswith("/"):
            path /= "index.html"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        self.pages[url] = path
        if searchable:
            self.index(url, title, searchable, body)

    def index(self, url, title, section, body):
        """Add a page to the search, one entry for each heading."""
        article = re.search(r"<article.*?>(.*)</article>", body, re.S)
        parts = re.split(r'<h[23] id="([^"]+)">(.*?)</h[23]>', article[1] if article else body)
        plain = lambda h: " ".join(html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"</?(?:a|strong|em|code|kbd)\b[^>]*>", "", h))).split())
        self.search.append({"u": url, "t": title, "h": "", "s": section, "b": plain(parts[0])})
        for anchor, heading, text in zip(parts[1::3], parts[2::3], parts[3::3]):
            self.search.append({"u": f"{url}#{anchor}", "t": title, "h": plain(heading), "s": section, "b": plain(text)})


SIZES = {}


def shot(name, alt, caption="", eager=False):
    path = HERE / "assets" / "shots" / f"{name}.webp"
    if not path.is_file():
        sys.exit(f"The screenshot assets/shots/{name}.webp is missing")
    if name not in SIZES:
        SIZES[name] = webp_size(path)
    w, h = SIZES[name]
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    small = f' style="max-width:{round(w / 1.5)}px"' if w < 1300 else ""
    return (f'<figure class="shot"{small}><a href="/assets/shots/{name}.webp" data-zoom>'
            f'<img src="/assets/shots/{name}.webp" alt="{alt}" width="{w}" height="{h}" {loading} decoding="async"></a>{cap}</figure>')


def webp_size(path):
    b = path.read_bytes()[:40]
    if b[12:16] == b"VP8 ":
        return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
    if b[12:16] == b"VP8L":
        n = int.from_bytes(b[21:25], "little")
        return (n & 0x3FFF) + 1, ((n >> 14) & 0x3FFF) + 1
    return int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1


def nice_date(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {d:%B %Y}"


def toc_html(tokens):
    if len(tokens) == 1 and tokens[0]["level"] == 1:
        tokens = tokens[0]["children"]
    if len(tokens) < 2:
        return ""
    items = "".join(f'<li><a href="#{t["id"]}">{t["name"]}</a></li>' for t in tokens)
    return f'<nav class="toc" aria-label="On this page"><p>On this page</p><ul>{items}</ul></nav>'


# ---------- pages ----------


def load_guides(site, folder, order):
    """Pages of `content/<folder>` in the order given: {slug: (meta, text)}."""
    out = {}
    for slug in order:
        path = HERE / "content" / folder / f"{slug}.md"
        meta, text = front_matter(read(path))
        for key in ("title", "description"):
            if not meta.get(key):
                sys.exit(f"{path} needs a {key} at the top")
        if meta.get("source") and not meta.get("section"):
            site.source_pages[meta["source"]] = f"/{folder}/{slug}/"
        out[slug] = (meta, text)
    known = {p.stem for p in (HERE / "content" / folder).glob("*.md")}
    for extra in sorted(known - set(order)):
        warn(f"content/{folder}/{extra}.md is not listed in content/nav.json, so it has no page")
    return out


def docs(site, nav):
    order = [slug for section in nav for slug in section["pages"]]
    pages = load_guides(site, "docs", order)
    url_of = lambda slug: "/docs/" if slug == "index" else f"/docs/{slug}/"
    for i, slug in enumerate(order):
        meta, text = pages[slug]
        text = site.fill(text, {})
        body, toc = site.markdown(text)
        edit = f"{GITHUB}/{CONFIG['repo']}/edit/main/content/docs/{slug}.md"
        if meta.get("source"):
            original = read(site.source(meta["source"]))
            original = section_of(original, meta["section"]) if meta.get("section") else re.sub(r"\A# .*\n", "", original)
            if meta.get("section"):
                original = re.sub(r"(?m)^### ", "## ", original)
            more, toc = site.markdown(original, base=meta["source"])
            body += more
            repo, _, path = meta["source"].partition("/")
            edit = f"{GITHUB}/{repo}/edit/main/{quote(path)}"
        menu = ""
        section_name = ""
        for section in nav:
            items = ""
            for s in section["pages"]:
                here = ' aria-current="page"' if s == slug else ""
                if here:
                    section_name = section["title"]
                items += f'<li><a href="{url_of(s)}"{here}>{esc(pages[s][0].get("short") or pages[s][0]["title"])}</a></li>'
            menu += f"<p>{esc(section['title'])}</p><ul>{items}</ul>"
        pager = ""
        for step, label, cls in ((-1, "Previous", "prev"), (1, "Next", "next")):
            if 0 <= i + step < len(order):
                other = order[i + step]
                pager += f'<a class="{cls}" href="{url_of(other)}"><span>{label}</span>{esc(pages[other][0]["title"])}</a>'
        html_ = f"""<div class="docs">
<details class="docs-menu"><summary>Documentation menu</summary></details>
<aside class="docs-nav"><button type="button" class="search-open" data-search>Search the docs <kbd>/</kbd></button><nav aria-label="Documentation">{menu}</nav></aside>
<div class="docs-main"><article class="prose"><h1>{esc(meta["title"])}</h1><p class="lead">{esc(meta["description"])}</p>{body}</article>
<p class="edit"><a href="{edit}">Edit this page on GitHub</a></p><nav class="pager" aria-label="Pages">{pager}</nav></div>
{toc_html(toc)}</div>"""
        site.page(url_of(slug), meta["title"], meta["description"], html_, nav="docs", kind="docs", searchable=section_name)


def tutorials(site, order):
    pages = load_guides(site, "tutorials", order)
    cards = ""
    for slug in order:
        meta, text = pages[slug]
        body, toc = site.markdown(site.fill(text, {}))
        others = "".join(f'<li><a href="/tutorials/{s}/">{esc(pages[s][0]["title"])}</a></li>' for s in order if s != slug)
        html_ = f"""<div class="tutorial"><div><p class="crumb"><a href="/tutorials/">Tutorials</a></p>
<article class="prose"><h1>{esc(meta["title"])}</h1><p class="lead">{esc(meta["description"])}</p>
<p class="need"><strong>You need:</strong> {esc(meta["need"])}</p>{body}</article>
<p class="edit"><a href="{GITHUB}/{CONFIG['repo']}/edit/main/content/tutorials/{slug}.md">Edit this page on GitHub</a></p></div>
<aside>{toc_html(toc)}<nav class="toc" aria-label="More tutorials"><p>More tutorials</p><ul>{others}</ul></nav></aside></div>"""
        site.page(f"/tutorials/{slug}/", meta["title"], meta["description"], html_, nav="tutorials", kind="docs", searchable="Tutorials")
        cards += (f'<li><a href="/tutorials/{slug}/"><img src="/assets/shots/{meta["shot"]}.webp" alt="" loading="lazy">'
                  f'<strong>{esc(meta["title"])}</strong><span>{esc(meta["description"])}</span></a></li>')
    body = f"""<div class="wrap page"><h1>Tutorials</h1><p class="lead">Step-by-step guides with pictures. Each one ends with something working on your desk.</p>
<ul class="cards">{cards}</ul></div>"""
    site.page("/tutorials/", "Tutorials", "Step-by-step MixerCraft guides with pictures.", body, nav="tutorials")


def controllers_page(site, items):
    folder = site.out / "assets" / "controllers"
    folder.mkdir(parents=True)
    cards = strip = ""
    makers = sorted({c["maker"] for c in items}, key=str.lower)
    for c in items:
        picture = "<div class=\"nopic\">No picture</div>"
        if c["image"].is_file():
            name = re.sub(r"[^A-Za-z0-9]+", "-", c["name"]).strip("-") + ".png"
            shutil.copyfile(c["image"], folder / name)
            picture = f'<img src="/assets/controllers/{name}" alt="{esc(c["name"])}" width="500" height="500" loading="lazy">'
            strip += f'<li>{picture}<span>{esc(c["name"])}</span></li>'
        words = esc(" ".join([c["name"], c["maker"], c["model"], *c["tags"]]).lower())
        file = f"{GITHUB}/{PROFILES}/blob/main/profiles/{quote(c['file'].name)}"
        cards += (f'<li data-maker="{esc(c["maker"])}" data-words="{words}">{picture}<h2>{esc(c["name"])}</h2>'
                  f'<p>{esc(c["description"])}</p><a href="{file}">View the profile file</a></li>')
    options = "".join(f"<option>{esc(m)}</option>" for m in makers)
    body = f"""<div class="wrap page"><h1>Controllers</h1>
<p class="lead">These controllers have a ready-made profile. Anything else that sends MIDI can be taught to MixerCraft in a few minutes.</p>
<form class="filter" role="search" data-filter><label>Search <input type="search" name="q" placeholder="Device, maker or feature"></label>
<label>Maker <select name="maker"><option value="">All makers</option>{options}</select></label><output>{len(items)} controllers</output></form>
<ul class="gear" data-list>{cards}</ul><p data-none hidden>No profile matches. You can still <a href="/tutorials/teach-a-controller/">teach MixerCraft your controller</a>.</p>
<section class="callout"><h2>Yours is not here?</h2><p>Create a profile and press <strong>Learn entire control</strong> for each fader and button, or import a MIDI Mixer profile you already have.</p>
<p><a class="btn" href="/tutorials/teach-a-controller/">Teach MixerCraft your controller</a> <a class="btn quiet" href="/docs/share-a-profile/">Share a profile</a></p></section></div>"""
    site.page("/controllers/", "Controllers", f"{len(items)} MIDI controllers with a ready-made MixerCraft profile, and how to add any other.", body, nav="controllers", searchable="Controllers")
    return strip


def plugins_page(site, items):
    folder = site.out / "assets" / "plugins"
    folder.mkdir(parents=True)
    cards = ""
    for p in items:
        icon = ""
        if p["icon"]:
            name = p["slug"] + p["icon"][0]
            (folder / name).write_bytes(p["icon"][1])
            icon = f'<img src="/assets/plugins/{name}" alt="" width="56" height="56">'
        by = f'Version {esc(p["version"])}' + (f' by {esc(p["author"])}' if p["author"] else "")
        cards += f'<li><a href="/plugins/{p["slug"]}/">{icon}<strong>{esc(p["name"])}</strong><span>{esc(p["description"])}</span><small>{by}</small></a></li>'
        text = re.sub(r"\A\s*# .*\n", "", p["page"])
        info, toc = site.markdown(text, trusted=False)
        need = f"Needs MixerCraft {esc(p['min'])} or newer." if p["min"] else ""
        picture = CONFIG["plugin_shots"].get(p["id"])
        picture = shot(picture, f"The {p['name']} plugin inside MixerCraft") if picture else ""
        package = f"https://mixercraft.github.io/{PLUGINS}/plugins/{quote(p['file'])}"
        html_ = f"""<div class="tutorial"><div><p class="crumb"><a href="/plugins/">Plugins</a></p>
<article class="prose"><div class="plugin-head">{icon}<div><h1>{esc(p["name"])}</h1><p>{by}. {need}</p></div></div><p class="lead">{esc(p["description"])}</p>{picture}
<p>In MixerCraft, open <strong>Store › Plugins</strong> and press <strong>Install</strong>, or <a href="{package}">download the package</a> and drop it on the MixerCraft window.</p>{info}</article></div>
<aside>{toc_html(toc)}</aside></div>"""
        site.page(f"/plugins/{p['slug']}/", f"{p['name']} plugin", p["description"] or f"The {p['name']} plugin for MixerCraft.", html_, nav="plugins", kind="docs", searchable="Plugins")
    body = f"""<div class="wrap page"><h1>Plugins</h1>
<p class="lead">Plugins put other programs and devices on your faders and buttons, and can add pages of their own inside MixerCraft.</p>
<ul class="cards plugins">{cards}</ul>
{shot("store-plugins", "The plugin half of the Store page in MixerCraft", "The same plugins are in the Store inside MixerCraft, which checks each download before installing it.")}
<section class="callout"><h2>Already using MIDI Mixer plugins?</h2><p>They run in MixerCraft unchanged. <strong>Settings › General › Import from MIDI Mixer</strong> copies across the ones you have.</p>
<p><a class="btn" href="/docs/compatibility/">What is compatible</a> <a class="btn quiet" href="/docs/write-a-plugin/">Write a plugin</a></p></section></div>"""
    site.page("/plugins/", "Plugins", "Plugins for MixerCraft: put other programs and devices on your MIDI controller.", body, nav="plugins", searchable="Plugins")
    return cards


def changelog_page(site, entries, released):
    noted = {v for v, _, _ in entries}
    rows = ""
    for v, date, text in entries:
        body, _ = site.markdown(text, base=f"{APP}/CHANGELOG.md")
        rows += (f'<section id="v{v}"><header><h2><a href="#v{v}">{v}</a></h2><time datetime="{date}">{nice_date(date)}</time>'
                 f'<a href="{GITHUB}/{APP}/releases/tag/v{v}">Release on GitHub</a></header><div class="prose">{body}</div></section>')
    body = f'<div class="wrap page"><h1>Changelog</h1><p class="lead">What changed in each version. MixerCraft offers new versions by itself, or press <strong>Check now</strong> in <strong>Settings › General</strong>.</p><div class="log">{rows}</div></div>'
    site.page("/changelog/", "Changelog", "What changed in each version of MixerCraft.", body, nav="changelog", searchable="Changelog")
    for v, _ in released:
        if v not in noted:
            warn(f"CHANGELOG.md has no section for {v}")


def features_page(site):
    text = section_of(read(site.source(f"{APP}/README.md")), "Features")
    blocks = re.split(r"(?m)^### +(.+)$", text)
    body = ""
    for heading, part in zip(blocks[1::2], blocks[2::2]):
        inner, _ = site.markdown(part, base=f"{APP}/README.md")
        anchor = re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")
        name = CONFIG["feature_shots"].get(heading)
        picture = shot(name, f"MixerCraft: {esc(heading)}") if name else ""
        body += f'<section class="feature" id="{anchor}"><div class="prose"><h2>{esc(heading)}</h2>{inner}</div>{picture}</section>'
    site.page("/features/", "Features", "Everything MixerCraft does: mixer, buttons and gestures, soundboard, recording, lights, themes and plugins.",
              f'<div class="wrap page"><h1>Features</h1><p class="lead">Everything MixerCraft does, taken from the current version.</p>{body}</div>', nav="features", searchable="Features")


def screenshots_page(site):
    items = json.loads(read(HERE / "content" / "screenshots.json"))
    body = "".join(shot(i["shot"], esc(i["alt"]), esc(i["caption"])) for i in items)
    site.page("/screenshots/", "Screenshots", "MixerCraft in pictures: every page of the program.",
              f'<div class="wrap page"><h1>Screenshots</h1><p class="lead">Select a picture to see it full size.</p><div class="gallery">{body}</div></div>')


def licence_page(site):
    text = esc(read(site.source(f"{APP}/LICENSE")).strip())
    credits, _ = site.markdown(re.sub(r"\A# .*\n", "", read(site.source(f"{APP}/docs/CREDITS.md"))), base=f"{APP}/docs/CREDITS.md")
    body = f"""<div class="wrap page prose"><h1>Licence</h1><p class="lead">MixerCraft is free, open source software under the MIT licence. You can use it, change it and share it, at home or at work, as long as the notice below stays with it.</p>
<pre class="licence">{text}</pre><h2 id="credits">Credits</h2>{credits}
<h2 id="names">Names</h2><p>MixerCraft is an independent project. It is not affiliated with or endorsed by MIDI Mixer, Discord, Elgato or any of the controller makers named on this site. Product names belong to their owners and are used to say what MixerCraft works with.</p></div>"""
    site.source_pages[f"{APP}/LICENSE"] = "/licence/"
    site.page("/licence/", "Licence", "MixerCraft is free, open source software under the MIT licence.", body, searchable="Licence")


def simple_pages(site):
    """The home page, the download page and the not-found page."""
    for name, url in (("home", "/"), ("download", "/download/"), ("404", "/404.html")):
        meta, text = front_matter(read(HERE / "templates" / f"{name}.html"))
        text = re.sub(r"\{\{shot:([\w-]+)\|([^|}]*)(?:\|([^}]*))?\}\}", lambda m: shot(m[1], m[2], m[3] or ""), text)
        site.page(url, meta["title"], meta["description"], text, kind=name)


# ---------- checks ----------


def check_names(sources):
    """Buttons and settings named in bold in the pages here that the program no longer has: usually a page
    that needs an edit after a release. They are reported, and the site is still published."""
    def plain(text):
        return re.sub(r"\s+", " ", text.replace("…", "").replace("’", "'")).lower()

    files = [p for p in (sources / APP / "crates").rglob("*.rs")]
    files += [p for p in (sources / APP / "assets" / "Plugins").rglob("*") if p.suffix in (".js", ".json", ".md") and "node_modules" not in p.parts]
    program = plain(re.sub(r"\\\n\s*", "", "\n".join(read(p) for p in files)))
    for package in sorted((sources / PLUGINS / "plugins").glob("*.mc")):
        try:
            with zipfile.ZipFile(package) as z:
                program += plain(" ".join(z.read(n).decode("utf-8", "replace") for n in z.namelist() if "node_modules/" not in n and n.endswith((".js", ".json", ".md"))))
        except (OSError, zipfile.BadZipFile):
            pass
    known = {plain(n) for n in json.loads(read(HERE / "content" / "other-names.json"))}
    out = []
    for path in sorted((HERE / "content").glob("*/*.md")):
        text = re.sub(r"```.*?```", "", front_matter(read(path))[1], flags=re.S)
        for bold in re.findall(r"\*\*([^*\n]+)\*\*", text):
            for name in bold.split(" › "):
                name = name.strip(" .:")
                if name and plain(name) not in program and plain(name) not in known:
                    out.append((path.relative_to(HERE).as_posix(), name))
    return list(dict.fromkeys(out))


def report(names, version):
    """Put what needs a look on the run's page on GitHub, as well as in the log."""
    for page, name in names:
        print(f"::warning file={page}::“{name}” is not in the program any more. Check this page.")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        lines = [f"## The website, for MixerCraft {version}", ""]
        if names:
            lines += ["These pages name a button or setting that the program no longer has:", "", "| Page | Name |", "|---|---|"]
            lines += [f"| [{page}]({GITHUB}/{CONFIG['repo']}/edit/main/{page}) | {name} |" for page, name in names]
        else:
            lines.append("Every button and setting named in the pages is in the program.")
        with open(summary, "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        for key in ("href", "src"):
            if a.get(key):
                self.links.append(a[key])


def check_links(site):
    """Every link to another page of the site, or to a heading, must lead somewhere."""
    seen, bad = {}, []
    for url, path in site.pages.items():
        parser = Links()
        parser.feed(path.read_text(encoding="utf-8"))
        seen[url] = parser
    for url, parser in seen.items():
        for link in parser.links:
            part = urlsplit(link)
            if part.scheme or part.netloc or not link or link == "#":
                continue
            target = part.path or url
            if not target.startswith("/"):
                target = posixpath.join(url, target)
            if target.startswith(tuple(f"/{r}/" for r in (PROFILES, PLUGINS))):
                continue
            if target in seen:
                if part.fragment and part.fragment not in seen[target].ids:
                    bad.append(f"{url}: {link} (no such heading)")
            elif not (site.out / unquote(target).lstrip("/")).is_file():
                bad.append(f"{url}: {link}")
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sources", default="sources", help="the folder with the three repositories")
    ap.add_argument("--out", default="site", help="where to build the website")
    args = ap.parse_args()
    sources, out = Path(args.sources).resolve(), Path(args.out).resolve()
    if out == HERE or HERE.is_relative_to(out):
        sys.exit("Build into a folder of its own, such as site")
    for repo in (APP, PROFILES, PLUGINS):
        if not (sources / repo).is_dir():
            sys.exit(f"{sources / repo} is missing: clone {GITHUB}/{repo} there")
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(HERE / "assets", out / "assets")
    site = Site(sources, out)

    released = releases(sources / APP)
    version, date = released[0]
    gear, addons = controllers(sources / PROFILES), plugins(sources / PLUGINS)
    file = f"MixerCraft-{version}-windows-x64.zip"
    site.values = {
        "version": version, "date": nice_date(date), "github": GITHUB, "app": f"{GITHUB}/{APP}",
        "zip": f"{GITHUB}/{APP}/releases/download/v{version}/{file}", "zipname": file,
        "kofi": CONFIG["kofi"], "discord": CONFIG["discord"], "year": datetime.date.today().year, "controllers": len(gear), "plugins": len(addons),
        "stamp": f"{int(datetime.datetime.now().timestamp()):x}", "site_repo": f"{GITHUB}/{CONFIG['repo']}",
    }
    entries = changelog(sources / APP, released)
    latest = next((site.markdown(t, base=f"{APP}/CHANGELOG.md")[0] for v, _, t in entries if v == version), "")
    site.values["latest_notes"] = latest

    nav = json.loads(read(HERE / "content" / "nav.json"))
    docs(site, nav["docs"])
    tutorials(site, nav["tutorials"])
    site.values["gear"] = controllers_page(site, gear)
    site.values["plugin_cards"] = plugins_page(site, addons)
    changelog_page(site, entries, released)
    features_page(site)
    screenshots_page(site)
    licence_page(site)
    simple_pages(site)

    (out / "assets" / "search.json").write_text(json.dumps(site.search, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    urls = "".join(f"<url><loc>{CONFIG['url']}{u}</loc></url>" for u in sorted(site.pages) if u != "/404.html")
    (out / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {CONFIG['url']}/sitemap.xml\n", encoding="utf-8")
    (out / ".nojekyll").write_text("")
    bad = check_links(site)
    for b in bad:
        print(f"::error::Broken link on {b}")
    if bad:
        sys.exit(1)
    report(check_names(sources), version)
    print(f"{len(site.pages)} pages, version {version}, {len(gear)} controllers, {len(addons)} plugins -> {out}")


if __name__ == "__main__":
    main()
