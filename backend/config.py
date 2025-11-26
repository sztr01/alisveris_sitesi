import os

# Ana dizin
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    # Veritabanı dosyasını 'backend/instance' klasöründe oluştur
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASE_DIR, 'instance', 'site.sqlite')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = 'cok-gizli-anahtar-ders-projesi' # Session (sepet) için gerekli