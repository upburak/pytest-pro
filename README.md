# PyTest Pro — Python Dinamik Ölçme ve Değerlendirme Sistemi

Okul laboratuvarında yerel ağda çalışan, her öğrenciye **kendine özel sorular** üreten Python sınav ve
pratik sistemi. Python öğreniminin başından sonuna **11 ünite** ve **164 soru şablonu** içerir:
temel giriş/çıkıştan nesne yönelimli programlamaya kadar. Ayrıntılı liste: [docs/MUFREDAT.md](docs/MUFREDAT.md)

| # | Ünite | Seviye |
|---|---|---|
| 1 | Temel Giriş/Çıkış ve Değişkenler | Başlangıç |
| 2 | Veri Tipleri ve Dönüşümler | Başlangıç |
| 3 | Operatörler | Başlangıç |
| 4 | Metinler (String) | Başlangıç |
| 5 | Koşullu İfadeler | Başlangıç |
| 6 | Döngüler | Orta |
| 7 | Listeler | Orta |
| 8 | Sözlük, Demet ve Küme | Orta |
| 9 | Fonksiyonlar ve Modüller | Orta |
| 10 | Hata Yönetimi | Orta |
| 11 | Nesne Yönelimli Programlama | İleri |

## Kurulum ve çalıştırma

### Hazır uygulama (Python gerekmez)

