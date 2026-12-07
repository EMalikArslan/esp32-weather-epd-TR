# ESP32 e-kâğıt hava durumu ekranı (Türkçe uyarlama)

Wi-Fi'li bir ESP32 kartı ve 7,5 inç e-kâğıt ekranla çalışan, pille aylarca giden hava durumu göstergesi. Hava verisini OpenWeatherMap'ten alır; üzerindeki sensör oda sıcaklığını ve nemini ölçer.

Bu depo, Luke Marzen'in geliştirdiği [lmarzen/esp32-weather-epd](https://github.com/lmarzen/esp32-weather-epd) projesinin çatalıdır. Ekran metinleri Türkçeye çevrildi, yazı tiplerine Türkçe harfler eklendi ve varsayılan ayarlar Türkiye'ye göre düzenlendi. Özgün proje ve tüm emeği için teşekkürler.

<p float="left">
  <img src="showcase/assembled-demo-raleigh-front.jpg" />
</p>

Fotoğraf özgün projeden alınmıştır, ekranda İngilizce arayüz görünür. Türkçe metinlerin ekrandaki yazı tipiyle görünüşü aşağıdadır. Bu önizleme, depodaki yazı tipi verisinden bilgisayarda ve örnek değerlerle çizildi; cihaz fotoğrafı değildir.

![Türkçe metin önizlemesi](showcase/turkce-metin-onizleme.png)

## Bu uyarlamada ne değişti?

| Değişiklik | Dosya |
|---|---|
| Türkçe dil dosyası: ekran etiketleri, gün ve ay adları, ay evreleri, UV ve hava kalitesi düzeyleri, yön kısaltmaları, hata ekranı başlıkları | `platformio/include/locales/locale_tr_TR.inc` |
| Yazı tiplerine Ğ, ğ, İ, ı, Ş, ş harfleri eklendi (13 yazı tipi, 16 boyut) | `platformio/lib/esp32-weather-epd-assets/fonts/` ve `fonts/add_turkish_glyphs.py` |
| Varsayılan ayarlar: Türkçe, °C, km/h, hPa, km, mm | `platformio/include/config.h` |
| Örnek konum İstanbul, Türkiye saat dilimi, "7 Aralık Pazartesi" biçiminde tarih | `platformio/src/config.cpp` |
| Bu belge | `README.tr.md` |
| Derleme iş akışı: Python 3.12 (çalıştırıcıda 3.9 artık yok) ve elle başlatma seçeneği | `.github/workflows/build.yaml` |

Çizim, ağ ve güç yönetimi kodu değiştirilmedi. Değişiklikler 7 Aralık 2026 tarihlidir ve özgün projenin 22 Temmuz 2026 tarihli `c78ad15` sürümü üzerine yapılmıştır.

### Sınama durumu

Bilgisayarda sınananlar:

- Dil dosyası, projenin kendi başlık dosyalarıyla derlendi; yazılımın beklediği 218 tanımın hepsi yerinde.
- Türkçe metinlerin ekrandaki kutulara sığdığı, yazı tipi ölçüleriyle hesaplandı. En geniş etiket yaklaşık 90 piksel yer tutuyor, kutuda 114 piksel var.
- Yamalanan yazı tipi dosyalarının tamamı C++ derleyicisinden geçirildi.
- Projenin kendi tarih biçimlendiricisi Türkçe gün ve ay adlarıyla çalıştırıldı.
- Yazı tipi dosyalarında eklenen altı harf dışındaki 218 karakter, özgün depodakilerle bit bit aynı.

Derleme: yazılım, bu çatalın varsayılan ayarlarıyla (Türkçe dil, FireBeetle 2 ESP32-E kartı) GitHub Actions üzerinde PlatformIO ile Linux ve Windows'ta derlendi. Güncel sonuç deponun [Actions sekmesindedir](https://github.com/EMalikArslan/esp32-weather-epd-TR/actions).

