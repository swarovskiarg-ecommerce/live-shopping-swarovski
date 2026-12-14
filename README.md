# Live shopping Swarovski · Mercado Libre

Catálogo de los productos del live shopping en Mercado Libre: imagen (vista 1 de VTEX), SKU, MLA, precios, descuento, stock SVWEB y link a la publicación.

## Archivos
- `index.html`: el catálogo. Sirve solo, sin nada más.
- `app.py` y `requirements.txt`: para publicarlo en Streamlit Community Cloud.

## Publicar en Streamlit (acceso controlado)
1. En share.streamlit.io: Create app → este repositorio → rama `main` → archivo `app.py`.
2. En Settings → Sharing, elegir quién puede verla (por email).

## Publicar en GitHub Pages (link público)
Settings → Pages → Deploy from a branch → `main` / root. El sitio queda público aunque el repo sea privado.

## Actualizar para un nuevo live
Reemplazar `index.html` por la versión nueva (con otro listado o stock) y hacer commit. Streamlit y Pages se actualizan solos.
