# liste — Türk TV kanalları IPTV listesi

Ücretsiz yayın yapan Türk kanallarının test edilmiş M3U listesi. 115 kanal, 9 kategori. Her gün otomatik kontrol edilir.

**İlk 20 kanal en çok izlenenler** ("Tümü" görünümünde en üstte): TRT 1, ATV, NOW, Kanal D, Show TV, Star TV, TLC, DMAX, Beyaz TV, CNN Türk, NTV, TRT Haber, Halk TV, A Haber, TRT 2, 360, TV 4, A2, TRT Çocuk, A Spor. Gerisi kategori sırasıyla devam eder.

## Televizyonda kullanmak

Bu adresi IPTV uygulamanıza (IPTV Smarters, TiviMate, OTT Navigator, Smart IPTV, VLC vb.) "M3U URL" olarak ekleyin:

```
https://raw.githubusercontent.com/mesutcandemir39/liste/main/liste.m3u
```

Liste güncellendiğinde uygulama yeni hâlini kendisi çeker.

## İçerik

| Kategori | Kanal |
| --- | --- |
| Ulusal | 18 |
| Haber | 12 |
| Ekonomi | 5 |
| Spor | 3 |
| Çocuk | 6 |
| Belgesel & Yaşam | 6 |
| Müzik | 13 |
| Dini | 6 |
| Bölgesel | 46 |

## Kaynaklar

- Kanalların kendi sitelerinde kullandıkları yayın adresleri (TRT, Doğuş, Ciner, Demirören, Türkmedya vb.).
- [iptv-org/iptv](https://github.com/iptv-org/iptv) Türkiye listesi ve [mesutcandemir39/iptv](https://github.com/mesutcandemir39/iptv).

Paralı kanallar ve üçüncü taraf proxy/aktarım servisleri listede yok. TV8 şu an hiçbir kaynakta açılmıyor; yayını süreli anahtar istiyor.

## Nasıl çalışır

- `kaynak.m3u`: kanallar ve sıraları. Her kanalın altında bir veya birden fazla adres var; ilk adres tercih edilen, diğerleri yedek. Kanal eklemek, çıkarmak ya da sırayı değiştirmek için yalnızca bu dosya düzenlenir.
- `kontrol.py`: her kanal için adresleri sırayla dener (yayın listesi ve ilk video parçası) ve ilk çalışanı `liste.m3u`ya yazar. Hiçbir adresi açılmayan kanal listeden düşmez, ilk adresiyle kalır; böylece kısa kesintiler ya da bölge engelleri kanalı silmez. Sonuç `RAPOR.md`ye yazılır.
- `liste.m3u`: televizyonun okuduğu dosya. Elle düzenlenmez, `kontrol.py` üretir.
- GitHub Actions (`kontrol`) her gün 07:00'de (Türkiye saati) kontrolü çalıştırır ve değişiklik varsa yükler. Elle çalıştırmak için: Actions → kontrol → Run workflow.
- Bilgisayardan elle kontrol: `./init.sh` (kontrol eder, değişiklik varsa yükler).

Son durum için [RAPOR.md](RAPOR.md) dosyasına bakın.
