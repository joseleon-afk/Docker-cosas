import csv
from negocio import RUTA_DATOS, cargar, filtrar_sedes, resumen_cobertura


def test_cifra_control_total_por_otro_camino():
    with open(RUTA_DATOS, encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    df = cargar()
    assert len(filas) == 641
    assert len(df) == len(filas)


def test_cifra_control_municipio_por_otro_camino():
    with open(RUTA_DATOS, encoding="utf-8") as f:
        chucuri = [r for r in csv.DictReader(f) if r["MUNICIPIO"] == "SAN VICENTE DE CHUCURI"]
    filtrado = filtrar_sedes(cargar(), municipio="SAN VICENTE DE CHUCURI")
    assert len(chucuri) == 28
    assert len(filtrado) == len(chucuri)


def test_filtro_busqueda_texto():
    df = cargar()
    filtrado = filtrar_sedes(df, municipio="AGUADA", busqueda="SAN ISIDRO")
    assert len(filtrado) == 1
    assert filtrado.iloc[0]["SEDE"] == "ESCUELA RURAL SAN ISIDRO"


def test_resumen_no_supera_total():
    df = cargar()
    filtrado = filtrar_sedes(df, municipio="BARICHARA")
    stats = resumen_cobertura(filtrado)
    assert 0 < stats["sedes"] <= len(df)
    assert stats["municipios"] == 1