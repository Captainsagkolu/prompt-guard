# SPEC: Randevu Alma Web Sayfası (ASK modu)

## 1. Özet
Müşterilerin ad+telefon ile randevu alabileceği, yöneticinin şifreli
ekrandan randevuları görebildiği React tek sayfa uygulaması.

## 2. Kullanıcı Cevapları
1. Teknoloji → React
2. Çakışma → Evet
3. Bilgiler → Ad + telefon
4. Admin ekranı → Evet

## 3. Simülasyon
- Müşteri: randevu al, gör, iptal et
- Yönetici: giriş, listele, filtrele

## 4. Varsayımlar
- Telefon: +90 5xx xxx xx xx regex
- Geçmiş tarih seçilemez
- Aynı saat engellenir
- Admin şifresi .env'den
- Veri localStorage (DB'ye taşınabilir)

## 5. Kapsam
- In: randevu oluştur/listele/iptal, admin giriş
- Out: ödeme, e-posta, çoklu şube

## 6. Fonksiyonel
- FR1: Form (ad, telefon, hizmet, tarih/saat)
- FR2: Çakışma engeli
- FR3: Onay ekranı
- FR4: Admin tablo
- FR5: İptal butonu

## 7. Kalite
- [x] Telefon regex · [x] Geçmiş tarih · [x] Çakışma
- [x] Admin env · [x] Mobile · [x] Boş durum

## 8. DoD
- Randevu alınır, admin görür
- Aynı saate ikinci reddedilir
- 375px'te kullanılabilir
- Geçmiş tarih seçilemez
