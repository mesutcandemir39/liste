# liste — Türk TV kanalları IPTV listesi

Yalnızca kanalların kendi resmi yayın adreslerinden hazırlanmış, test edilmiş bir M3U listesi. 87 kanal, 9 kategori.

**İlk 20 kanal en çok izlenenler** ("Tümü" görünümünde en üstte): TRT 1, Kanal D, Show TV, Star TV, TLC, DMAX, Beyaz TV, CNN Türk, NTV, TRT Haber, Halk TV, TRT 2, 360, TV 4, Show Türk, TRT Çocuk, Bloomberg HT, HT Spor, 24 TV, TGRT Haber. Gerisi kategori sırasıyla devam eder.

## Televizyonda kullanmak

Bu adresi IPTV uygulamanıza (IPTV Smarters, TiviMate, OTT Navigator, Smart IPTV, VLC vb.) "M3U URL" olarak ekleyin:

```
https://raw.githubusercontent.com/mesutcandemir39/liste/main/liste.m3u
```

Liste güncellendiğinde uygulama yeni hâlini kendisi çeker.

## İçerik

| Kategori | Kanal | Kanallar |
| --- | --- | --- |
| Ulusal | 14 | TRT 1, Kanal D, Show TV, Star TV, Beyaz TV, TRT 2, 360, TV 4, Show Türk, Kanal 7, Euro D, TRT Türk, TRT Avaz, Cine 1 |
| Haber | 9 | CNN Türk, NTV, TRT Haber, Halk TV, 24 TV, TGRT Haber, TBMM TV, TRT World, TRT Arabi |
| Belgesel & Yaşam | 6 | TLC, DMAX, TRT Genç, Agro TV, Çiftçi TV, Pati TV |
| Çocuk | 4 | TRT Çocuk, TRT Diyanet Çocuk, Spacetoon Türkiye, TRT EBA |
| Ekonomi | 2 | Bloomberg HT, Ekotürk |
| Spor | 2 | HT Spor, TJK TV |
| Müzik | 9 | Power Türk ve Power kanalları, TRT Müzik, Dream Türk |
| Dini | 3 | İlke TV, Dost TV, Sat 7 Türk |
| Bölgesel | 38 | Yerel ve bölgesel kanallar (alfabetik) |

## Kaynak kuralı

Listede yalnızca şu iki tür adres var:

1. **Kanalın kendi alan adı:** TRT (`medya.trt.com.tr`), TGRT Haber, Cine 1, Ekotürk, TJK, Power (`powerapp.com.tr`), Spacetoon, İlke, Edessa, Sercem, TV 42, TV Den, YOL, Zarok.
2. **Kanalın kendi sitesinin oynatıcısında kullandığı yayın altyapısı:** Yayın grubunun hesabı olan adresler, örneğin Doğuş (`dogus.daioncdn.net`: TLC/DMAX sitesi), Ciner (`ciner.daioncdn.net`: Show TV/HT Spor/Show Türk sitesi), Demirören (`demiroren.daioncdn.net`, `duhnet.tv`: Kanal D/CNN Türk sitesi), Türkmedya (`mncdn.com`: 360/TV 4/24 TV sitesi). Bunlara ek olarak kanal adına açılmış hesaplar (`halktv-live`, `kanal7-live`, `beyaztv`, `meclistv-live`) ve yerel kanalların sitelerinde kullanılan Artı Dijital Medya ve Radyotelekom altyapısı da bu gruptadır.

Paralı kanallar, korsan aktarımlar, proxy'ler, IP adresli sunucular ve kanal sitesinde doğrulanamayan adresler listede yok.

**Bu yüzden listede olmayan kanallar:** ATV, A Haber, A2, A Spor, A Para, Minika, CNBC-e, NOW, TV8, Habertürk, TRT Spor, TRT Belgesel. Bu kanalların resmi siteleri yayını her izleyiciye ayrı ve süreli bir anahtarla veriyor, sabit bir adresle eklenemiyor. Bunları kanalların kendi uygulamalarından ya da sitelerinden izleyebilirsiniz.

CNN Türk, kanalın kendi sitesindeki adresle ekli; bu adres yalnızca Türkiye'den açılıyor.

## Test

```
python3 kontrol.py liste.m3u
```

Her kanalın yayın listesini ve ilk video parçasını indirir; çalışmayanları gösterir. Son test (14.12.2026, Almanya'dan): 87 kanalın 85'i açıldı. CNN Türk Türkiye dışından açılmadığı için, TJK TV ise o denemede zaman aşımına düştüğü için bu sonuca girmedi.
