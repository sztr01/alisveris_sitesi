import os
from flask import Flask
from .config import Config
from .models import db, Urun
from .routes import bp

# Flask uygulaması oluşturma fonksiyonu
def create_app():
    # Frontend klasöründen 'static'i ve kendi 'templates' klasörünü doğru tanımla
    app = Flask(
        __name__, 
        static_folder='../frontend/static', 
        template_folder='templates'
    ) 
    
    app.config.from_object(Config)

    # SQLAlchemy ve Rotaları Uygulamaya Bağla
    db.init_app(app)
    app.register_blueprint(bp)

    # Veritabanı ve Örnek Veri Oluşturma
    with app.app_context():
        db.create_all()
        _ornek_veri_ekle(app) 

    return app

def _ornek_veri_ekle(app):
    """Veritabanında ürün yoksa örnek ürün ekler."""
    if Urun.query.count() == 0:
        urunler_listesi = [
            # İlk ürünler
            Urun(ad='Akıllı Telefon', fiyat=12000.50, stok=10, resim_url='images/telefon.jpg'),
            Urun(ad='Kablosuz Kulaklık', fiyat=850.00, stok=25, resim_url='images/kulaklik.jpg'),
            Urun(ad='Masaüstü Bilgisayar', fiyat=25000.00, stok=5, resim_url='images/pc.jpg'),
            
            # YENİ EKLENEN TEKNOLOJİK ÜRÜNLER
            Urun(ad='Akıllı Saat X', fiyat=4200.00, stok=15, resim_url='images/akilli_saat.jpg'),
            Urun(ad='RGB Mekanik Klavye', fiyat=1500.00, stok=30, resim_url='images/klavye.jpg'),
            Urun(ad='4K Monitör 27"', fiyat=8999.00, stok=8, resim_url='images/monitor.jpg'),
        ]
        db.session.add_all(urunler_listesi)
        db.session.commit()
        app.logger.info("Örnek ürünler veritabanına eklendi.")


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)