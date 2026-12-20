"""Artículos del blog escritos desde el panel (/panel/editor/).

Cada artículo es un archivo contenido/blog/<slug>.md con los datos arriba
(front matter en YAML) y el texto en Markdown debajo. El editor del panel
crea y modifica estos archivos; build.py los convierte en páginas igual que
los artículos de contenido.py.

Programación: un artículo solo se publica si su fecha es hoy o anterior
(hora de Madrid) y no está marcado como borrador. La acción de GitHub
"Publicar la web" se ejecuta cada mañana, así que un artículo con fecha
futura aparece solo ese día.
"""
import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import markdown
import yaml

ROOT = Path(__file__).resolve().parent.parent
CARPETA = ROOT / "contenido" / "blog"


def hoy():
    import os
    if os.environ.get("SUXTRAI_HOY"):  # solo para probar la programación: SUXTRAI_HOY=2027-01-05
        return os.environ["SUXTRAI_HOY"]
    return datetime.datetime.now(ZoneInfo("Europe/Madrid")).date().isoformat()


def _fecha(v):
    if isinstance(v, (datetime.date, datetime.datetime)):
        return v.isoformat()[:10]
    return str(v or "")[:10]


def leer(path):
    texto = path.read_text(encoding="utf-8")
    if not texto.startswith("---"):
        raise ValueError(f"{path.name}: falta el bloque de datos entre --- al principio")
    _, cabecera, cuerpo = texto.split("---", 2)
    d = yaml.safe_load(cabecera) or {}
    slug = path.stem
    titulo = d.get("title") or d.get("h1") or slug
    a = {
        "slug": slug,
        "fecha": _fecha(d.get("fecha")),
        "title": titulo,
        "h1": d.get("h1") or titulo,
        "meta": d.get("meta") or d.get("resumen") or "",
        "resumen": d.get("resumen") or d.get("meta") or "",
        "en_resumen": [x for x in (d.get("en_resumen") or []) if x],
        "relacion": {"servicios": d.get("servicios") or [], "sectores": d.get("sectores") or []},
        "faq": [(x["pregunta"], x["respuesta"]) for x in (d.get("faq") or []) if x.get("pregunta") and x.get("respuesta")],
        "fuentes": [(x["nombre"], x["url"]) for x in (d.get("fuentes") or []) if x.get("nombre") and x.get("url")],
        "etiqueta": (d.get("etiqueta") or "BLOG").upper(),
        "borrador": bool(d.get("borrador")),
        "cuerpo": markdown.markdown(cuerpo, extensions=["tables", "sane_lists"])
                  .replace("<table>", '<div class="tablewrap"><table class="cmp">').replace("</table>", "</table></div>"),
        "origen": "panel",
    }
    if d.get("modificado"):
        a["modificado"] = _fecha(d["modificado"])
    if not a["fecha"]:
        raise ValueError(f"{path.name}: falta la fecha de publicación")
    return a


def articulos_md():
    if not CARPETA.exists():
        return []
    return [leer(p) for p in sorted(CARPETA.glob("*.md"))]


def publicable(a, dia=None):
    return not a.get("borrador") and a["fecha"] <= (dia or hoy())
