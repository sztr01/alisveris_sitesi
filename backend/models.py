from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Urun(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ad = db.Column(db.String(80), nullable=False)
    fiyat = db.Column(db.Float, nullable=False)
    stok = db.Column(db.Integer, nullable=False, default=0)
    resim_url = db.Column(db.String(255), nullable=True) 

    def __repr__(self):
        return f'<Urun {self.ad}>'

class Siparis(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    toplam_fiyat = db.Column(db.Float, nullable=False)
    olusturma_tarihi = db.Column(db.DateTime, default=datetime.utcnow)
    
    items = db.relationship('SiparisDetay', backref='siparis', lazy='dynamic')

class SiparisDetay(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    siparis_id = db.Column(db.Integer, db.ForeignKey('siparis.id'))
    urun_id = db.Column(db.Integer, db.ForeignKey('urun.id'))
    adet = db.Column(db.Integer, nullable=False)
    birim_fiyat = db.Column(db.Float, nullable=False)