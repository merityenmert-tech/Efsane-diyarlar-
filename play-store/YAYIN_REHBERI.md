# Efsane Diyarları — Google Play yayın rehberi (v3.4)

Bu klasördeki her şey Play Console'a yükleyeceğin hazır içeriktir:

| Dosya | Nereye gider |
|---|---|
| `icon-512x512.png` | Mağaza girişi → Uygulama simgesi |
| `en-US/` ve `tr-TR/` içindeki `feature-graphic-1024x500.png` | Mağaza girişi → Öne çıkan grafik |
| `*/phone-screenshots/01…08.jpg` (1080×1920) | Mağaza girişi → Telefon ekran görüntüleri |
| `*/title.txt`, `short_description.txt`, `full_description.txt` | Ad, kısa açıklama, tam açıklama |
| `*/release_notes.txt` | "Sürümde neler yeni" |
| `../firebase/firestore.rules` | Firebase konsoluna yapıştırılacak güvenlik kuralları |
| `../gizlilik.html`, `../hesap-silme.html` | Gizlilik politikası ve hesap silme sayfaları (GitHub Pages) |

> Play Console menü adları zaman zaman değişir; aşağıdaki adımlar mantığı anlatır.

---

## A. Hesap ve ön hazırlık (bir kez)

1. **Play Console geliştirici hesabı aç** (play.google.com/console): tek seferlik 25 USD, kimlik doğrulaması ister. Kişisel hesap açarsan **üretime çıkmadan önce 14 gün boyunca en az 12 test kullanıcısıyla kapalı test** yapmak zorundasın (13 Kasım 2023'ten sonra açılan kişisel hesaplar için). Kuruluş hesabında bu şart yok ama D-U-N-S numarası ister.
2. **Herkese açık bir geliştirici e-postası belirle** (mağazada görünür). Gizlilik sayfalarında e-posta yok, iletişim GitHub konularından; Play ise e-posta ister. Yeni bir e-posta açmanı öneririm.
3. **Keystore yedeği:** İmza dosyasını (`.p12`) ve şifrelerini GitHub dışında güvenli bir yere (şifre yöneticisi, USB) yedekle. Bu, "güncelleme sorunu olmasın" kuralının temelidir.

## B. Firebase (oyunun bulut hesabı için) — 10 dakika

1. console.firebase.google.com → proje **efsane-diyarlari**.
2. **Authentication → Sign-in method → E-posta/Şifre**: Etkin olsun.
3. **Firestore Database** yoksa oluştur (konumu sana yakın bir bölge seç).
4. **Firestore → Rules** sekmesi: içeriği sil, `firebase/firestore.rules` dosyasının tamamını yapıştır, **Yayınla (Publish)**.
   - Bu kurallar: kayıtları sadece sahibi okur/yazar/siler; sıralama herkese açık okunur; başka her şey kapalı.
   - Test modunda kalmış proje 30 gün sonra tamamen kapanır; kuralları yapıştırmak bunu da çözer.
5. **Authentication → Templates (Şablonlar) → Password reset (Şifre sıfırlama)**: e-posta dilini seç (Türkçe ya da İngilizce). Bu e-posta oyundaki "Şifremi unuttum" düğmesinden gönderilir.
6. **Kota:** Ücretsiz (Spark) planın günlük sınırı var (≈50 bin okuma / 20 bin yazma). Çok oyuncu gelirse bulut özelliği o gün geçici durur, oyun çevrimdışı çalışmaya devam eder. Yoğunluk olursa **Blaze** plana geçip **Faturalandırma → Bütçe uyarısı** (ör. 5 USD) koy.

## C. GitHub Pages (gizlilik ve silme sayfaları)

1. Depo → **Settings → Pages**: Kaynak "Deploy from a branch → main / (root)" olsun.
2. Sayfa adreslerini tarayıcıda aç ve çalıştığını gör. Beklenen biçim:
   - `https://merityenmert-tech.github.io/Efsane-diyarlar-/gizlilik.html`
   - `https://merityenmert-tech.github.io/Efsane-diyarlar-/hesap-silme.html`
   
   (Settings → Pages sayfasındaki gerçek adresi kullan; ben buradan doğrulayamadım.)
3. Bu iki adres Play Console'da gerekecek.

## D. Uygulamayı Play Console'da oluştur

1. **Uygulama oluştur** → Ad: `Efsane Diyarları` · Varsayılan dil: **İngilizce (ABD)** (çünkü dünya geneli) · Tür: **Oyun** · **Ücretsiz**. Bildirimleri onayla.
2. **Mağaza girişi → Ana mağaza girişi** (varsayılan dil İngilizce): `en-US/` klasöründeki başlık, kısa/tam açıklama, simge, öne çıkan grafik ve en az 2 (önerilen 8) telefon ekran görüntüsü.
3. **Çeviri ekle → Türkçe**: `tr-TR/` klasöründeki içerikler.
4. **Uygulama içeriği (App content)** bölümünde:
   - **Gizlilik politikası URL'si:** `gizlilik.html` adresi.
   - **Reklamlar:** Hayır, reklam yok.
   - **Uygulama erişimi:** "Tüm işlevlere özel giriş olmadan erişilebilir" (hesap isteğe bağlı).
   - **İçerik derecelendirme (IARC anketi):** Kategori "Oyun". Şiddet: fantastik şiddet (canavarlara ve karakterlere karşı çizgi film tarzı dövüş, kan/ürkütücü görüntü yok). Kumar yok, gerçek parayla satın alma yok, konum paylaşımı yok. Kullanıcı etkileşimi: sohbet yok; yalnızca sıralamada oyuncuların seçtiği karakter adı görünür — soruda varsa "kullanıcı adı görünür" olarak dürüstçe işaretle.
   - **Hedef kitle:** 13+ (en az "13-15" ve üstü işaretle; "13 yaş altı"nı işaretleme). AB'de dijital rıza yaşı için gizlilik sayfasında zaten uyarı var.
   - **Haber uygulaması / Covid / Devlet / Finans / Sağlık:** hepsi "Hayır".
   - **Veri güvenliği (Data safety):**
     - Veri topluyor musun? **Evet** (isteğe bağlı hesap açanlardan).
     - Toplanan veriler: **E-posta adresi** (kişisel bilgi), **Kullanıcı kimliği** (benzersiz hesap kimliği), **Ad** (karakter adı, sıralama için), **Uygulama içi içerik/oyun ilerlemesi** (karakter kaydı).
     - Amaç: **Uygulama işlevselliği** ve **Hesap yönetimi**. Reklam/analiz **işaretleme**.
     - Üçüncü taraflarla paylaşılıyor mu? **Hayır** (Firebase işleyicidir, "paylaşım" sayılmaz).
     - Aktarımda şifreleniyor mu? **Evet.** Kullanıcılar silme talep edebilir mi? **Evet.**
     - Veri toplama zorunlu mu? **Hayır, isteğe bağlı.**
   - **Hesap silme:** "Uygulama hesap oluşturmaya izin veriyor" → silme URL'si olarak `hesap-silme.html` adresini gir; uygulama içi silme yolunu da belirt (Ayarlar → Bulut hesabı → "Hesabımı ve bulut verilerimi sil").
   - **Reklam kimliği:** Kullanmıyor.
   - **Ticari/AB DSA beyanı:** Gelir elde etmiyorsan "tüccar değilim" seçeneği; tüccar seçersen adres/telefon/e-posta mağazada görünür.
5. **Mağaza ayarları:** Kategori Oyun → **Aksiyon** (veya Rol yapma). Geliştirici e-postası ve web sitesi (isteğe bağlı: GitHub deposu).

## E. Uygulamayı yükle (AAB)

1. GitHub → depo → **Actions** → en son başarılı çalıştırma → **Artifacts → EfsaneDiyarlari-PlayStore-AAB** indir, zipten `.aab` dosyasını çıkar.
2. İlk yüklemede **Play Uygulama İmzalama (Play App Signing)**'i kabul et (varsayılan). Bizim imzamız "yükleme anahtarı" olur.
3. **Test → Dahili test** → yeni sürüm oluştur → AAB'yi yükle → kendi hesabını test kullanıcısı ekle → telefonundan Play'den kur ve dene. **Yayın öncesi rapor (Pre-launch report)** sonuçlarına bak.
4. Kişisel hesapsa: **Test → Kapalı test** → AAB'yi yükle → **12+ kişiyi** (Google Grubu ya da e-posta listesi) ekle → davet bağlantısını gönder → hepsi **14 gün boyunca** katılımda kalsın. 14. günden sonra panelde **"Üretim erişimi için başvur"** çıkar.
5. Üretim → **Ülkeler/bölgeler → hepsini seç**. Fiyat: ücretsiz.
6. **Üretim → Yeni sürüm** → aynı AAB → sürüm notu (`release_notes.txt`) → incele → **Yayına al**. İlk inceleme birkaç gün sürebilir.

## F. Dikkat edilecekler

- **Güncelleme sorunu olmasın:** Her `git push` yeni bir sürüm kodu üretir (çalışma numarası); uygulama kimliği ve imza sabit. Güncellemek için Actions'tan yeni AAB indirip Play'e yükle.
- **APK'dan Play'e geçiş:** Şimdiye kadar telefonuna kurduğun APK ile Play'den inen sürüm farklı imzayla gelir. Önce oyunda **Ayarlar → Bulut hesabı → "Şimdi buluta kaydet"**, sonra APK'yı kaldırıp Play'den kur, "Buluttan yükle" ile karakterini getir.
- **Gemini/ChatGPT görselleri:** Eşya ikonlarında kullandığın yapay zekâ görsellerinin kullanım şartlarının ticari/mağaza dağıtımına izin verdiğini kendin bir kez kontrol et.
- **Ad ve ticari marka:** "Efsane Diyarları" adının başka bir uygulamayla çakışmadığına Play'de arama yaparak bak. Mağaza metinlerinde başka oyunların adı geçmiyor.
- **Diller:** Oyun yalnızca Türkçe ve İngilizce. Başka dil telefonlarda İngilizce açılır; ayarlardan değişir.
- **Eski telefonlar:** Çok eski Android System WebView varsa oyun açılmak yerine "WebView'i güncelle" uyarısı gösterir.
- **Hedef API:** Uygulama API 36 hedefler (Play'in 2026 şartı karşılanıyor).
- **Yayından sonra:** Play Console → **Android vitals** ve **Yorumlar**'ı takip et; Firebase → Kullanım sekmesinden kotaya bak.
