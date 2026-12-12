# Generador de la sección Análisis

- `parte1_viejos.py` y `parte2_nuevos.py`: textos de los artículos (función `art(...)`). Los nuevos se añaden al final de `parte2_nuevos.py`.
- `parte3_render.py`: crea las páginas, el índice `analisis/`, las tarjetas de la portada y el `sitemap.xml`.
- `og.js`: crea las imágenes para compartir (`og/<slug>.jpg`) de los artículos que aún no la tengan.

Uso (desde la raíz del repositorio):

    cat _herramientas/parte1_viejos.py _herramientas/parte2_nuevos.py _herramientas/parte3_render.py > /tmp/gen.py
    python3 /tmp/gen.py analisis
    node _herramientas/og.js

Estos archivos son solo herramientas: no aparecen enlazados en la web.
