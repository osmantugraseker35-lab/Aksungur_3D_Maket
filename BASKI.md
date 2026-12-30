# FDM baskı ayarları

Her satırdan bir dosya biçimi seçin. PrusaSlicer için 3MF dosyasını açın ve nesne ayarlarını tablodan kontrol edin. STL kullanıyorsanız ayarları elle girin. Adetler ve montaj sırası için [README](README.md) dosyasına bakın.

Deneme profili PrusaSlicer 2.9.8, 0,4 mm uç, ilk katman dahil 0,12 mm katman, %100 ölçek, 3 duvar, 5 alt ve üst katman, %15 dolgu. Her dosya 180 × 180 × 180 mm hacimde ayrı dilimlendi. Destek açık olanlarda eşik 35°, üst temas mesafesi 0,2 mm. Kenarlık değerleri mm cinsindendir.

| STL | 3MF | Kenarlık | Destek | Duvar | Düzenleme |
|---|---|---:|---|---|---|
| [10_stand](renksiz_STL/10_stand.stl) | [3MF](PrusaSlicer/10_stand.3mf) | 0 | Kapalı | Arachne | — |
| [11_govde_kamalari](renksiz_STL/11_govde_kamalari.stl) | [3MF](PrusaSlicer/11_govde_kamalari.3mf) | 5 | Kapalı | Arachne | — |
| [1_govde_sol](renksiz_STL/1_govde_sol.stl) | [3MF](PrusaSlicer/1_govde_sol.3mf) | 0 | Kapalı | Arachne | İnce detay |
| [2_govde_sag](renksiz_STL/2_govde_sag.stl) | [3MF](PrusaSlicer/2_govde_sag.3mf) | 0 | Kapalı | Arachne | İnce detay |
| [3_kanat](renksiz_STL/3_kanat.stl) | [3MF](PrusaSlicer/3_kanat.3mf) | 0 | Kapalı | Arachne | İnce detay |
| [4_motor_kol_sol](renksiz_STL/4_motor_kol_sol.stl) | [3MF](PrusaSlicer/4_motor_kol_sol.3mf) | 0 | Kapalı | Arachne | Bağlantı, İnce detay |
| [5_motor_kol_sag](renksiz_STL/5_motor_kol_sag.stl) | [3MF](PrusaSlicer/5_motor_kol_sag.3mf) | 0 | Kapalı | Arachne | Bağlantı, İnce detay |
| [6_yatay_kuyruk](renksiz_STL/6_yatay_kuyruk.stl) | [3MF](PrusaSlicer/6_yatay_kuyruk.3mf) | 0 | Kapalı | Arachne | İnce detay |
| [7_pervane_sol](renksiz_STL/7_pervane_sol.stl) | [3MF](PrusaSlicer/7_pervane_sol.3mf) | 5 | Kapalı | Arachne | — |
| [8_pervane_sag](renksiz_STL/8_pervane_sag.stl) | [3MF](PrusaSlicer/8_pervane_sag.3mf) | 5 | Kapalı | Arachne | — |
| [9_askilar](renksiz_STL/9_askilar.stl) | [3MF](PrusaSlicer/9_askilar.3mf) | 0 | Açık | Arachne | — |

Kendi yazıcı ve filament profilinizi seçin. Tablaya ortalayıp önizlemede ilk katmanı, destekleri ve geçmeleri kontrol edin. Fiziksel baskı ve montaj denenmedi. Önce küçük bir geçme çifti basın.

Bu ayarlar depodaki hazır baskı dosyaları için geçerlidir. Kaynak betikleri yeniden çalıştırmak STL düzeltmelerini geri alabilir.
