# SPEC (AUTOPILOT): Randevu Alma Web Sayfası

## 1. Özet
React + localStorage randevu uygulaması. Kullanıcının söylemediği
8 detay kendi kararımla eklendi.

## 2. Simülasyon
- Müşteri: randevu al, gör, iptal et, yenile
- Yönetici: giriş, listele, filtrele, iptal
- Hatalar: çift submit, geçmiş tarih, aynı saat, boş form
- Mobil: 375px aynı akış

## 3. Referans Analizi (prensip, kopya değil)
- **Calendly**: tek akışta 3 adım → Prensip: az adım çok bilgi
- **Cal.com**: boş ekran yönlendirir → Prensip: boş ekran öğreticidir
- **Doctolib**: hata alan yanında → Prensip: hata anında ve yerinde
- **Acuity**: admin arama+filtre → Prensip: admin hız, müşteri sadelik

## 4. Kararlar

### Karar 1: Telefon doğrulama
- **Karar:** +90 5xx regex, hata alan altında
- **Gerekçe:** TR hedefli
- **Alternatif:** Sadece uzunluk (yetersiz)
- **Risk:** Yurtdışı reddi → ülke seçici sonradan

### Karar 2: Çakışma
- **Karar:** Submit anında localStorage tara, aynı tarih+saat reddet
- **Gerekçe:** Tek kullanıcı için yeterli
- **Alternatif:** Sunucu kilidi (gereksiz)
- **Risk:** İki sekmede race → ileride DB

### Karar 3: Boş durum
- **Karar:** "Henüz randevu yok → İlk randevu" butonu
- **Gerekçe:** Cal.com prensibi
- **Alternatif:** Boş tablo (kötü)
- **Risk:** Yok

### Karar 4: Admin
- **Karar:** Tek şifre, .env, sessionStorage 30dk
- **Gerekçe:** Küçük ekip
- **Alternatif:** Kullanıcı adı+şifre (gereksiz)
- **Risk:** Şifre paylaşımı

### Karar 5: Silme
- **Karar:** Soft delete (deleted:true)
- **Gerekçe:** Geri alınabilir
- **Alternatif:** Hard delete
- **Risk:** localStorage şişer

### Karar 6: Erişilebilirlik
- **Karar:** aria-label, tab sırası, AA kontrast
- **Gerekçe:** Modern standart, düşük maliyet
- **Alternatif:** Sonradan (borç)
- **Risk:** Yok

### Karar 7: Zaman dilimi
- **Karar:** Local time, ISO kayıt
- **Gerekçe:** Tek bölge
- **Alternatif:** UTC+TZ (gereksiz)
- **Risk:** Çoklu TZ karışır

### Karar 8: Yükleme
- **Karar:** Submit sırasında buton disabled + "Kaydediliyor..."
- **Gerekçe:** Çift submit + geri bildirim
- **Alternatif:** Sadece disabled
- **Risk:** Yok

## 5. Kapsam
- In: randevu CRUD, admin, boş/hata durumları
- Out: ödeme, e-posta, çoklu şube/admin

## 6. Kalite
- [x] Telefon regex · [x] Geçmiş tarih · [x] Çakışma
- [x] Admin env · [x] Mobile · [x] Boş durum
- [x] Yükleniyor · [x] a11y · [x] Çift submit · [x] Soft delete

## 7. DoD
- Randevu alınır, admin görür
- Çift submit ikinci oluşturmaz
- 375px'te çalışır
- Geçmiş tarih seçilemez
- Boş ekran yönlendirir
- Klavye ile tamamlanabilir
