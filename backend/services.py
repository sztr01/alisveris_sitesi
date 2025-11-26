from flask import session

# Sepet yapısı: {'urun_id': adet, ...}

def sepete_ekle(urun_id, adet=1):
    """Ürünü oturumdaki sepete ekler."""
    sepet = session.get('sepet', {})
    
    urun_id_str = str(urun_id) 

    sepet[urun_id_str] = sepet.get(urun_id_str, 0) + adet
    
    session['sepet'] = sepet

def sepeti_getir():
    """Oturumdaki sepet içeriğini döndürür."""
    return session.get('sepet', {})

def sepeti_temizle():
    """Sepeti boşaltır."""
    session['sepet'] = {}