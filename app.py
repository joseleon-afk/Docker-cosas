import os
import solara
from negocio import cargar, filtrar_sedes, listar_municipios, resumen_cobertura

NOMBRE = os.environ.get("NOMBRE_APP", "Centros Digitales Santander — MinTIC")
CLAVE_ADMIN = os.environ.get("CLAVE_ADMIN", "")

NECESIDAD = (
    "**¿Para quién es?** Para rectores, docentes, padres de familia y veedores ciudadanos de Santander.  \n"
    "**¿Qué resuelve?** Permite consultar qué sedes educativas rurales de los 82 municipios no certificados "
    "cuentan con conectividad del programa Centros Digitales (MinTIC)."
)

FUENTE = (
    "**Fuente de datos abiertos:** "
    "[CENTROS DIGITALES PROYECTO MINTIC — Gobernación de Santander](https://www.datos.gov.co/d/2f4v-3fb7) · "
    "**Licencia:** Creative Commons Attribution | Share Alike 4.0 International (CC BY-SA 4.0)."
)

datos = cargar()
municipios = listar_municipios(datos)

municipio_sel = solara.reactive("Todos")
busqueda_txt = solara.reactive("")
clave = solara.reactive("")


@solara.component
def Page():
    solara.Markdown(f"# {NOMBRE}\n\n{NECESIDAD}")

    with solara.Row():
        solara.Select(label="Municipio", value=municipio_sel, values=municipios)
        solara.InputText(
            label="Buscar colegio o sede (ej. SAN ISIDRO)",
            value=busqueda_txt,
            continuous_update=True,
        )

    filtrados = filtrar_sedes(datos, municipio_sel.value, busqueda_txt.value)
    stats = resumen_cobertura(filtrados)

    solara.Markdown(
        f"**Sedes beneficiadas:** {stats['sedes']} · "
        f"**Establecimientos educativos:** {stats['establecimientos']} · "
        f"**Municipios:** {stats['municipios']}"
    )

    columnas_publicas = ["MUNICIPIO", "ESTABLECIMIENTO EDUCATIVO", "SEDE", "ZONA", "operador"]
    solara.DataFrame(filtrados[columnas_publicas], items_per_page=15)

    solara.Markdown("---")
    solara.InputText("Clave de auditoría (ver códigos DANE completos)", value=clave, password=True)
    if CLAVE_ADMIN and clave.value == CLAVE_ADMIN:
        solara.Success("Acceso de auditoría habilitado: mostrando códigos DANE oficiales.")
        solara.DataFrame(filtrados, items_per_page=15)

    solara.Markdown(f"---\n{FUENTE}")