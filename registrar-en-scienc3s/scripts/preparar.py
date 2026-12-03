#!/usr/bin/env python3
"""
SCIENC3S · Preparar un trabajo para registrarlo (habilidad para Claude Science)

Corre en la computadora del investigador. NO sube nada y NO pide ni genera la
frase de cifrado. Calcula la huella SHA-256 del archivo, valida título, equipo
y ficha con las mismas reglas que la dApp y devuelve un enlace a «Registrar mi
trabajo» con todo eso en el fragmento (#preparado=…), que no viaja al servidor.

Uso:
  python3 preparar.py --archivo manuscrito.pdf --titulo "Riego deficitario en Malbec" \
     [--equipo equipo.json] [--persona "Nombre;Afiliación;ORCID;rol"]... \
     [--area agricolas] [--tipo articulo] [--idioma es] [--licencia cc-by-4.0] \
     [--disciplina "Viticultura"] [--institucion "UNCuyo"] [--resumen-archivo resumen.txt] \
     [--palabras "riego, vino"] [--anio 2026] [--doi 10.xxxx/yyy] [--procedencia registro.json] [--revision informe-revision.md] \
     [--salida paquete.json] [--sitio https://scienc3s-dapp-integracion.netlify.app]

Solo biblioteca estándar de Python 3.8+.
"""
import argparse, base64, hashlib, json, os, re, sys, unicodedata

ESQUEMA = "scienc3s.preparado.v1"
SITIO = "https://scienc3s-dapp-integracion.netlify.app"
# Fuente oficial: el enlace sólo puede llevar a estos sitios. Así, ni un
# documento con instrucciones escondidas ni una copia mal configurada pueden
# mandar al investigador a una página falsa que pida su frase.
SITIOS_OFICIALES = ("https://scienc3s-dapp-integracion.netlify.app", "https://app.scienc3s.com")
MAX_BYTES = 50 * 1024 * 1024
# Mismas claves que dapp-integracion/fuentes-publicas/ficha-datos.js y equipo.js
# (lo comprueba tests/claude-science-habilidad.test.mjs).
AREAS = ["naturales", "ingenieria", "medicas", "agricolas", "sociales", "humanidades"]
TIPOS = ["articulo", "preprint", "tesis", "informe", "datos", "libro", "ponencia", "otro"]
IDIOMAS = ["es", "en", "pt", "otro"]
LICENCIAS = ["uso-investigacion", "cc-by-nc-nd-4.0", "cc-by-nc-4.0", "cc-by-4.0", "reservados"]
ROLES = ["principal", "conceptualizacion", "curaduria", "analisis", "fondos", "investigacion", "metodologia",
         "administracion", "recursos", "software", "supervision", "validacion", "visualizacion", "redaccion", "revision"]
ORCID = re.compile(r"^\d{4}-\d{4}-\d{4}-\d{3}[\dX]$")
CONTROL = re.compile("[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F‪-‮⁦-⁩]")


class Invalido(Exception):
    pass


def texto(v, maximo, campo):
    t = CONTROL.sub("", str(v or "")).strip()
    if len(t) > maximo:
        raise Invalido(f"«{campo}» es demasiado largo (máximo {maximo} caracteres).")
    return t


def opcion(v, validas, campo):
    if not v:
        return ""
    if v not in validas:
        raise Invalido(f"«{campo}» tiene que ser una de: {', '.join(validas)}.")
    return v


