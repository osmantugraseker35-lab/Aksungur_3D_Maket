# AKSUNGUR 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

TUSAŞ AKSUNGUR insansız hava aracının 1:144 ölçekli durağan sergi maketi. Resmî ürün değildir, hobi amaçlı çizilmiştir. Yalnız dış görünüşü gösterir. Henüz basılıp denenmedi.

Boyama Deniz Kuvvetleri'ndeki TCB884 kuyruk numaralı uçağın apron fotoğrafına göredir. Burundaki büyük kabarık bölüm uydu anteninin (SATCOM) radomudur, maket bu gövdeyi gösterir. Fotoğraflarda burnu farklı, antensiz bir gövdeye rastlamadım, o yüzden ikinci bir sürüm çizilmedi. Askılar boştur.

![genel](render_34_on.png)
![stand](render_stand.png)
![yakın](render_yakin_1.png)
![kuyruk](render_yakin_2.png)

## Hizmet durumu

Envanterde. İlk uçak Ekim 2021'de Deniz Kuvvetleri Komutanlığı'na teslim edildi, TCB884 Aralık 2023'te Dalaman'da katıldı.

- https://www.navalnews.com/naval-news/2021/10/turkish-navy-gets-1st-aksungur-male-uav/
- https://www.armyrecognition.com/archives/archives-naval-defense/naval-defense-2023/turkish-navy-adopts-tai-aksungur-uav-as-newest-surveillance-asset

## Ölçü

| | Gerçek (TUSAŞ) | Maket |
|---|---|---|
| Kanat açıklığı | 24 m | 166,6 mm |
| Boy | 12,5 m | 87,9 mm |
| Yükseklik | 3,84 m | 26,7 mm |

Kaynak: https://tusas.com/en/products/uav/high-payload-capacity-uas/aksungur

Pervane 3 palalı. Çapı (2,3 m), motorların yeri ve kesit ölçüleri yayımlanmamış, fotoğraflardan oranlandı. Stand tabanı 96 x 46 x 7 mm.

## Parçalar

| Dosya (renksiz_STL) | Parça | Tablaya gelen yüz |
|---|---|---|
| 1_govde_sol | sol gövde yarısı | kesim yüzü |
| 2_govde_sag | sağ gövde yarısı, burun iniş takımı üstünde | kesim yüzü |
| 3_kanat | kanat, tek parça | alt yüz |
| 4_motor_kol_sol | sol motor, kuyruk kolu, dikey kuyruk ve ana teker | iç düz yüz |
| 5_motor_kol_sag | sağdaki aynı parça | iç düz yüz |
| 6_yatay_kuyruk | yatay kuyruk | alt yüz |
| 7_pervane_sol, 8_pervane_sag | 3 palalı pervaneler | göbek arkası |
| 9_askilar | iki askı şeridi (tek dosyada iki cisim) | düz yüz |
| 10_stand | taban ve ayak | alt yüz |
| 11_govde_kamalari | iki gövde kaması (tek dosyada iki cisim) | yan yüz |

Parçalar STL içinde baskı yönünde durur, döndürmeyin. Kuyruk kolları yan yatık basılır, katmanlar kol boyunca gider.

## Baskı

- FDM, 0,4 mm nozül, 0,12 mm katman, 3 duvar, %15 dolgu, destek yok.
- Kanat 166,6 mm uzunluğunda. A1 mini (180 mm) ve Ender-3 V3 SE tablasına sığar.
- En ince yerler 1 mm civarında (pala, antenler, kanat ucu). Çizgiler 0,4 mm, ince duvar algılama açık olsun.
- Pervaneler, askılar ve yatay kuyruk küçüktür, kenar eteği (brim) kullanın.

## Yüzey ayrıntıları

Fotoğraflarda seçilenler sadeleştirilerek işlendi: kanat üstünde oval ve kare kapaklar, flap ve kanatçık çizgileri, menteşe çıkıntıları, burun radomunda iki küçük kapak, gövde yanlarında panel çizgileri, radomun arkasında küçük pala anten, arka gövdenin üstünde iki havalandırma, motorda çene ağzı ve çerçeveli egzoz, dümen ve irtifa dümeni çizgileri. Kuyruk numarası TCB884 (harf yüksekliği 0,85 mm), pervane hizasındaki kırmızı PROPELLER şeridi, iki ok ve TEHLİKE / DANGER yazıları (0,4-0,75 mm) yalnız renkli dosyalardadır; bu boylar FDM ile basılmaz. Teker göbekleri renkli dosyada beyazdır.

## Geçmeler

Bütün geçmelerde her yanda 0,13 mm boşluk var. Sol ve sağ parçaların dilleri farklıdır, yanlış tarafa oturmaz. Pervane yuvaları simetriktir, iki pervane yer değiştirebilir.

| Yer | Biçim |
|---|---|
| Gövde yarıları | iki ayrı kama, bir köşesi pahlı; öndeki 2,4 x 2,0 mm, arkadaki 2,0 x 2,0 mm, her yarıya 1,5 mm girer |
| Gövde - kanat | iki yassı dil, öndeki uzun ve köşesi pahlı; iki yuva arasında 0,6 mm duvar |
| Sol motor - kanat | 2,6 mm kalın, 4,7 mm uzun dil |
| Sağ motor - kanat | 2,0 mm kalın, 5,3 mm uzun dil |
| Pervaneler | içe bakan yanı 45 derece pahlı pim, 2,2 x 1,4 mm, boyu 1,2 mm, uca doğru 1,0 mm'ye iner |
| Yatay kuyruk | dikey kuyruktan geçen yassı diller; solda uzun, sağda kısa |
| Askı şeritleri | kanat altındaki sığ yuva, bir köşesi pahlı |
| Stand | gövde altına giren köşesi pahlı dil, ağırlık merkezinin altında |