[Son sürüm sayfasından](https://github.com/upburak/pytest-pro/releases/latest) bilgisayarınıza uygun dosyayı indirin:

| Bilgisayar | Dosya |
|---|---|
| Windows | `PyTest-Pro-…-Windows.exe` |
| Mac (M1 ve sonrası) | `PyTest-Pro-…-Mac-Apple-Silicon.dmg` |
| Mac (Intel) | `PyTest-Pro-…-Mac-Intel.dmg` |

- **Windows:** Dosyaya çift tıklayın. Uygulama imzalı olmadığı için mavi uyarı çıkarsa **Ek bilgi → Yine de çalıştır**.
- **Mac:** `.dmg` dosyasını açıp PyTest Pro'yu Uygulamalar'a sürükleyin. İlk açılış engellenirse **Sistem Ayarları →
  Gizlilik ve Güvenlik** bölümünden **Yine de Aç**'ı seçin.

### Kaynak koddan

Python 3.9 veya üstü gerekir ([python.org/downloads](https://www.python.org/downloads/); Windows'ta kurulumda
**Add python.exe to PATH** kutusunu işaretleyin).

### Çift tıklayarak başlatma

- **Windows:** `baslat.bat` dosyasına çift tıklayın.
- **Mac:** `baslat.command` dosyasına çift tıklayın. İlk seferde "açılamıyor" uyarısı çıkarsa dosyaya sağ tıklayıp
  **Aç**'ı seçin. Dosya hiç çalışmazsa Terminal'de proje klasöründe bir kez `chmod +x baslat.command` çalıştırın.

İlk açılışta proje klasöründe ayrı bir Python ortamı (`.venv`) kurulur ve paketler indirilir (internet gerekir);
sonraki açılışlar internetsiz çalışır. Sunucu açılınca öğretmen paneli tarayıcıda kendiliğinden açılır.
Masaüstü modunda giriş otomatiktir. Şifre ilk açılışta oluşturulur ve veri klasöründe
`.ogretmen-sifresi` dosyasına kaydedilir. Panelde **Göster** ile okuyabilirsiniz.
Pencereyi kapatsanız da sunucu çalışır. Paneli tekrar açmak için başlatıcıya çift tıklayın.
Sunucuyu durdurmak için **Sunucuyu kapat** düğmesini kullanın.

Kaynak koddan `python uygulama.py` ile de masaüstü modunu açabilirsiniz.
Veri klasörü kaynak kodda proje klasörü, paketli Windows uygulamasında
`%APPDATA%\PyTest Pro`, Mac'te `~/Library/Application Support/PyTest Pro` olur.
`PYTEST_VERI_KLASORU` ile farklı bir klasör seçebilirsiniz. PGA ile aynı anda
çalıştırmak için uygulamalardan birinde `PYTEST_PORT` değerini örneğin 5001 yapın.

### Komut satırından

```bash
pip install -r requirements.txt
python server.py
```

Konsolda şunlar yazar:

```
Öğrenci adresi  : http://192.168.1.25:5000
Pratik modu     : http://192.168.1.25:5000/pratik
Öğretmen paneli : http://192.168.1.25:5000/ogretmen
Öğretmen şifresi: 482913
```

- Öğrenciler adrese tarayıcıdan veya öğretmen panelindeki **QR kod** ile girer.
- Windows'ta ilk çalıştırmada güvenlik duvarı sorarsa **Özel ağlar** için izin verin.

## Öğretmen paneli

| Bölüm | Ne işe yarar |
|---|---|
| **Sınavlar listesi** | **Sınavı aç**'a her basış ayrı bir sınavdır (başlık aynı olsa bile). Solda en yenisi üstte listelenir: başlık, tarih-saat, öğrenci sayısı, ortalama. Bir sınava tıklayınca öğrencileri, istatistikleri ve konu analizi açılır; Esc ya da "← Tüm sınavlar" ile listeye dönülür. Açık bırakılan bir sınava ertesi gün girilirse yeni sınav başlar. |
| **Sınav başlığı** | Örn. "9-A Python 1. Sınav". Sınav açıkken başlığı değiştirmek açık sınavın adını değiştirir. |
| **Üniteler** | Sınava girecek üniteler; sorular seçilen ünitelere eşit dağıtılır ve kolaydan zora sıralanır. |
| **Soru sayısı / Süre** | 5–30 soru, 1–180 dakika. Yeni başlayan sınavlara uygulanır. |
| **Sınavı Aç / Yeni Girişleri Kapat** | Kapalıyken yeni öğrenci başlayamaz; sınavdaki öğrenciler devam eder. |
| **Çözümleri göster** | Kapatılırsa öğrenci yalnızca puanını ve hangi soruların doğru olduğunu görür. |
| **Tekrar girişe izin ver** | Kapatılırsa aynı sınavı bitiren numara o sınava yeniden giremez (sınav yeniden açılınca girebilir). |
| **Pratik modu** | Öğrencilerin `/pratik` adresinden ünite seçip anında geri bildirimle çalışmasını sağlar. Sınav sırasında kapalı tutun. |
| **Öğrenciler** | Canlı (3 sn), arama, cevaplanan soru sayısı, kalan süre, deneme no, otomatik gönderim; öğrenciye tıklayınca soru soru ayrıntı. |
| **Silme** | Tek öğrenci (ayrıntıda "Kaydı sil"), bir sınav (listede ✕ ya da sınavın içinde "Bu sınavı sil"), her şey ("Tüm kayıtları sil", iki onaylı). Sınavı süren öğrenci varken o sınav silinemez. |
| **Konu analizi** | Sınıfın ünite/konu bazında doğru oranı; en zayıf konu en üstte. Her konuda en sık verilen yanlış cevap ve bu yanılgının açıklaması. |
| **Excel / CSV** | Seçili sınav ya da tümü; `;` ayırıcılı, UTF-8 BOM'lu; Türkçe Excel'de doğrudan açılır. |

## Öğrenci tarafı

- **Sınav:** Cevaplar yazıldıkça sunucuya kaydedilir. Sayfa yenilenir, tarayıcı kapanır veya bilgisayar
  değişirse aynı ad ve numarayla girip kaldığı yerden devam eder. Süre dolunca sınav kendiliğinden gönderilir;
  hiç gönderilmese bile son kaydedilen cevaplarla değerlendirilir.
- **Pratik modu:** Ünite seçilir, her soru yeniden üretilir, cevap anında kontrol edilir. Sonuçlar kaydedilmez.
  - **İpucu:** Cevabı söylemeden nereye bakılacağını gösterir.
  - **Neden yanlış:** Seçilen yanlış cevaba özel, öğretmenin kırmızı kalemiyle yazılmış gibi bir açıklama.
  - **Kodu adım adım izle:** Kod satır satır yürütülür; her adımda değişkenler ve ekran çıktısı görünür.
  - **Bu konudan yeni soru:** Yanlıştan sonra aynı kavram farklı değerlerle hemen tekrar sorulur.
  - **Konu tamamlama:** Bir şablonda ipucusuz iki doğru konuyu tamamlar; içindekiler sayfası ilerlemeyi gösterir.
- **Sınav sonucu:** Öğretmen çözümleri açtıysa her yanlışta "neden yanlış" notu ve kodun adım adım izi görünür.
- **Soru tipleri:** çoktan seçmeli, doğru/yanlış, boşluk doldurma, kısa cevap ve kod yazma (açık uçlu;
  her ünitede en az iki kod yazma sorusu).

## Ayarlar (isteğe bağlı ortam değişkenleri)

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `PYTEST_SIFRE` | rastgele 6 hane | Sabit öğretmen şifresi |
| `PYTEST_SURE` | `900` | Veritabanı ilk oluşturulurken varsayılan sınav süresi (saniye); sonra panelden değişir |
| `PYTEST_PORT` | `5000` | Port |
| `PYTEST_DB` | `results.db` | SQLite veritabanı yolu |

Örnek (Windows PowerShell): `$env:PYTEST_SIFRE="1234"; python server.py`

## Güvenlik ve güvenilirlik

- **Cevap anahtarı sunucuda:** Sınav sırasında tarayıcıya cevap gönderilmez; puanlama sunucuda yapılır.
- **Öğrenci kodu çalıştırılmaz:** Kod soruları AST ile yapısal olarak denetlenir; farklı doğru yazımlar kabul edilir.
- **Doğrulanmış soru bankası:** Testler her şablonu 120 farklı değerle üretir ve soru kodunu gerçekten
  çalıştırarak cevap anahtarının doğruluğunu kontrol eder.
- **Süre sunucuda denetlenir**, 30 sn ağ toleransıyla.
- **Şifre koruması:** Yalnızca istek başlığıyla; 10 hatalı denemede 1 dakika kilit.
- **Girdi sınırları**, **Content-Security-Policy**, **CSV enjeksiyonu koruması**.
- **Kalıcı kayıt:** SQLite (WAL). Şema sürümlüdür; eski veritabanları ilk açılışta otomatik güncellenir.
- **İnternet gerektirmez:** CDN yok, yazı tipleri sunucuya gömülü, QR kod sunucuda üretilir. `waitress` ile çok
  kullanıcılı çalışır.
- **Kod izi güvenliği:** Yalnızca sunucuda saklanan şablon kodu izlenir; öğrenci kodu hiçbir zaman çalıştırılmaz.
  İz 200 adım ve 5000 karakter çıktıyla sınırlıdır.

## Testler

```bash
pip install -r requirements-dev.txt
python -m pytest
```

Testler şunları da doğrular: her şablonun ipucu ve yanlış şık açıklamaları eksiksiz, ipuçları cevabı ele
vermiyor, her şablon 500 üretimde en az 12 farklı soru veriyor ve kod izinin son çıktısı cevap anahtarıyla aynı.

GitHub Actions her push'ta testleri Linux (Python 3.10, 3.13) ve Windows'ta (Python 3.9, 3.13) çalıştırır.

## Geliştirme

Proje genişlemeye göre tasarlandı: her ünite ayrı bir dosyadır, yeni soru şablonu tek bir fonksiyondur
ve testler yeni şablonları kendiliğinden doğrular. Mimari, yeni ünite/soru/denetleyici ekleme ve yol
haritası için: **[docs/GELISTIRME.md](docs/GELISTIRME.md)**

Görsel dil (renkler, yazı tipleri, bileşenler ve kuralları): **[docs/TASARIM.md](docs/TASARIM.md)**

Sürüm notları: **[CHANGELOG.md](CHANGELOG.md)**

---
BÇ-GKAL
