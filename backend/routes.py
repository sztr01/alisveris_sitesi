from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from .models import db, Urun, Siparis, SiparisDetay
from .services import sepete_ekle, sepeti_getir, sepeti_temizle

bp = Blueprint('main', __name__)

@bp.route('/')
def urun_listesi():
    """Ana sayfa: Tüm ürünleri listeler."""
    urunler = Urun.query.all()
    sepet_icerigi = sepeti_getir()
    
    return render_template('urunler.html', urunler=urunler, sepet_adet=sum(sepet_icerigi.values()))

@bp.route('/sepete_ekle/<int:urun_id>', methods=['POST'])
def sepete_ekle_route(urun_id):
    """Ürünü sepete ekler ve ana sayfaya yönlendirir."""
    sepete_ekle(urun_id)
    flash(f"Ürün sepete eklendi!", 'success')
    return redirect(url_for('main.urun_listesi'))

@bp.route('/sepet')
def sepeti_goster():
    """Sepet sayfasını gösterir, toplam fiyatı hesaplar."""
    sepet_dict = sepeti_getir()
    sepet_detaylari = []
    toplam_fiyat = 0

    for urun_id, adet in sepet_dict.items():
        urun = Urun.query.get(int(urun_id))
        if urun:
            urun_toplami = urun.fiyat * adet
            toplam_fiyat += urun_toplami
            sepet_detaylari.append({
                'urun': urun,
                'adet': adet,
                'urun_toplami': urun_toplami
            })

    return render_template('sepet.html', sepet_detaylari=sepet_detaylari, toplam_fiyat=toplam_fiyat)

@bp.route('/sepeti_guncelle', methods=['POST'])
def sepeti_guncelle_route():
    """Sepetteki bir ürünün adedini günceller veya ürünü siler."""
    try:
        urun_id = request.form.get('urun_id')
        adet_str = request.form.get('adet')
        
        if not urun_id or not adet_str:
            flash("Eksik bilgi gönderildi.", 'error')
            return redirect(url_for('main.sepeti_goster'))

        adet = int(adet_str)
        
        sepet = session.get('sepet', {})
        urun_id_str = str(urun_id)
        
        if adet > 0:
            # Adet pozitifse, sepeti güncelle
            sepet[urun_id_str] = adet
            flash(f"Sepetiniz güncellendi.", 'success')
        else:
            # Adet 0 veya negatifse, ürünü sepetten sil
            if urun_id_str in sepet:
                del sepet[urun_id_str]
                flash(f"Ürün sepetten silindi.", 'success')
        
        session['sepet'] = sepet
        
    except ValueError:
        flash("Geçersiz adet bilgisi girildi.", 'error')
    
    return redirect(url_for('main.sepeti_goster'))


@bp.route('/odeme', methods=['POST'])
def siparis_olustur():
    """Sipariş işlemini gerçekleştirir."""
    sepet_dict = sepeti_getir()
    if not sepet_dict:
        flash("Sepetiniz boş!", 'error')
        return redirect(url_for('main.sepeti_goster'))

    toplam_fiyat = 0
    siparis_detay_listesi = []

    # Sepeti kontrol et ve stok/fiyat hesaplamasını yap
    for urun_id, adet in sepet_dict.items():
        urun = Urun.query.get(int(urun_id))
        if not urun or urun.stok < adet:
            flash(f"'{urun.ad}' ürününde yeterli stok yok veya ürün bulunamadı.", 'error')
            return redirect(url_for('main.sepeti_goster'))
            
        toplam_fiyat += urun.fiyat * adet
        siparis_detay_listesi.append((urun, adet))

    # Yeni Sipariş kaydını oluştur
    yeni_siparis = Siparis(toplam_fiyat=toplam_fiyat)
    db.session.add(yeni_siparis)
    db.session.flush()

    # Sipariş Detaylarını ve Stok Güncellemeyi yap
    for urun, adet in siparis_detay_listesi:
        detay = SiparisDetay(
            siparis_id=yeni_siparis.id,
            urun_id=urun.id,
            adet=adet,
            birim_fiyat=urun.fiyat
        )
        urun.stok -= adet
        db.session.add(detay)

    # İşlemleri onayla ve sepeti temizle
    db.session.commit()
    sepeti_temizle()

    flash(f"Siparişiniz başarıyla oluşturuldu! Sipariş No: {yeni_siparis.id}", 'success')
    return redirect(url_for('main.urun_listesi'))