Kanat, kuyruk dili ve stand yuvalarının ağzında 0,3 mm pah var. Pervane yuvasının ağzına pah açılmadı: göbeğin cidarı orada 0,6 mm, pah bunu yarıya indirirdi. Pervane pime girmezse yuva ağzını maket bıçağıyla hafifçe alın. Kanatta yuvaların üstünde en az 0,6 mm cidar kalır.

![geçmeler](render_montaj.png)

## Montaj sırası

1. Kamaları bir gövde yarısının yuvalarına yapıştırın (geniş olan öne, pahlı köşeler öne ve yukarı), öteki yarıyı üstüne kapatıp yapıştırın.
2. Kanadı üstten gövdedeki iki dile oturtun.
3. Askı şeritlerini kanadın altındaki yuvalara yapıştırın.
4. Yatay kuyruğu iki kolun arasına takın (önce bir kola, sonra ötekini karşıdan).
5. Kolları yatay kuyrukla birlikte alttan kanada itin.
6. Pervaneleri motorların önüne takın.
7. Uçağı standa oturtun: ayaktaki dil gövde altına girer, tekerler yuvalarına.

Geçmeler sıkı gelirse dili hafifçe zımparalayın. Kollar, askılar ve gövde yarıları için bir damla yapıştırıcı kullanın. Pervaneleri de yapıştırın: pim yalnız yerini gösterir, yapıştırılmazsa düşer.

![parçalar](render_parcalar.png)

## Emin olunmayanlar

- Üstten ve tam yandan ölçülü çizim bulunamadı. Gövde ve motor kesitleri, kanat veteri (1,9 m, uçta 0,76 m) ve dış panelin başladığı yer eğik fotoğraflardan oranlandı.
- Motor kaportası içte düz yüzlüdür ve kol ekseninden 1 mm dışarıdadır. Bu, kolun desteksiz basılması içindir.
- Pervane çapı ve pala biçimi sergi, pist ve uçuş fotoğraflarından yaklaşık çıkarıldı; çekim açıları farklı sonuç veriyor, pay %10 kadar.
- Kuyruk kolları oval kesitlidir, yatık basılabilsin diye iç yanda küçük bir düzlük bırakıldı.
- Kanat dihedrali yok sayıldı. Kanat ucundaki levha yalnız yukarı çıkıyor, gerçekte alta da taşıyor.
- Askı sayısı (kanat başına 3) pist fotoğrafından alındı, aralıkları tahmindir. Gerçek askılar ayrı parçalardır; burada düz bir şerit kanat altına gömülür.
- Burun takımı baskı için merkezden 0,7 mm sağdadır. İniş takımı kapakları yapılmadı.
- Test uçuşu fotoğraflarındaki uzun burun çubuğu yapılmadı, envanterdeki uçakta görünmüyor.
- Panel çizgileri, kapakların yeri ve gövdedeki küçük uyarı işaretleri sadeleştirildi. Uyarı yazılarının ve okların boyu ile yeri fotoğraftan göz kararıdır.
- TCB884 fotoğrafı küçük çözünürlüklüdür; numaranın ve kokardın tam yeri yaklaşık.
- Yeni eklenen kapak, anten, havalandırma ve menteşelerin ölçüsü ve tam yeri göz kararıdır.
- TCB884 gerçeğe yakın boyda (0,85 mm). 0,4 mm çizgiyle okunur en küçük oyma 2 mm kadar, yani gerçeğin üç katı olurdu; bu yüzden numara gövdeye oyulmadı, yalnız renkli dosyada.
- Firma logosu yok.

## Yeniden üretme

    python aksungur.py .
    blender --background --factory-startup --python aksungur_blender.py -- .

Python için `manifold3d` ve `numpy` gerekir. Stand yazısı Windows'taki Arial Bold'dan alınır.

## Fotoğraf kaynakları

Fotoğraflar yalnız bakmak için kullanıldı, depoda yok.

- TUSAŞ ürün sayfası galerisi (uçuş fotoğrafları): yukarıdaki bağlantı
- https://commons.wikimedia.org/wiki/File:TAI_Aksungur_(1).jpg ve (3)
- https://commons.wikimedia.org/wiki/File:TAI_Aksungur_Teknofest2019_(1).jpg
- https://commons.wikimedia.org/wiki/File:TUSA%C5%9E_Aksungur.jpg
- Apronda TCB884: https://www.defenceturk.net/wp-content/uploads/2023/12/aksungur-min-750x563.jpg
- Pistte önden: https://www.defenceturk.net/wp-content/uploads/2023/07/aksungur-3.jpg
- Burun radomu için: https://www.edrmagazine.eu/idef-19-turkish-aerospace-introduces-its-new-aksungur-male

## Lisans

Kod MIT (LICENSE), modeller ve görseller CC BY 4.0 (LICENSE-MODELS).
