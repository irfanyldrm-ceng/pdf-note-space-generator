# PDF Note Space Generator

PDF ders notlarının yanına, üstüne veya altına not almak için boş alan ekleyen basit bir uygulamadır.

Bu uygulama özellikle ders slaytları ve PDF notları üzerinde not almak isteyen öğrenciler için geliştirilmiştir. Orijinal PDF sayfalarını korur ve her sayfaya ekstra not alanı ekler.

## Özellikler

- PDF sayfalarına boş not alanı ekler.
- Boş alan sağa, sola, üste veya alta eklenebilir.
- Boş alan oranı kullanıcı tarafından ayarlanabilir.
- Oran değeri 0.25 adımlarla artırılıp azaltılabilir.
- Boş alan düz, çizgili, kareli veya noktalı olabilir.
- Çizgi, kare ve nokta rengi seçilebilir.
- Birden fazla PDF aynı anda dönüştürülebilir.
- Tek PDF yüklenirse PDF olarak indirilir.
- Birden fazla PDF yüklenirse ZIP olarak indirilir.
- Dönüştürme sırasında ilerleme çubuğu gösterilir.
- Çıktı PDF’in ilk sayfası önizlenebilir.
- Web arayüzü ve terminal kullanımı desteklenir.

## Proje Yapısı

```text
pdf-note-space-app/
│
├── app.py              # Web arayüzü
├── converter.py        # PDF dönüştürme motoru
├── main.py             # Terminalden kullanım
├── requirements.txt    # Gerekli paketler
├── README.md           # Proje açıklaması
└── .gitignore
Kurulum

Proje klasörüne gir:

cd pdf-note-space-app

Gerekli paketleri yükle:

pip install -r requirements.txt
Web Arayüzü ile Kullanım

Web uygulamasını başlatmak için:

streamlit run app.py

Komuttan sonra uygulama tarayıcıda açılır. Açılmazsa terminalde görünen bağlantıyı tarayıcıya yapıştırabilirsin.

Genellikle şu adreste çalışır:

http://localhost:8501

Web arayüzünde kullanım adımları:

PDF dosyanı veya dosyalarını yükle.
Boş alanın nereye ekleneceğini seç.
Boş alan oranını ayarla.
Boş alan tipini seç.
Çizgi, kare veya nokta aralığını ayarla.
Çizgi, kare veya nokta rengini seç.
PDF'i dönüştür butonuna bas.
Çıktı önizlemesini kontrol et.
Oluşturulan PDF veya ZIP dosyasını indir.
Terminal Üzerinden Kullanım

Genel komut yapısı:

python main.py input.pdf output.pdf --side right --ratio 1 --paper lined --spacing 20 --color "#BFBFBF"

Burada:

input.pdf    # dönüştürülecek PDF
output.pdf   # oluşturulacak yeni PDF
Terminal Seçenekleri
Boş Alan Yönü

--side boş alanın hangi tarafa ekleneceğini belirler.

Kullanılabilecek seçenekler:

right   # sağ tarafa ekler
left    # sol tarafa ekler
top     # üst tarafa ekler
bottom  # alt tarafa ekler
Boş Alan Oranı

--ratio boş alanın büyüklüğünü belirler.

Örnek değerler:

0.25   # küçük boş alan
0.5    # yarım sayfa kadar boş alan
1.0    # orijinal sayfa kadar boş alan
1.5    # daha geniş boş alan
2.0    # iki kat boş alan
Boş Alan Tipi

--paper boş alanın görünümünü belirler.

Kullanılabilecek seçenekler:

blank   # düz boş alan
lined   # çizgili alan
grid    # kareli alan
dots    # noktalı alan
Aralık

--spacing çizgili, kareli veya noktalı alanlarda aralık değerini belirler.

Düşük değer daha sık çizgi veya nokta oluşturur.
Yüksek değer daha geniş aralık oluşturur.

Renk

--color çizgi, kare veya nokta rengini belirler.

Örnek:

python main.py input.pdf output.pdf --paper lined --color "#4A90E2"
Kullanım Örnekleri

Sağ tarafa çizgili not alanı ekleme:

python main.py lecture.pdf lecture_lined.pdf --side right --ratio 1 --paper lined --spacing 20

Sağ tarafa kareli not alanı ekleme:

python main.py lecture.pdf lecture_grid.pdf --side right --ratio 1 --paper grid --spacing 20

Sağ tarafa düz boş alan ekleme:

python main.py lecture.pdf lecture_blank.pdf --side right --ratio 1 --paper blank

Sağ tarafa noktalı alan ekleme:

python main.py lecture.pdf lecture_dots.pdf --side right --ratio 1 --paper dots --spacing 20

Renkli çizgili alan ekleme:

python main.py lecture.pdf lecture_blue.pdf --side right --ratio 1 --paper lined --spacing 20 --color "#4A90E2"
Sık Karşılaşılan Hatalar
ModuleNotFoundError: No module named 'fitz'

PyMuPDF kurulu değildir. Şu komutu çalıştır:

pip install pymupdf
streamlit: command not found

Streamlit kurulu değildir. Şu komutu çalıştır:

pip install streamlit
Web arayüzü açılmıyor

Terminalde çıkan bağlantıyı tarayıcıya elle yapıştır:

http://localhost:8501
Gelecek Geliştirme Fikirleri
PDF önizleme kalitesi ayarı
Daha gelişmiş not şablonları
Masaüstü uygulaması
Mobil uygulama
Mobil ve tablet uyumlu arayüz
Dosya boyutu optimizasyon seçenekleri
PDF sayfa numarası ekleme

Lisans:
Bu proje eğitim ve kişisel kullanım amacıyla geliştirilmiştir.
