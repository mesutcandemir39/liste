# liste — Türk TV kanalları IPTV listesi

Ücretsiz yayın yapan Türk kanallarının test edilmiş M3U listesi. [iptv-org](https://github.com/iptv-org/iptv) Türkiye listesine dayanır ve her gün otomatik kontrol edilir (yaklaşık 125 kanal).

**İlk 20 kanal en çok izlenenler** ("Tümü" görünümünde en üstte): TRT 1, ATV, NOW, Kanal D, Show TV, Star TV, Beyaz TV, CNN Türk, NTV, TRT Haber, Halk TV, A Haber, TRT 2, 360, TV 4, A2, TRT Çocuk, A Spor, Show Türk, Bloomberg HT. Gerisi kategori sırasıyla devam eder.

## Televizyonda kullanmak

Bu adresi IPTV uygulamanıza (IPTV Smarters, TiviMate, OTT Navigator, Smart IPTV, VLC vb.) "M3U URL" olarak ekleyin:

```
https://raw.githubusercontent.com/mesutcandemir39/liste/main/liste.m3u
```

Liste güncellendiğinde uygulama yeni hâlini kendisi çeker.

## Kaynaklar

- `kaynak.m3u`: kanalların sırası ve tercih edilen adresleri (kanalların kendi sitelerindeki adresler, iptv-org ve mesutcandemir39/iptv).
- [iptv-org Türkiye listesi](https://github.com/iptv-org/iptv/blob/master/streams/tr.m3u): her kontrolde güncel hâli indirilir. Buradaki adresler kanallara yedek olarak eklenir; `kaynak.m3u`da olmayan kanallar listenin sonuna eklenir.
- iptv-org'dan alınmayanlar: paralı kanallar (Cartoon Network, Disney Jr, FX, Nat Geo Wild, Viasat History, Tivibu Spor, MovieSmart), Türkçe olmayan kanallar ve aktarım/proxy servisleri (vavoo, workers.dev, onrender, raw.githubusercontent). DMAX ve TLC Türkiye dışında engel ekranına yönlendiği için listede yok.

## Nasıl çalışır

- `kaynak.m3u`: kanallar ve sıraları. Her kanalın altında bir veya birden fazla adres var; ilk adres tercih edilen, diğerleri yedek. Kanal eklemek, çıkarmak ya da sırayı değiştirmek için yalnızca bu dosya düzenlenir.
- `kontrol.py`: iptv-org listesini indirir, her kanal için adresleri sırayla dener (yayın listesi ve ilk video parçası; "bölgenizde yok" ekranına yönlenen adres hata sayılır) ve ilk çalışanı `liste.m3u`ya yazar. `kaynak.m3u`daki bir kanal hiç açılmazsa listeden düşmez, ilk adresiyle kalır. Yalnızca iptv-org'da olan bir kanal açılmazsa o gün listeye girmez. Sonuç `RAPOR.md`ye yazılır.
- `liste.m3u`: televizyonun okuduğu dosya. Elle düzenlenmez, `kontrol.py` üretir.
- GitHub Actions (`kontrol`) her gün 07:00'de (Türkiye saati) kontrolü çalıştırır ve değişiklik varsa yükler. Elle çalıştırmak için: Actions → kontrol → Run workflow.
- Bilgisayardan elle kontrol: `./init.sh` (kontrol eder, değişiklik varsa yükler).

Son durum için [RAPOR.md](RAPOR.md) dosyasına bakın.