Gerçek kartta ve e-kâğıt ekranda henüz denenmedi. Kurup denerseniz sonucu [sorun bildirimi](https://github.com/EMalikArslan/esp32-weather-epd-TR/issues) olarak yazmanız çok işe yarar.

## Özellikler

- Çok düşük güç tüketimi: uykuda yaklaşık 14 μA, ekran yenilenirken (yaklaşık 15 saniye) yaklaşık 83 mA.
- Uzun pil ömrü: 5000 mAh pille, 30 dakikada bir güncellemede 6-12 ay.
- Ayarlanabilir ekran: dil, birimler, saat ve tarih biçimi, hava kalitesi ölçeği ve daha fazlası.
- Kolay şarj: USB-C üzerinden şarj ve pil durumu göstergesi.

Sağ alttaki saatlik grafik, sıcaklığı çizgiyle, yağış olasılığını (istenirse yağış miktarını) taralı sütunlarla gösterir.

## Gerekli parçalar

Aşağıdaki bağlantıların bir kısmı özgün proje sahibinin satış ortaklığı bağlantısıdır; bu bağlantılardan yapılan alışveriş size ek ücret çıkarmadan özgün projeye destek olur.

| Parça | Önerilen | Not | Bağlantı |
|---|---|---|---|
| ESP32 kartı | FireBeetle 2 ESP32-E | Düşük güç tüketimi için tasarlanmış; USB-C ve pil şarj devresi üzerinde | [DFRobot](https://www.dfrobot.com/product-2195.html?tracking=PfSxQ8) |
| E-kâğıt ekran | [Panel desteği](#panel-desteği) bölümüne bakın | | |
| Adaptör kartı | DESPI-C02 | Waveshare HAT (rev 2.2 ve 2.3) önerilmez | [AliExpress](https://www.aliexpress.us/item/3256804446769469.html) |
| Sensör | BME280 | Sıcaklık, nem ve basınç ölçer; 3,3 V ve 5 V ile çalışır | Birçok satıcıda bulunur |
| Pil | JST-PH2.0 bağlantılı 3,7 V LiPo | Kapasite serbest; 5000 mAh ile 6 aydan uzun gider | Birçok satıcıda bulunur |
| Kutu | [Kutu seçenekleri](#kutu-seçenekleri) bölümüne bakın | | |

Ayrıca gerekenler:

- Bağlantı kabloları (lehim yapmak istemiyorsanız jumper kablo).
- Havya ve lehim (lehimsiz parça seçerseniz gerekmez).
- Linux, Windows ya da macOS kurulu bir bilgisayar; ayarları yapıp yazılımı karta yüklemek için.
- İsteğe bağlı bir basmalı düğme; kutunun dışına sıfırlama düğmesi koymak isterseniz. Koymazsanız kartın üzerindeki düğme kullanılır.

### Panel desteği

Waveshare ve Good Display aynı panelleri üretir, ikisi de çalışır.

| Panel | Çözünürlük | Renk | Not |
|---|---|---|---|
| Waveshare 7,5 inç e-kâğıt (v2) | 800x480 | Siyah, beyaz | Önerilen. [Ürün sayfası](https://www.waveshare.com/product/7.5inch-e-paper.htm) |
| Good Display 7,5 inç (GDEY075T7) | 800x480 | Siyah, beyaz | [Ürün sayfası](https://www.aliexpress.com/item/3256802683908868.html) |
| Waveshare 7,5 inç e-kâğıt (B) | 800x480 | Kırmızı, siyah, beyaz | [Ürün sayfası](https://www.waveshare.com/product/7.5inch-e-paper-b.htm) |
| Good Display 7,5 inç (GDEY075Z08) | 800x480 | Kırmızı, siyah, beyaz | [Ürün sayfası](https://www.aliexpress.com/item/3256803540460035.html) |
| Waveshare 7,3 inç ACeP (F) | 800x480 | 7 renk | [Ürün sayfası](https://www.waveshare.com/product/displays/e-paper/epaper-1/7.3inch-e-paper-f.htm) |
| Good Display 7,3 inç (GDEY073D46) | 800x480 | 7 renk | [Ürün sayfası](https://www.aliexpress.com/item/3256805485098421.html) |
| Good Display 7,3 inç (GDEP073E01) | 800x480 | 7 renk | [Ürün sayfası](https://www.good-display.com/blank7.html?productId=533) |
| Waveshare 7,5 inç e-kâğıt (v1) | 640x384 | Siyah, beyaz | Sınırlı destek, bazı bilgiler gösterilmez ([örnek](showcase/demo-waveshare75-version1.jpg)) |
| Good Display 7,5 inç (GDEW075T8) | 640x384 | Siyah, beyaz | Sınırlı destek, bazı bilgiler gösterilmez ([örnek](showcase/demo-waveshare75-version1.jpg)) |

Yazılımın ek renk desteği sınırlıdır. Çok renkli paneller daha uzun sürede yenilenir, bu da pil ömrünü kısaltır.

Hangi paneli ve adaptör kartını kullandığınızı `config.h` dosyasının başında seçersiniz. Varsayılan seçim siyah beyaz v2 panel ve DESPI-C02 kartıdır.

### Kutu seçenekleri

- **Ahşap, kendin yap.** Özgün projenin sahibi bir tahta parçasını alttan oyarak ayak yapmış. Arkaya kısa bir USB uzatma kablosu koymuş; böylece parçaları sökmeden pili şarj edebiliyor. Ekranı elle yenilemek için bir sıfırlama düğmesi bağlamış, alt kapağı 3B yazıcıdan basıp mıknatısla tutturmuş. E-kâğıt çok ince olduğu için arkasına ince bir akrilik levha koymuş. Ölçüler: derinlik 63 mm, yükseklik 49 mm, genişlik 170,2 mm (ekranın genişliği), ekran açısı 80 derece, ekran ön yüzden 15 mm içeride.
- **3B baskı.** Topluluğun paylaştığı tasarımların güncel listesi özgün belgededir: [Enclosure Options](https://github.com/lmarzen/esp32-weather-epd#enclosure-options).
- **Resim çerçevesi.**

### Lehimsiz parça seçimi

Parçaları dikkatli seçerseniz hiç lehim yapmadan kurabilirsiniz:

- Bağlantılar için jumper kablo alın.
- Kartı pinleri takılı olarak alın: [FireBeetle 2 ESP32-E (pin başlıklı)](https://www.dfrobot.com/product-2231.html?tracking=PfSxQ8).
- BME280 sensörünü pinleri fabrikada lehimlenmiş olarak alın.
- Jumper kabloyla uyumlu bir sıfırlama düğmesi alın.

## Kurulum

### Bağlantılar

Pil karttaki JST yuvasına takılıyken kartı USB-C ile prize bağlarsanız pil şarj olur.

> **Uyarı**
> JST-PH2.0 bağlantılarında artı ve eksi uçların sırası standart değildir. Pili takmadan önce karttaki işaretlerle karşılaştırın; gerekirse soketteki kabloların yerini değiştirin. Ters bağlanan pil karta zarar verebilir.

Waveshare artık e-kâğıt HAT kartının 2.3 sürümünü gönderiyor. Bu sürümde fazladan bir `PWR` pini vardır (aşağıdaki şemada görünmez); bu pini 3,3 V'a bağlayın.

DESPI-C02 adaptöründeki anahtar doğru konumda olmazsa ekran çalışmaz:

- RESE: 0.47 konumuna alın.

Waveshare E-Paper Driver HAT üzerindeki iki anahtar da doğru konumda olmalıdır:

- Display Config: B konumu.
- Interface Config: 0 konumu.

Daha uzun pil ömrü için karttaki "low power" köprüsünü kesebilirsiniz. Üreticinin [belgesine](https://wiki.dfrobot.com/FireBeetle_Board_ESP32_E_SKU_DFR0654) göre bu köprü kesilince durağan tüketim 500 μA azalır ve uyku modunda 13 μA'ya iner; köprü kesildikten sonra karttaki RGB LED yalnızca USB beslemesiyle yanar.

![DESPI-C02 sürücü kartıyla bağlantı şeması](showcase/wiring_diagram_despi-c02.png)

### Ayar, derleme ve yükleme

Kitaplıkları indirmek, derlemek ve karta yüklemek için VSCode'un PlatformIO eklentisi kullanılır.

1. Bu depoyu klonlayın ya da .zip olarak indirip açın.
2. VSCode'u kurun.
3. PlatformIO eklentisini kurun: <https://platformio.org/install/ide?install=vscode>
4. Projeyi VSCode'da açın: *File > Open Folder...* ile depodaki `platformio` klasörünü seçin.
5. Ayarları yapın. Ayarların çoğu [config.cpp](platformio/src/config.cpp) dosyasında, birkaçı [config.h](platformio/include/config.h) dosyasındadır. Dil ve birimler bu çatalda hazır gelir. Sizin girmeniz gerekenler:
   - Wi-Fi ağ adı ve parolası (`WIFI_SSID`, `WIFI_PASSWORD`).
   - OpenWeatherMap API anahtarı (`OWM_APIKEY`); ücretsizdir, aşağıdaki bölüme bakın.
   - Bulunduğunuz yerin enlemi ve boylamı (`LAT`, `LON`) ile ekranda görünecek şehir adı (`CITY_STRING`). Şehir adının yazımı için [Türkiye'de kullanırken](#türkiyede-kullanırken) bölümüne bakın.
   - İsterseniz güncelleme aralığı (`SLEEP_DURATION`, varsayılan 30 dakika) ve gece güncelleme yapılmayan saatler (`BED_TIME`, `WAKE_TIME`; varsayılan 00:00-06:00).
   - Farklı bir panel, adaptör kartı ya da sensör kullanıyorsanız `config.h` dosyasının başındaki seçimler.

   Her ayarın açıklaması dosyalarda (İngilizce) yazılıdır.
6. Derleyip yükleyin.
   - ESP32'yi USB ile bilgisayara bağlayın.
   - VSCode penceresinin altındaki ok simgesine basın (üzerine gelince "PlatformIO: Upload" yazar). PlatformIO gereken kitaplıkları kendisi indirir, derler ve karta yükler.
   - FireBeetle 2 ESP32-E ile `Wrong boot mode detected (0x13)! The chip needs to be in download mode.` hatası alırsanız kartın beslemesini kesin, GPIO0 pinini ([0/D5 olarak işaretli](https://wiki.dfrobot.com/FireBeetle_Board_ESP32_E_SKU_DFR0654#target_5)) GND'ye bağlayın ve kartı yeniden besleyin; kart yükleme moduna geçer.
   - Yükleme sırasında başka hata alırsanız bilgisayarınıza kartın USB sürücüsünü kurmanız gerekebilir.

### OpenWeatherMap API anahtarı

Anahtar almak için buradan üye olun, ücretsizdir: <https://openweathermap.org/api>

Yazılım iki ayrı servise istek gönderir: "One Call" ve "Air Pollution". One Call API 3.0 yalnızca "One Call by Call" aboneliğinde vardır. Bu ayrı abonelikte günde 1.000 çağrı ücretsizdir, fazlası çağrı başına ücretlendirilir. Cihaz 30 dakikalık aralıkta günde en çok 48 kez güncellenir.

Abone olup ücret ödememek için özgün belgedeki adımlar:

- <https://home.openweathermap.org/subscriptions/billing_info/onecall_30/base?key=base&service=onecall_30> adresine gidin.
- Yönergeleri izleyip aboneliği tamamlayın.
- <https://home.openweathermap.org/subscriptions> sayfasında "Calls per day (no more than)" değerini 1.000 yapın. Böylece ücretsiz çağrı sayısı hiç aşılmaz.

## Türkiye'de kullanırken

**Şehir adı.** Ekrandaki yazı tipi her harfi tek baytla tutar. Bu yüzden `CITY_STRING` içinde Türkçe harfleri doğrudan yazamazsınız; aşağıdaki kodlarla yazmanız gerekir. Kod harfin yerine, başında ters eğik çizgiyle yazılır.

| Harf | Kod | Harf | Kod | Harf | Kod | Harf | Kod |
|---|---|---|---|---|---|---|---|
| Ç | `\307` | ç | `\347` | Ö | `\326` | ö | `\366` |
| Ğ | `\320` | ğ | `\360` | Ü | `\334` | ü | `\374` |
| İ | `\335` | ı | `\375` | Ş | `\336` | ş | `\376` |

Örnekler: İstanbul `"\335stanbul"`, İzmir `"\335zmir"`, Şanlıurfa `"\336anl\375urfa"`, Eskişehir `"Eski\376ehir"`, Muğla `"Mu\360la"`, Çanakkale `"\307anakkale"`, Diyarbakır `"Diyarbak\375r"`, Iğdır `"I\360d\375r"`.

**Yazı tipi.** `config.h` dosyasındaki yazı tiplerinden Lato dışındakilerin hepsinde Türkçe harfler vardır. Depodaki Lato dosyasında ğ, ş ve İ harfleri bulunmadığı için bu yazı tipini Türkçe ekranda kullanmayın. Ekran düzeni varsayılan FreeSans yazı tipine göre tasarlanmıştır.

Türkçe harfler, yazı tiplerinde İzlandaca harflerin (Ð, Ý, Þ, ð, ý, þ) yerine konmuştur. Depodaki öbür diller bu harfleri kullanmadığı için onlar etkilenmez.

**Hava kalitesi.** Kitaplıkta Türkiye'nin ulusal hava kalitesi indeksi yoktur. Varsayılan olarak ABD ölçeği seçilidir; ulusal indeksle aynı altı düzeyi ve aynı 0-500 aralığını kullanır. Düzey adları ulusal indeksteki gibi yazılmıştır: İyi, Orta, Hassas, Sağlıksız, Kötü, Tehlikeli. Kirletici eşikleri farklı olabileceği için ekrandaki değer resmî izleme sitesindeki değerle birebir aynı çıkmayabilir. Avrupa ölçeğini (CAQI) isterseniz `locale_tr_TR.inc` dosyasında `AQI_SCALE` satırını `EUROPEAN_UNION_CAQI` yapın.

**Hava uyarıları.** Uyarı metinleri OpenWeatherMap'ten geldiği gibi gösterilir ve çevrilmez. Özgün belgeye göre bu metinler İngilizcedir. Türkiye için hangi dilde geldiği bu uyarlamada sınanmadı; metin Türkçe harf içerirse bu harfler ekranda bozuk çıkar. Uyarıları kapatmak için `config.h` dosyasında `DISPLAY_ALERTS` değerini 0 yapın.

**Birimler ve dil.** Başka birim isterseniz (örneğin rüzgâr için m/s, basınç için mmHg) `config.h` dosyasında ilgili satırın başındaki `//` işaretini kaldırıp eskisinin başına koyun; her ölçü için tek satır etkin olmalıdır. İngilizceye dönmek için aynı dosyada `LOCALE` değerini `en_US` yapın.

**Seri port çıktısı.** Hata ayıklama iletileri İngilizce bırakılmıştır. Ekranda da görünen birkaç ileti seri port ekranına Türkçe yazılır ve buradaki Türkçe harfler bozuk görünebilir; ekrandaki görünüşü etkilemez.

**Parça temini.** BME280 sensörü ve LiPo pil Türkiye'deki elektronik malzeme satıcılarında kolay bulunur. E-kâğıt panel, adaptör kartı ve FireBeetle kartı için önce yerli satıcılara bakın; bulamazsanız üreticinin sitesinden ya da yukarıdaki bağlantılardan sipariş edebilirsiniz. Yurt dışı siparişinde gümrük vergisini ve teslim süresini hesaba katın.

**Pil güvenliği.** Koruma devreli LiPo pil kullanın. Pili delmeyin, ezmeyin, kutuya sıkıştırmayın; şişmiş pili kullanmayın. İlk şarjı gözünüzün önünde yapın.

## Hata ekranları ve sorun giderme

| Ekrandaki yazı | Ne zaman çıkar? | Ne yapmalı? |
|---|---|---|
| Pil zayıf | Pil gerilimi `LOW_BATTERY_VOLTAGE` değerinin (varsayılan 3,462 V) altına inince. Ekran, gerilim bu değerin üstüne çıkana kadar yenilenmez. | Pili şarj edin. Gerilim `CRIT_LOW_BATTERY_VOLTAGE` değerinin (varsayılan 3,404 V) altına indiyse kart kendiliğinden uyanmaz; şarjdan sonra sıfırlama (RST) düğmesine basın. |
| WiFi bağlantısı kurulamadı | ESP32 ağa bağlanamayınca. | Parolayı kontrol edin. |
| Ağ bulunamadı | Ayarlardaki ağ adı ortamda görünmeyince. | Ağ adının doğru yazıldığına ve cihazın kapsama alanında olduğuna bakın. |
| One Call 3.0 API ya da Air Pollution API, altında bir kod | OpenWeatherMap isteğinde hata olunca. Artı kodlar HTTP durum kodudur; sıfır ve eksi kodlar ESP32 tarafındaki hatayı gösterir. | `401: Unauthorized` çoğunlukla yanlış API anahtarı ya da One Call 3.0 aboneliğinin açılmamış olması demektir. `-1`, `-11` ve `-258` kodlarında `config.cpp` içindeki `HTTP_CLIENT_TCP_TIMEOUT` değerini artırmayı deneyin. |
| Saat eşitlenemedi | Saat, zaman sunucularından (`NTP_SERVER_1`, `NTP_SERVER_2`) alınamayınca. Yazılım yüklendikten hemen sonra da görülebilir. | Sıfırlama düğmesine basın ya da bir sonraki güncellemeyi bekleyin. Sürerse daha yakın bir zaman sunucusu seçin ya da `NTP_TIMEOUT` değerini artırın. |

Bağlantı ve API hatalarında cihaz her `SLEEP_DURATION` süresinde (varsayılan 30 dakika) yeniden dener. Pil zayıfken gerilime göre 30 ya da 120 dakikada bir uyanıp gerilimi yeniden ölçer.

HTTP durum ifadeleri (örneğin `401: Unauthorized`) çevrilmedi; internette aratırken standart adları işe yarar.

## Lisans

Özgün proje gibi bu uyarlama da [GNU Genel Kamu Lisansı v3.0](LICENSE) ile dağıtılır. Yazı tiplerinin, simgelerin ve araçların lisansları özgün belgedeki tabloda listelenmiştir: [Licensing](README.md#licensing).

Türkçe uyarlama: [Portföy Engineering](https://portfoyengineering.com.tr/acik-kaynak)
