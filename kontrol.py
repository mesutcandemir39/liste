#!/usr/bin/env python3
"""Check every stream in an M3U list: the playlist must load and its first video segment must download.

Usage: python3 kontrol.py [liste.m3u]
Prints one line per channel and exits with 1 if any stream fails.
"""
import concurrent.futures as cf
import sys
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
            text = body.decode("utf-8", "ignore")
            if "#EXTM3U" not in text:
                return False, "not an HLS playlist"
            uris = [l.strip() for l in text.splitlines() if l.strip() and not l.startswith("#")]
            if not uris:
                return False, "empty playlist"
            url = urllib.parse.urljoin(final, uris[0])
            if "#EXT-X-STREAM-INF" not in text:
                _, seg = get(url, 4096, headers)
                return bool(seg), "ok"
        return False, "playlist nested too deep"
    except Exception as e:
        return False, str(e)[:70]


def parse(path):
    channels, name, headers = [], None, {}
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line.startswith("#EXTINF"):
            name, headers = line.split(",", 1)[1], {}
        elif line.startswith("#EXTVLCOPT:http-referrer="):
            headers["Referer"] = line.split("=", 1)[1]
        elif line.startswith("#EXTVLCOPT:http-user-agent="):
            headers["User-Agent"] = line.split("=", 1)[1]
        elif line and not line.startswith("#") and name:
            channels.append((name, line, headers))
            name = None
    return channels


def main():
    channels = parse(sys.argv[1] if len(sys.argv) > 1 else "liste.m3u")
    with cf.ThreadPoolExecutor(24) as ex:
        results = list(ex.map(lambda c: (c[0], *check(c[1], c[2])), channels))
    for name, ok, msg in results:
        print(("OK   " if ok else "FAIL ") + name + ("" if ok else "  " + msg))
    failed = sum(not ok for _, ok, _ in results)
    print(f"\n{len(results) - failed}/{len(results)} çalışıyor")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
