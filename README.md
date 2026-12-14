# liste — Türk TV kanalları IPTV listesi

Kanalların kendi sitelerinde ücretsiz yayınladığı canlı yayın adreslerinden hazırlanmış, test edilmiş ve popülerliğe göre sıralanmış bir M3U listesi. 114 kanal, 9 kategori.

**İlk 20 kanal en çok izlenenler** ("Tümü" görünümünde en üstte): TRT 1, ATV, Kanal D, Show TV, Star TV, Beyaz TV, TLC, DMAX, CNN Türk, NTV, TRT Haber, Halk TV, A Haber, TRT 2, 360, TV 4, A2, TRT Çocuk, A Spor, Show Türk. Gerisi kategori sırasıyla devam eder.

## Televizyonda kullanmak

Bu adresi IPTV uygulamanıza (IPTV Smarters, TiviMate, OTT Navigator, Smart IPTV, VLC vb.) "M3U URL" olarak ekleyin:

```
https://raw.githubusercontent.com/mesutcandemir39/liste/main/liste.m3u
```

Liste güncellendiğinde uygulama yeni hâlini kendisi çeker.

## İçerik

| Kategori | Kanal | Örnekler |
| --- | --- | --- |
| Ulusal | 17 | TRT 1, ATV, Kanal D, Star TV, Show TV, Kanal 7, Beyaz TV, A2 … |
| Haber | 12 | CNN Türk, TRT Haber, NTV, Halk TV, A Haber, 24 TV, TGRT Haber, Flash Haber TV, TBMM TV … |
| Ekonomi | 5 | Bloomberg HT, CNBC-e, A Para, Ekotürk, Finans Türk TV |
| Spor | 3 | A Spor, HT Spor, TJK TV |
| Çocuk | 6 | TRT Çocuk, Minika Çocuk, Minika Go, TRT Diyanet Çocuk, Spacetoon Türkiye, TRT EBA |
| Belgesel & Yaşam | 6 | DMAX, TLC, TRT Genç, Agro TV, Çiftçi TV, Pati TV |
| Müzik | 13 | Power Türk, Power TV, Number1, TRT Müzik, Dream Türk … |
| Dini | 6 | Diyanet TV, Semerkand TV, Lalegül TV, İlke TV, Dost TV, Sat 7 Türk |
| Bölgesel | 46 | Yerel ve bölgesel kanallar (alfabetik) |

## Kurallar

- Yalnızca kanalların kendi altyapısından (TRT, Doğuş, Demirören, Turkuvaz, Ciner vb. CDN'leri) yayınlanan ücretsiz yayınlar. Paralı kanallar, korsan aktarımlar ve üçüncü taraf proxy'ler listede yok.
- Yayın adresleri [iptv-org](https://github.com/iptv-org/iptv) ve kanal sitelerinden toplandı.
- ATV 720p olarak ekli; kaynağı (turknet CDN) zaman zaman yavaş.
- CNN Türk, kanalın kendi sitesindeki adresle ekli; bu adres yalnızca Türkiye'den açılıyor.
- NOW listeden çıkarıldı: resmi yayını birkaç saatte bir değişen anahtar istiyor, sabit adresi açılmıyor.
- TV8, Habertürk, TRT Spor, TRT Belgesel gibi kanallar şu an token'lı veya yalnızca Türkiye'den açılan yayın kullandığı için listede değil.

## Test

```
python3 kontrol.py liste.m3u
```

Her kanalın yayın listesini ve ilk video parçasını indirir; çalışmayanları gösterir. Son test (14.12.2026, Almanya'dan): 114 kanalın 112'si açıldı. CNN Türk Türkiye dışından açılmadığı için, ATV ise kaynağı aralıklı zaman aşımı verdiği için (3 denemede 2 kez açıldı) bu sonuca girmedi.
