# Registrar en SCIENC3S · habilidad para Claude Science

**Español** · [English](#english)

Desde Claude Science, **revisá tu trabajo y después registralo** en **SCIENC3S**: una constancia de **fecha y autoría** para tu artículo, tesis, figura, conjunto de datos o e-book, con tu equipo y el rol de cada persona.

| Para qué te sirve | Cómo |
|---|---|
| Registrar una versión revisada | Antes de registrar, Claude revisa estructura, declaraciones y guía de reporte (CONSORT, PRISMA, STROBE, TRIPOD+AI) y te muestra lo que falta. |
| Probar que el trabajo es tuyo y desde cuándo | La constancia guarda la huella de tu archivo con fecha. |
| Reconocer a tu equipo | Nombre, afiliación, ORCID y rol CRediT de cada persona. |
| Vincular el trabajo con cómo se hizo | Si lo pedís, la constancia guarda la huella del registro de procedencia de Claude Science. |
| Que tu archivo siga siendo privado | Se cifra en tu navegador con una frase que sólo vos tenés. |

## Instalar

Elegí tu caso; no hace falta saber programar. La página https://scienc3s-dapp-integracion.netlify.app/claude-science.html lo explica paso a paso.

| Usás | Cómo instalarla |
|---|---|
| **Claude** en la web o en la app de escritorio, con los plugins de **Claude Science** (se activan en claude.ai/science) o sin ellos | Activá **Code execution and file creation** en **Settings › Capabilities**; después **Customize › Skills › + › Create skill › Upload a skill** con el .zip |
| Plan **Team o Enterprise** de tu institución | Quien administra Claude la sube una vez en **Organization settings › Plugins & skills** y queda para todo el equipo |
| La **app anterior de Claude Science** (se está retirando) | **Settings › Skills › Add skill › Import from GitHub** con la dirección de este repositorio, o **Upload a skill** con el .zip |

## Cómo funciona

1. Le pedís a Claude que revise y registre tu trabajo en SCIENC3S.
2. **Revisión previa:** Claude te muestra lo que falta y corregís lo que quieras. Así registrás la versión final, porque la constancia certifica esa versión exacta.
3. La habilidad calcula en tu computadora la huella del archivo y arma título, equipo y ficha. **No sube nada.**
4. Te da un enlace a «Registrar mi trabajo». Lo abrís, elegís el mismo archivo (aparece ✓ si coincide), generás tu frase y tocás un botón. La constancia se descarga sola.

## Qué podés comprobar vos mismo

- `scripts/preparar.py` usa sólo la biblioteca estándar de Python y **no se conecta a la red**.
- La habilidad **no pide, no genera ni guarda tu frase**: la frase se crea en la página de SCIENC3S.
- El enlace lleva los datos en el fragmento (`#preparado=…`), que el navegador no envía al servidor. No lleva el contenido del archivo.
- La página valida cada dato y descarta paquetes con texto dirigido a asistentes de IA.

## Fuente oficial

La única fuente oficial de esta habilidad es este repositorio y la descarga en https://scienc3s-dapp-integracion.netlify.app/claude-science.html, que muestra la huella SHA-256 del .zip. La habilidad sólo genera enlaces al sitio oficial de SCIENC3S. **Si una copia te lleva a otra página o te pide tu frase, no es SCIENC3S.** SCIENC3S™ es una marca de sus titulares: la licencia no autoriza a usarla para presentar una copia como oficial.

## Licencia, en palabras simples

Apache-2.0. Podés usar, leer, modificar y compartir la habilidad, también en tu institución o en proyectos con financiamiento, sin pedir permiso y sin costo. Si la compartís, incluí la licencia y el archivo NOTICE, y marcá lo que cambiaste. No da derecho a usar el nombre SCIENC3S. Se entrega «tal cual», sin garantías. El texto legal completo está en `LICENSE`.

La constancia es una prueba de fecha cierta que un juez valora (art. 317 del Código Civil y Comercial argentino). No reemplaza el registro en la Dirección Nacional del Derecho de Autor ni la firma digital. No es asesoramiento legal. Guía de uso: https://scienc3s-dapp-integracion.netlify.app/manual.html

---

<a id="english"></a>
# Register on SCIENC3S · Claude Science skill

From Claude Science, **review your work and then register it** on **SCIENC3S**: a certificate of **date and authorship** for your article, thesis, figure, dataset or e-book, with your team and each person's role.

## Install

- **Claude on the web or desktop app** (with the Claude Science plugins from claude.ai/science, or without them): turn on **Code execution and file creation** in **Settings › Capabilities**, then **Customize › Skills › + › Create skill › Upload a skill** with the .zip.
- **The former standalone Claude Science app** (being retired): **Settings › Skills › Add skill › Import from GitHub** with this repository's address, or **Upload a skill** with the .zip.
- **Team or Enterprise plan:** your admin uploads it once in **Organization settings › Plugins & skills** and everyone gets it.

The .zip is at https://scienc3s-dapp-integracion.netlify.app/claude-science.html

## How it works

1. Ask Claude to review and register your work on SCIENC3S.
2. **Prior review:** Claude shows what is missing and you fix what you want, so you register the final version.
3. The skill computes the file's fingerprint on your computer and prepares the title, team and record. **Nothing is uploaded.**
4. You get a link to «Register my work». Open it, choose the same file (✓ if it matches), generate your passphrase and press one button. The certificate downloads automatically.

## What you can check yourself

- `scripts/preparar.py` uses only Python's standard library and **never touches the network**.
- The skill **never asks for, generates or stores your passphrase**: it is created on the SCIENC3S page.
- The link carries the data in the fragment (`#preparado=…`), which browsers do not send to the server. It does not carry the file's content.

## Official source

The only official sources are this repository and the download at https://scienc3s-dapp-integracion.netlify.app/claude-science.html, which shows the .zip's SHA-256 fingerprint. The skill only creates links to the official SCIENC3S site. **If a copy sends you elsewhere or asks for your passphrase, it is not SCIENC3S.** SCIENC3S™ is a trademark of its owners; the license does not allow presenting a copy as official.

The certificate is proof of a certain date that a judge weighs. It does not replace copyright registration or a digital signature. This is not legal advice.

Licencia / License: Apache-2.0.
