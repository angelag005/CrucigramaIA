import json
import logging
import os
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from dotenv import load_dotenv

# Carga las variables desde el archivo .env si existe
load_dotenv()

RUTA_LOG = Path("logs/crucigrama.log")


def configurar_logger() -> logging.Logger:
    """Crea y devuelve un registrador (logger) para guardar eventos en archivo y consola."""
    RUTA_LOG.parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("CrucigramaIA")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        formato = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

        manejador_archivo = logging.FileHandler(RUTA_LOG, encoding="utf-8")
        manejador_archivo.setFormatter(formato)

        manejador_consola = logging.StreamHandler()
        manejador_consola.setFormatter(formato)

        logger.addHandler(manejador_archivo)
        logger.addHandler(manejador_consola)

    return logger


def registrar_evento(logger: logging.Logger, agente: str, estado: str, detalle: dict) -> None:
    """Guarda un registro estructurado en formato JSON para auditar el flujo."""
    evento = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "agente": agente,
        "estado": estado,
        "detalle": detalle,
    }
    logger.info(json.dumps(evento, ensure_ascii=False))


def normalizar_respuesta_crucigrama(texto: str) -> str:
    """
    Política de idioma español para respuestas del crucigrama:
    - Quita espacios y guiones.
    - Convierte a mayúsculas.
    - Conserva la letra Ñ/ñ y elimina tildes/diéresis en las demás letras.
    """
    limpio = texto.strip().upper().replace(" ", "").replace("-", "")
    # Protegemos temporalmente la Ñ para no perder su virgulilla al quitar tildes
    marcador_ene = "__ENE_MARCADOR__"
    limpio = limpio.replace("Ñ", marcador_ene)

    sin_tildes = "".join(
        ch for ch in unicodedata.normalize("NFD", limpio)
        if unicodedata.category(ch) != "Mn"
    )
    resultado = sin_tildes.replace(marcador_ene, "Ñ")
    return "".join(ch for ch in resultado if ch.isalpha() or ch == "Ñ")