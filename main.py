

from src.extract import extraer
from src.transform import transformacion
from src.load import cargar


def ejecutar_pipeline():
    data_extraer = extraer()
    data_transformada = transformacion(data_extraer)
    cargar(data_transformada)


if __name__ == "__main__":
    ejecutar_pipeline()
