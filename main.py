from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Manga bilgisi modeli
class Manga(BaseModel):
    id: int
    name: str
    type: str
    rating: float

# Manga listesi
mangas = []

# Listele
@app.get("/mangas")
def listele():
    return mangas

# Ekle
@app.post("/mangas")
def ekle(manga: Manga):
    mangas.append(manga)
    return manga

# Sil
@app.delete("/mangas/{mid}")
def sil(mid: int):
    for m in mangas:
        if m.id == mid:
            mangas.remove(m)
            return {"sonuc": "Silindi"}
    return {"sonuc": "Bulunamadı"}

# Güncelle
@app.put("/mangas/{mid}")
def guncelle(mid: int, yeni: Manga):
    for i in range(len(mangas)):
        if mangas[i].id == mid:
            mangas[i] = yeni
            return yeni
    return {"sonuc": "Bulunamadı"}

