# Generador de la sección Análisis

- `parte1_viejos.py` y `parte2_nuevos.py`: textos de los artículos (función `art(...)`).
- `parte3_render.py`: crea las páginas, el índice `analisis/`, las tarjetas de la portada y el `sitemap.xml`.
- `og.js`: crea las imágenes para compartir en redes (`og/`).

Uso (desde la raíz del repositorio):

    cat _herramientas/parte1_viejos.py _herramientas/parte2_nuevos.py _herramientas/parte3_render.py > /tmp/gen.py
    python3 /tmp/gen.py "$PWD/analisis"

Estos archivos son solo herramientas: no aparecen enlazados en la web.