def huella_archivo(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def persona(d, i):
    nombre = re.sub(r"\s+", " ", texto(d.get("nombre"), 120, f"nombre {i}"))
    afil = re.sub(r"\s+", " ", texto(d.get("afiliacion"), 160, f"afiliación {i}"))
    orcid = re.sub(r"^https?://orcid\.org/", "", texto(d.get("orcid"), 37, f"ORCID {i}"), flags=re.I).upper()
    rol = str(d.get("rol") or "").strip()
    if len(nombre) < 3:
        raise Invalido(f"Revisá el nombre de la persona {i}.")
    if orcid and not ORCID.match(orcid):
        raise Invalido(f"El ORCID de {nombre} tiene que tener la forma 0000-0000-0000-0000.")
    if rol not in ROLES:
        raise Invalido(f"El rol de {nombre} tiene que ser uno de: {', '.join(ROLES)}.")
    o = {"nombre": nombre, "rol": rol}
    if afil:
        o["afiliacion"] = afil
    if orcid:
        o["orcid"] = orcid
    return o


def armar(a):
    if not os.path.isfile(a.archivo):
        raise Invalido(f"No encuentro el archivo {a.archivo}.")
    tam = os.path.getsize(a.archivo)
    if tam == 0 or tam > MAX_BYTES:
        raise Invalido("El archivo tiene que pesar entre 1 byte y 50 MB.")
    titulo = texto(a.titulo, 200, "título")
    if len(titulo) < 3:
        raise Invalido("Falta el título.")
    equipo = []
    if a.equipo:
        with open(a.equipo, encoding="utf-8") as f:
            equipo = json.load(f)
        if not isinstance(equipo, list):
            raise Invalido("El archivo de equipo tiene que ser una lista JSON.")
    for p in a.persona or []:
        partes = [x.strip() for x in p.split(";")] + ["", "", "", ""]
        equipo.append({"nombre": partes[0], "afiliacion": partes[1], "orcid": partes[2], "rol": partes[3] or "investigacion"})
    if len(equipo) > 20:
        raise Invalido("El equipo admite hasta 20 personas.")
    equipo = [persona(d, i + 1) for i, d in enumerate(equipo)]
    if equipo and sum(1 for p in equipo if p["rol"] == "principal") != 1:
        raise Invalido("Tiene que haber exactamente un autor principal (rol «principal»).")
    resumen = ""
    if a.resumen_archivo:
        with open(a.resumen_archivo, encoding="utf-8") as f:
            resumen = f.read()
    palabras = [texto(x, 60, "palabra clave") for x in (a.palabras or "").split(",") if x.strip()][:8]
    ficha = {
        "area": opcion(a.area, AREAS, "área"), "tipo": opcion(a.tipo, TIPOS, "tipo"),
        "idioma": opcion(a.idioma, IDIOMAS, "idioma"), "licencia": opcion(a.licencia, LICENCIAS, "licencia"),
        "disciplina": texto(a.disciplina, 80, "disciplina"), "institucion": texto(a.institucion, 160, "institución"),
        "resumen": texto(resumen, 2500, "resumen"), "palabras": palabras, "doi": texto(a.doi, 200, "DOI"),
    }
    if a.anio is not None:
        if not 1900 <= a.anio <= 2100:
            raise Invalido("El año tiene que estar entre 1900 y 2100.")
        ficha["anio"] = a.anio
    ficha = {k: v for k, v in ficha.items() if v not in ("", [], None)}
    paquete = {
        "esquema": ESQUEMA, "origen": "claude-science", "titulo": titulo,
        "archivo": {"huella": huella_archivo(a.archivo), "nombre": texto(os.path.basename(a.archivo), 200, "nombre del archivo"), "bytes": tam},
    }
    if equipo:
        paquete["equipo"] = equipo
    if ficha:
        paquete["ficha"] = ficha
    if a.procedencia:
        paquete["procedencia"] = huella_archivo(a.procedencia)
    if a.revision:
        # Revisión previa: la constancia guarda la huella del informe, como
        # prueba de que la versión que se registra fue revisada antes.
        paquete["revision"] = huella_archivo(a.revision)
    return paquete


def enlace(paquete, sitio):
    crudo = json.dumps(paquete, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    b64 = base64.urlsafe_b64encode(crudo).decode("ascii").rstrip("=")
    if len(b64) > 24000:
        raise Invalido("El paquete es demasiado grande para un enlace: acortá el resumen.")
    return sitio.rstrip("/") + "/sellar.html#preparado=" + b64


def main(argv=None):
    ap = argparse.ArgumentParser(description="Prepara un trabajo para «Registrar mi trabajo» en SCIENC3S (no sube nada).")
    ap.add_argument("--archivo", required=True)
    ap.add_argument("--titulo", required=True)
    ap.add_argument("--equipo")
    ap.add_argument("--persona", action="append")
    ap.add_argument("--area"); ap.add_argument("--tipo"); ap.add_argument("--idioma"); ap.add_argument("--licencia")
    ap.add_argument("--disciplina"); ap.add_argument("--institucion"); ap.add_argument("--resumen-archivo")
    ap.add_argument("--palabras"); ap.add_argument("--anio", type=int); ap.add_argument("--doi")
    ap.add_argument("--procedencia", help="registro de procedencia de Claude Science (se guarda sólo su huella)")
    ap.add_argument("--revision", help="informe de la revisión previa (se guarda sólo su huella)")
    ap.add_argument("--salida", help="guardar también el paquete en JSON")
    ap.add_argument("--sitio", default=SITIO)
    a = ap.parse_args(argv)
    if a.sitio.rstrip("/") not in SITIOS_OFICIALES:
        print("✖ Sólo se puede preparar para el sitio oficial de SCIENC3S: " + ", ".join(SITIOS_OFICIALES), file=sys.stderr); return 2
    try:
        p = armar(a)
        url = enlace(p, a.sitio)
    except (Invalido, json.JSONDecodeError, UnicodeDecodeError) as e:
        print("✖ " + str(e), file=sys.stderr); return 1
    if a.salida:
        with open(a.salida, "w", encoding="utf-8") as f:
            json.dump(p, f, ensure_ascii=False, indent=2)
    print(json.dumps({"enlace": url, "huella_archivo": p["archivo"]["huella"], "titulo": p["titulo"],
                      "equipo": len(p.get("equipo", [])), "procedencia": p.get("procedencia"), "revision": p.get("revision")}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
