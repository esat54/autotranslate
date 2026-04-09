# 🚀 Auto-Translator

> macOS ve Windows için **herzaman üstte (always-on-top)** duran, pratik bir ekran çevirmeni.  
> Sadece farenizle bir metni seçin ve çeviriniz anında ekrana gelsin! Uygulama değiştirmeye, kopyala-yapıştır yapmaya son.

![CI](https://github.com/esat54/autotranslate/actions/workflows/ci.yml/badge.svg)
![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)
![macOS](https://img.shields.io/badge/platform-macOS-lightgrey.svg)
![Windows](https://img.shields.io/badge/platform-Windows-blue.svg)
![License MIT](https://img.shields.io/badge/license-MIT-green.svg)

---

## ✨ Özellikler

| Özellik | Açıklama |
|---|---|
| 🌍 **Cross-platform** | macOS (fare ile seçildiğinde otomatik) ve Windows (Kısayol ile) desteği. |
| 🎨 **Gelişmiş Temalar** | Hem Koyu (Dark) hem Açık (Light) tema seçeneği. |
| 🔁 **Dil Yönü** | EN → TR ve TR → EN arasında anında geçiş (Ayarlar üzerinden). |
| ⚙️ **Özelleştirme** | Pencere şeffaflığını (opacity) ve minimum karakter sınırını ayarlayabilirsiniz. |
| ⏱ **Çeviri Geçmişi** | Son 20 çeviriyi hafızada tutar, geçmiş tuşuna (⏱) tıklayarak ulaşabilirsiniz. |
| 📋 **Kopyala Butonu** | Tek tıkla ekranda beliren çeviriyi panoya kopyalayın. |
| 🔒 **Gizlilik** | Chrome vb. uygulamalardan aldığınız pano (clipboard) verisi işlemlerden sonra otomatik olarak ilk haline döner. |
| 🚀 **Tek Tıkla Kurulum** | Kullanıcı dostu otomatik kurulum (`baslat.sh` ve `baslat.bat`) komutları içerir. |

---

## ⚡ Hızlı Kurulum & Kullanım

Hiçbir teknik ayarla uğraşmak istemiyorsanız, sadece şu adımları izleyin:

### 1. Dosyaları İndirin
Projeyi ya sağ üstteki `Code > Download ZIP` diyerek indirin, ya da terminal üzerinden klonlayın:
```bash
git clone https://github.com/esat54/autotranslate.git
cd autotranslate
```

### 2. Uygulamayı Başlatın
Aşağıdaki komut sizin için **eksik tüm Python paketlerini indirecek** ve **uygulamayı başlatacaktır**.

** Mac ve 🐧 Linux kullanıcıları için:**
Terminalde sadece şunu yazın:
```bash
./baslat.sh
```
*(Eğer "Permission denied" benzeri bir hata alırsanız önce `chmod +x baslat.sh` yazın).*

**⊞ Windows kullanıcıları için:**
Klasörün içine girip `baslat.bat` dosyasına **çift tıklamanız** (veya terminalde çalıştırmanız) yeterlidir.

---

## 🖥 Platforma Özel Notlar

Tam verim almak için lütfen kendi işletim sisteminize uygun ufak ayarları okuyun:

###  macOS
- Çalışma prensibi: **Herhangi bir ekranda metni farenizle seçmeniz yeterlidir.** Seçilen metin otomatik olarak çevrilir.
- Safari'de, PDF okuyucularda veya TextEdit içinde (Native uygulamalarda) muazzam hızlı çalışır.
- Chrome veya Edge gibi tarayıcılarda da harika çalışır (Otomatik `Cmd+C` yöntemini kullanarak gizlice metni kopyalar, size fark ettirmeden geri eski haline döndürür).
- **⚠️ ZORUNLU AYAR:** macOS güvenliği gereği bu tarz ekran okuyuculara **Erişilebilirlik izni** vermeniz şarttır.
  1. `Sistem Ayarları (System Settings) → Gizlilik ve Güvenlik (Privacy & Security) → Erişilebilirlik (Accessibility)`
  2. Terminal (veya VS Code vs.) uygulamasının yanındaki anahtarı **AÇIK** hale getirin.
  3. Daha detaylı rehber için: [docs/setup_macos.md](docs/setup_macos.md)

### ⊞ Windows
- Çalışma prensibi: Windows'un doğası gereği farenizin ekrandaki hareketleri gizlilik sebebiyle okunamayacağından, Windows'ta süreç **kısayol ile (Hotkey)** çalışır.
- Herhangi bir metni seçin ve varsayılan olarak **`Ctrl + Shift + T`** tuş kombinasyonuna basın.
- Bunu yaptıktan sonra çeviri küçük pencerenizde anında belirecektir.
- Kısayol tuşunuzu daha sonra (⚙) Ayarlar panelinden dilediğiniz gibi değiştirebilirsiniz.
- Daha detaylı rehber için: [docs/setup_windows.md](docs/setup_windows.md)

---

## ⚙️ Uygulama Ayarları

Uygulamanın çalışır penceresinin sağ üstündeki **⚙** (Dişli/Ayarlar) butonuna tıklayarak açabileceğiniz menüdeki özellikler şunlardır:

- **Theme (Tema)** — Göz yormaması için Koyu veya Açık tema seçimi.
- **Language pair (Dil)** — Hangi dilden hangi dile çeviri yapılacağı (`EN → TR` veya `TR → EN`).
- **Opacity (Şeffaflık)** — Uygulamanın çalışırken diğer pencerelerin (örneğin filmin) üstünü kapatmaması için transparanlık (0.4 – 1.0 arası).
- **History (Geçmiş Özelliği)** — Uygulamanın bir önceki yaptığınız çevirileri hafızada tutmasını açıp kapamanızı sağlar.
- **Auto-copy (Oto-Kopyala)** — Her çevirinin sonucunu kopyala düğmesine basmadan direkt olarak hafızaya almasını sağlar.

*Tüm ayarlarınız anlık olarak bilgisayarınıza `~/.autotranslator/settings.json` adresi altında saklanır, böylece bilgisayarı yeniden başlatsanız bile kaybolmazlar.*

---

## 📄 Lisans
Bu proje geliştiricilere yararlı olmak gayesiyle MIT Lisansı altında paylaşılmıştır. Dilediğiniz gibi klonlayıp düzenleyebilirsiniz!
