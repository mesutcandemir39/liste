#!/usr/bin/env python3
"""Build liste.m3u from kaynak.m3u, keeping for each channel the first address that works.

kaynak.m3u: one #EXTINF per channel, followed by one or more addresses (preferred first).
A #EXTVLCOPT line applies to the address right after it.

For each channel the addresses are tried in order; the first one whose playlist loads and whose
first video segment downloads goes into liste.m3u. If none works the channel keeps its first
address, so a short outage or a region block never drops a channel. RAPOR.md lists the result.

Usage: python3 kontrol.py          (prints only a summary and the channels with no working address)
"""
import concurrent.futures as cf
import datetime
import re
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"


def get(url, limit, headers):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **headers})
    with urllib.request.urlopen(req, timeout=12) as r:
        return r.geturl(), r.read(limit)


def check(url, headers):
    try:
        for _ in range(3):  # master playlist -> variant playlist -> segment
            final, body = get(url, 300_000, headers)
            if re.search(r"blackout|geoblock", final, re.I):
                return "redirected to a region-block screen"
            text = body.decode("utf-8", "ignore")
            if "#EXTM3U" not in text:
                return "not an HLS playlist"
            uris = [l.strip() for l in text.splitlines() if l.strip() and not l.startswith("#")]
            if not uris:
                return "empty playlist"
            url = urllib.parse.urljoin(final, uris[0])
            if "#EXT-X-STREAM-INF" not in text:
                return None if get(url, 4096, headers)[1] else "empty segment"
        return "playlist nested too deep"
    except Exception as e:
        return str(e)[:70]


def parse(path):
    """Return [(extinf, [(opts, url), ...]), ...]."""
    channels, opts = [], []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line.startswith("#EXTINF"):
            channels.append((line, []))
            opts = []
        elif line.startswith("#EXTVLCOPT:"):
            opts.append(line)
        elif line and not line.startswith("#") and channels:
            channels[-1][1].append((opts, line))
            opts = []
    return channels


def headers_of(opts):
    h = {}
    for o in opts:
        key, value = o[len("#EXTVLCOPT:"):].split("=", 1)
        if key == "http-referrer":
            h["Referer"] = value
        elif key == "http-user-agent":
            h["User-Agent"] = value
    return h


def pick(channel):
    extinf, addresses = channel
    errors = []
    for i, (opts, url) in enumerate(addresses):
        err = check(url, headers_of(opts))
        if err is None:
            return extinf, opts, url, i, None
        errors.append(err)
    opts, url = addresses[0]
    return extinf, opts, url, None, "; ".join(errors)


def main():
    channels = parse("kaynak.m3u")
    with cf.ThreadPoolExecutor(24) as ex:
        results = list(ex.map(pick, channels))

    lines = ["#EXTM3U"]
    for n, (extinf, opts, url, _, _) in enumerate(results, 1):
        lines += [extinf.replace("tvg-chno=\"\"", f'tvg-chno="{n}"', 1)] + opts + [url]
    open("liste.m3u", "w", encoding="utf-8").write("\n".join(lines) + "\n")

    name = lambda e: e.split(",", 1)[1]
    dead = [(name(e), err) for e, _, _, i, err in results if i is None]
    backup = [name(e) for e, _, _, i, _ in results if i]
    ok = len(results) - len(dead)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    report = [f"# Kontrol raporu", "", f"{stamp}: {ok}/{len(results)} kanal çalışıyor.", ""]
    if backup:
        report += ["Yedek adresten açılanlar: " + ", ".join(backup), ""]
    if dead:
        report += ["Hiçbir adresi açılmayanlar (listede ilk adresleriyle kaldı):", ""]
        report += [f"- {n}: {err}" for n, err in dead]
    open("RAPOR.md", "w", encoding="utf-8").write("\n".join(report) + "\n")

    print(f"{ok}/{len(results)} çalışıyor")
    if backup:
        print("Yedekten: " + ", ".join(backup))
    for n, _ in dead:
        print("AÇILMADI: " + n)


if __name__ == "__main__":
    main()
