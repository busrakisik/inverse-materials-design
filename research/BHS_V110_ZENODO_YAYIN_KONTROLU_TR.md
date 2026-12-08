# BHS — Zenodo yeni sürüm yayımlama kontrolü (8 Aralık 2026)

**Durum: TASLAK. Zenodo’ya yüklenmiş, DOI atanmış veya GitHub release/tag oluşturulmuş değildir.** Önerilen sürüm numarası `v1.1.0` olup nihai yayın kararı verilmeden değiştirilebilir.

## Neden önceki kaydı değiştirmiyoruz?

2 Ağustos 2026 tarihli `v1.0.1` Zenodo DOI `10.5281/zenodo.21761835`, GitHub `v1.0.1` etiketinin citation/provenance odaklı arşividir. Bu yayın, sonradan yapılan NIST/V11 deneylerini veya V12.13–V12.20 testlerini barındırmaz. Eski DOI’yi yeni kodun DOI’si gibi kullanmak yanlış olur. Zenodo'nun resmî sürümleme işlevi yeni dosyalara **ayrı sürüm DOI** verir ve eski sürümü değişmeden korur.

## Hazır metadata ve yeni sürüm kaynakları

- `.zenodo.json` — Zenodo GitHub sürüm arşivlemesinde kullanılacak bibliyografik bilgiler, araştırma kapsamı ve açık sınırlamalar. Aynı depoda hem `CITATION.cff` hem `.zenodo.json` varsa **Zenodo, .zenodo.json'u esas alır**.
- `research/BHS_V110_ZENODO_RELEASE_NOTES_DRAFT.md` — v1.0.1 sonrası somut bilimsel gelişmeler, eski olumsuz sonuçlar, kaynak/provenance denetimleri, bağımsız yazılım tekrarlanabilirliği ve iddia edilemeyecek fiziksel üstünlük.
- `CITATION.cff` — mevcut genel geliştirme atıf açıklaması; yeni DOI atanana kadar yeni DOI değeri yazılmayacak.
- `LICENSE` — **MIT yazılım lisansı**. Dış kaynak çalışma verileri otomatik olarak MIT değildir; özellikle 2024 laboratuvar veri kaydı **CC BY-NC-SA 4.0** olduğundan orijinal deney dosyalarını yeni yazılım sürümüne karıştırmayacağız.

## Yayın öncesi zorunlu kontroller

1. Tek bir **gözden geçirilmiş, sabit Git commit** seç. Şu an `bhs-zenodo-v110-release-candidate` dalı araştırma arşivinden üretildi; kaynak/dosyalar henüz bu yazılım sürümü olarak yayınlanmış değil. İncelenmemiş taslak PR'ların birleştirilmiş veya bağımsızca onaylanmış olduğunu söyleme.
2. Seçilen commit üzerinde tüm gerekli testleri ve .zenodo.json kontrolünü çalıştır. Yayımlanan arşivde **gerçek kaynak deney sonuçları, kişisel gizli dosyalar, üçüncü taraf büyük lisanslı veri setleri veya erişim anahtarları** bulunmadığını bağımsız denetle.
3. Sürüm notlarını gözden geçir; **gerçek V11 karşılaştırmasında BHS v5 istatistiksel bileşeni GP ve RF'den daha kötü**, tam hipotez motorunun üstünlüğü ise **henüz değerlendirilmedi**. V12.16 başarısız geometri eşleştirmesi, V12.18 zayıf sentetik ayırt edilebilirlik, V12.19–20 veri erişimi/karşıolgusal NO-GO sonuçları çıkarılmayacak.
4. Zenodo hesabında **mevcut GitHub bağlantısının etkin olup olmadığını** kontrol et. Etkin ve otomatik sürüm arşivlemesi isteniyorsa, incelemeden sonra bu sabit commit üzerinden **GitHub Release v1.1.0** oluştur; otomatik Zenodo kaydının önceki sürüm serisine bağlandığını ve açıklamayı doğrula. Bağlantı yoksa Zenodo'da eski kayıttan **New version** diyerek yeni arşiv dosyalarını yükle, açıklamayı gir. **Aynı sürüm için iki bağımsız arşiv yayımlama.**
5. Yayın sonrasında Zenodo'nun **yeni sürüme verdiği DOI** ve bağlantıyı doğrula, ardından yeni atıfı ve sürüm bilgisini GitHub README/CITATION'a işle. Eski `10.5281/zenodo.21761835` sadece tarihsel v1.0.1 referansı olarak kalır. DOI’yi tahmin etme.
6. Açıklamada `research software prototype`, `development-only retrospective benchmark`, `negative results preserved` ve `not independently validated for real-world deployment` sınırlamalarını açıkça koru.

## Zenodo arayüzünden manuel yeni sürüm alternatifi

Mevcut kaydı aç: https://zenodo.org/records/21761835 . Yayın sahibinin hesabında **New version** düğmesi görünür. Açılan taslağa bu sürüme ait gözden geçirilmiş arşiv dosyalarını ve metadata açıklamasını ekle; eski dosyaları otomatik import edeceksen yeni pakette hangilerinin bulunması gerektiğini ayrıca doğrula. Son olarak yayın önizlemesinde eski sürüm–yeni sürüm ilişkisinin doğru kurulduğunu kontrol et. Yetki yoksa ilgili kayıt sahibi tarafından paylaşım gerekir.

Zenodo'nun sürümleme kılavuzu: https://help.zenodo.org/docs/deposit/manage-versions/ . GitHub metadata kılavuzu: https://help.zenodo.org/docs/github/describe-software/ .

**Bu dosya yalnızca yayın hazırlığıdır; GitHub release veya Zenodo yayını değildir.**
