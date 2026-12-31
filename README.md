[English](#english) · [Türkçe](#turkce)

![genel](render_34_on.png)
![stand](render_stand.png)
![yakın](render_yakin_1.png)
![kuyruk](render_yakin_2.png)

![geçmeler](render_montaj.png)

![parçalar](render_parcalar.png)

<a id="english"></a>

# AKSUNGUR 3D-printable model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

A 1:144 static display model of the TUSAŞ AKSUNGUR unmanned aircraft. Not an official product; drawn as a hobby. It shows the exterior only. It has not been printed or tried yet.

The paint scheme follows an apron photo of the Naval Forces aircraft with tail number TCB884. The large bulge on the nose is the satellite antenna (SATCOM) radome; the model shows this airframe. I found no airframe in photos with a different, antenna-less nose, so no second version was drawn. The pylons are empty.

## Service status

In the inventory. The first aircraft was delivered to the Naval Forces Command in October 2021; TCB884 joined at Dalaman in December 2023.

- https://www.navalnews.com/naval-news/2021/10/turkish-navy-gets-1st-aksungur-male-uav/
- https://www.armyrecognition.com/archives/archives-naval-defense/naval-defense-2023/turkish-navy-adopts-tai-aksungur-uav-as-newest-surveillance-asset

## Size

| | Real (TUSAŞ) | Model |
|---|---|---|
| Wingspan | 24 m | 166.6 mm |
| Length | 12.5 m | 87.9 mm |
| Height | 3.84 m | 26.7 mm |

Source: https://tusas.com/en/products/uav/high-payload-capacity-uas/aksungur

3-blade propellers. Their diameter (2.3 m), the engine positions and section dimensions are not published and were scaled from photos. The stand base is 96 x 46 x 7 mm.

## Parts

| File (renksiz_STL) | Part | Face on the bed |
|---|---|---|
| 1_govde_sol | left fuselage half | cut face |
| 2_govde_sag | right fuselage half, with nose landing gear | cut face |
| 3_kanat | wing, one piece | underside |
| 4_motor_kol_sol | left engine, tail boom, vertical tail and main wheel | inner flat face |
| 5_motor_kol_sag | the same part for the right | inner flat face |
| 6_yatay_kuyruk | horizontal tail | underside |
| 7_pervane_sol, 8_pervane_sag | 3-blade propellers | back of the hub |
| 9_askilar | two pylon strips (two bodies in one file) | flat face |
| 10_stand | base and post | underside |
| 11_govde_kamalari | two fuselage keys (two bodies in one file) | side face |

Parts are already in print orientation inside the STL files; do not rotate them. The tail booms print lying on their side, so layers run along the boom.

## Printing

- FDM, 0.4 mm nozzle, 0.12 mm layers, 3 walls, 15% infill, supports on only for `9_askilar`, off for all other parts ([BASKI.md](BASKI.md)).
- The wing is 166.6 mm long. It fits the A1 mini (180 mm) and Ender-3 V3 SE beds.
- The thinnest spots are around 1 mm (blades, antennas, wing tip). Lines are 0.4 mm; keep thin wall detection on.
- The propellers, pylons and horizontal tail are small; use a brim.

## Surface details

What can be made out in photos was worked in, simplified: oval and square hatches on the wing, flap and aileron lines, hinge bumps, two small hatches on the nose radome, panel lines on the fuselage sides, a small blade antenna behind the radome, two vents on top of the rear fuselage, a chin intake and framed exhaust on each engine, rudder and elevator lines. Tail number TCB884 (letter height 0.85 mm), the red PROPELLER stripe in line with the propellers, two arrows and the TEHLİKE / DANGER markings (0.4-0.75 mm) are in the colour files only; these sizes cannot be printed with FDM. The wheel hubs are white in the colour file.

## Joints

All joints have 0.13 mm clearance on each side. The tongues of the left and right parts differ, so they do not fit the wrong side. The propeller sockets are symmetrical; the two propellers can be swapped.

| Where | Form |
|---|---|
| Fuselage halves | two separate keys with one chamfered corner; 2.4 x 2.0 mm at the front, 2.0 x 2.0 mm at the back, 1.5 mm into each half |
| Fuselage - wing | two flat tongues, the front one long with a chamfered corner; 0.6 mm wall between the two slots |
| Left engine - wing | tongue 2.6 mm thick, 4.7 mm long |
| Right engine - wing | tongue 2.0 mm thick, 5.3 mm long |
| Propellers | pin chamfered 45 degrees on the inward side, 2.2 x 1.4 mm, 1.2 mm long, tapering to 1.0 mm at the end |
| Horizontal tail | flat tongues through the vertical tails; long on the left, short on the right |
| Pylon strips | shallow slot under the wing, one corner chamfered |
| Stand | tongue with a chamfered corner into the underside of the fuselage, below the centre of gravity |

The mouths of the wing, tail tongue and stand slots have a 0.3 mm chamfer. The propeller socket mouth has no chamfer: the hub wall there is 0.6 mm and a chamfer would halve it. If a propeller does not go onto its pin, trim the socket mouth lightly with a craft knife. At least 0.6 mm of wall remains above the slots in the wing.

## Assembly order

1. Glue the keys into the slots of one fuselage half (the wider one at the front, chamfered corners forward and up), then close the other half onto it and glue.
2. Seat the wing on the two tongues on the fuselage from above.
3. Glue the pylon strips into the slots under the wing.
4. Fit the horizontal tail between the two booms (into one boom first, then bring the other in from the opposite side).
5. Push the booms, together with the horizontal tail, into the wing from below.
6. Fit the propellers to the front of the engines.
7. Set the aircraft on the stand: the tongue on the post goes into the underside of the fuselage, the wheels into their sockets.

If joints are tight, sand the tongue lightly. Use a drop of glue on the booms, pylons and fuselage halves. Glue the propellers too: the pin only locates them, and unglued they fall off.

## Uncertainties

- No dimensioned top or true side drawing was found. Fuselage and engine sections, wing chord (1.9 m, 0.76 m at the tip) and where the outer panel starts were scaled from angled photos.
- The engine cowling has a flat inner face and is 1 mm outboard of the boom axis. This lets the boom print without supports.
- Propeller diameter and blade shape were worked out approximately from exhibition, runway and flight photos; different shooting angles give different results, with a margin of up to 10%.
- The tail booms have an oval section, with a small flat on the inner side so they can print lying down.
- Wing dihedral was ignored. The plate at the wing tip extends only upward; on the real aircraft it extends downward too.
- The pylon count (3 per wing) was taken from a runway photo; the spacing is a guess. Real pylons are separate parts; here a flat strip is sunk into the underside of the wing.
- The nose gear is 0.7 mm to the right of centre for printing. Gear doors were not modelled.
- The long nose probe seen in test flight photos was not modelled; it is not visible on the aircraft in service.
- Panel lines, hatch positions and small warning marks on the fuselage are simplified. The size and position of warning texts and arrows are judged by eye from the photo.
- The TCB884 photo is low resolution; the exact position of the number and roundel is approximate.
- The size and exact position of the newly added hatches, antennas, vents and hinges are by eye.
- TCB884 is close to true scale (0.85 mm). The smallest recess legible with a 0.4 mm line is about 2 mm, which would be three times the real size; so the number was not cut into the fuselage and is in the colour file only.
- No company logo.

## Regenerating

    python aksungur.py .
    blender --background --factory-startup --python aksungur_blender.py -- .

Python needs `manifold3d` and `numpy`. The stand lettering uses Arial Bold from Windows.

## Photo sources

The photos were used for reference only and are not in the repository.

- TUSAŞ product page gallery (flight photos): link above
- https://commons.wikimedia.org/wiki/File:TAI_Aksungur_(1).jpg and (3)
- https://commons.wikimedia.org/wiki/File:TAI_Aksungur_Teknofest2019_(1).jpg
- https://commons.wikimedia.org/wiki/File:TUSA%C5%9E_Aksungur.jpg
- TCB884 on the apron: https://www.defenceturk.net/wp-content/uploads/2023/12/aksungur-min-750x563.jpg
- Front view on the runway: https://www.defenceturk.net/wp-content/uploads/2023/07/aksungur-3.jpg
- For the nose radome: https://www.edrmagazine.eu/idef-19-turkish-aerospace-introduces-its-new-aksungur-male

## License

Code is MIT (LICENSE), models and images are CC BY 4.0 (LICENSE-MODELS).

---

<a id="turkce"></a>

# AKSUNGUR 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

TUSAŞ AKSUNGUR insansız hava aracının 1:144 ölçekli durağan sergi maketi. Resmî ürün değildir, hobi amaçlı çizilmiştir. Yalnız dış görünüşü gösterir. Henüz basılıp denenmedi.

Boyama Deniz Kuvvetleri'ndeki TCB884 kuyruk numaralı uçağın apron fotoğrafına göredir. Burundaki büyük kabarık bölüm uydu anteninin (SATCOM) radomudur, maket bu gövdeyi gösterir. Fotoğraflarda burnu farklı, antensiz bir gövdeye rastlamadım, o yüzden ikinci bir sürüm çizilmedi. Askılar boştur.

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

- FDM, 0,4 mm nozül, 0,12 mm katman, 3 duvar, %15 dolgu, destek yalnız `9_askilar` için açık, diğer parçalarda kapalı ([BASKI.md](BASKI.md)).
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

## Montaj sırası

1. Kamaları bir gövde yarısının yuvalarına yapıştırın (geniş olan öne, pahlı köşeler öne ve yukarı), öteki yarıyı üstüne kapatıp yapıştırın.
2. Kanadı üstten gövdedeki iki dile oturtun.
3. Askı şeritlerini kanadın altındaki yuvalara yapıştırın.
4. Yatay kuyruğu iki kolun arasına takın (önce bir kola, sonra ötekini karşıdan).
5. Kolları yatay kuyrukla birlikte alttan kanada itin.
6. Pervaneleri motorların önüne takın.
7. Uçağı standa oturtun: ayaktaki dil gövde altına girer, tekerler yuvalarına.

Geçmeler sıkı gelirse dili hafifçe zımparalayın. Kollar, askılar ve gövde yarıları için bir damla yapıştırıcı kullanın. Pervaneleri de yapıştırın: pim yalnız yerini gösterir, yapıştırılmazsa düşer.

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
