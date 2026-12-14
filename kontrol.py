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

# iptv-org's Turkey list (addresses) and its generated country list (names, logos, categories)
IPTV_ORG_STREAMS = "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/tr.m3u"
IPTV_ORG_META = "https://iptv-org.github.io/iptv/countries/tr.m3u"
# not taken from iptv-org: pay channels, non-Turkish-language channels, and relay/proxy services
SKIP_IDS = (r'tvg-id="(CartoonNetwork|DisneyJr|FX|NationalGeographicWild|ViasatHistory|TivibuSpor|MovieSmartTurk'
            r'|AlZahraTVTurkic|AlmahriahTV|LuysTV|MekameleenTV|MojTV|QafTV)\.')
SKIP_HOSTS = r"vavoo|workers\.dev|onrender\.com|raw\.githubusercontent\.com|dyndns"
GROUPS = {"General": "Ulusal", "Entertainment": "Ulusal", "News": "Haber", "Business": "Ekonomi", "Sports": "Spor",
          "Kids": "Çocuk", "Education": "Çocuk", "Documentary": "Belgesel & Yaşam", "Music": "Müzik",
          "Religious": "Dini", "Movies": "Ulusal", "Series": "Ulusal", "Lifestyle": "Belgesel & Yaşam"}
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


def parse(text):
    """Return [(extinf, [(opts, url), ...]), ...]."""
    channels, opts = [], []
    for line in text.splitlines():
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


def key(extinf):
    """Match key: tvg-id without the @feed part, else the name without (720p)/[Not 24/7] notes."""
    tid = re.search(r'tvg-id="([^"@.]*)', extinf)
    if tid and tid.group(1):
        return tid.group(1).lower()
    name = re.sub(r"\(.*?\)|\[.*?\]", "", extinf.split(",", 1)[1])
    name = name.lower().translate(str.maketrans("çğıöşüâî", "cgiosuai"))
    return re.sub(r"[^a-z0-9]", "", name)


def fetch(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30).read().decode("utf-8")


def merge(own):
    """Add iptv-org's Turkey addresses: as backups to our channels, and their other channels at the end.

    Returns [(extinf, addresses, from_iptv_org_only), ...]."""
    try:
        streams = parse(fetch(IPTV_ORG_STREAMS))
        meta = {key(e): e for e, _ in parse(fetch(IPTV_ORG_META))}
    except Exception as e:
        print(f"iptv-org listesi indirilemedi ({e}); yalnızca kaynak.m3u kontrol ediliyor")
        return [(e, a, False) for e, a in own]
    extra = {}
    for extinf, addresses in streams:
        if re.search(SKIP_IDS, extinf):
            continue
        k = key(extinf)
        entry = extra.setdefault(k, [meta.get(k, extinf), []])
        entry[1] += [(o, u) for o, u in addresses if not re.search(SKIP_HOSTS, u)]
    merged = []
    for extinf, addresses in own:
        known = {u for _, u in addresses}
        more = extra.pop(key(extinf), [None, []])[1]
        merged.append((extinf, addresses + [(o, u) for o, u in more if u not in known], False))
    rest = []
    for extinf, addresses in extra.values():
        if not addresses:
            continue
        group = re.search(r'group-title="([^"]*)"', extinf)
        group = GROUPS.get(group.group(1).split(";")[0] if group else "", "Diğer")
        tid = re.search(r'tvg-id="([^"]*)"', extinf)
        logo = re.search(r'tvg-logo="([^"]*)"', extinf)
        name = re.sub(r"\s*\(.*?\)|\s*\[.*?\]", "", extinf.split(",", 1)[1]).strip()
        line = (f'#EXTINF:-1 tvg-chno="" tvg-id="{tid.group(1) if tid else ""}" '
                f'tvg-logo="{logo.group(1) if logo else ""}" group-title="{group}",{name}')
        rest.append((line, addresses, True))
    order = list(GROUPS.values()) + ["Diğer"]
    rest.sort(key=lambda c: (order.index(re.search(r'group-title="([^"]*)"', c[0]).group(1)), c[0].split(",", 1)[1].lower()))
    return merged + rest


def pick(channel):
    extinf, addresses, _ = channel
    errors = []
    for i, (opts, url) in enumerate(addresses):
        err = check(url, headers_of(opts))
        if err is None:
            return extinf, opts, url, i, None
        errors.append(err)
    opts, url = addresses[0]
    return extinf, opts, url, None, "; ".join(errors)


def main():
    channels = merge(parse(open("kaynak.m3u", encoding="utf-8").read()))
    with cf.ThreadPoolExecutor(24) as ex:
        results = list(ex.map(pick, channels))
    # a channel that only iptv-org lists is left out while none of its addresses works
    dropped = [r[0].split(",", 1)[1] for r, c in zip(results, channels) if c[2] and r[3] is None]
    results = [r for r, c in zip(results, channels) if not (c[2] and r[3] is None)]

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
        report += [f"- {n}: {err}" for n, err in dead] + [""]
    if dropped:
        report += ["iptv-org'da olup açılmadığı için bu sefer listeye girmeyenler: " + ", ".join(dropped)]
    open("RAPOR.md", "w", encoding="utf-8").write("\n".join(report) + "\n")

    print(f"{ok}/{len(results)} çalışıyor")
    if backup:
        print("Yedekten: " + ", ".join(backup))
    for n, _ in dead:
        print("AÇILMADI: " + n)


if __name__ == "__main__":
    main()
