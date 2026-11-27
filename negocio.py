from pathlib import Path
import pandas as pd

RUTA_DATOS = Path(__file__).parent / "datos" / "centros_digitales.csv"


def cargar() -> pd.DataFrame:
    return pd.read_csv(RUTA_DATOS, dtype={"DANE": str})


def listar_municipios(df: pd.DataFrame) -> list[str]:
    return ["Todos"] + sorted(df["MUNICIPIO"].dropna().unique().tolist())


def filtrar_sedes(df: pd.DataFrame, municipio: str = "Todos", busqueda: str = "") -> pd.DataFrame:
    resultado = df
    if municipio and municipio != "Todos":
        resultado = resultado[resultado["MUNICIPIO"] == municipio]
    texto = busqueda.strip().upper()
    if texto:
        en_colegio = resultado["ESTABLECIMIENTO EDUCATIVO"].str.upper().str.contains(texto, na=False)
        en_sede = resultado["SEDE"].str.upper().str.contains(texto, na=False)
        resultado = resultado[en_colegio | en_sede]
    return resultado


def resumen_cobertura(df_filtrado: pd.DataFrame) -> dict[str, int]:
    return {
        "sedes": int(len(df_filtrado)),
        "establecimientos": int(df_filtrado["ESTABLECIMIENTO EDUCATIVO"].nunique()),
        "municipios": int(df_filtrado["MUNICIPIO"].nunique()),
    }