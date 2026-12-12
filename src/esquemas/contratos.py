from typing import List, Literal, Optional
from pydantic import BaseModel, Field

# Niveles de dificultad permitidos
NivelDificultad = Literal["Básico", "Medio", "Avanzado"]
OrientacionPalabra = Literal["horizontal", "vertical"]


class SolicitudCrucigrama(BaseModel):
    """Datos que envía el usuario al Agente Coordinador para iniciar el proceso."""
    ruta_pdf: str = Field(..., description="Ruta del archivo PDF de entrada")
    ruta_mp3: str = Field(..., description="Ruta del archivo MP3 de entrada")
    cantidad_palabras: int = Field(..., ge=5, le=30, description="Cantidad de palabras solicitada")
    nivel_dificultad: NivelDificultad = Field(..., description="Nivel de dificultad del crucigrama")
    titulo: Optional[str] = Field(default=None, description="Título opcional del crucigrama")


class SalidaAgente1(BaseModel):
    """Resultado limpio del Agente 1 (PDF + MP3 consolidados y resumidos)."""
    tematica_principal: str
    resumen_tematico: str
    conceptos: List[str] = Field(default_factory=list)
    advertencias: List[str] = Field(default_factory=list)


class TerminoCrucigrama(BaseModel):
    """Un término listo para entrar al crucigrama con su pista y nivel."""
    termino: str = Field(..., min_length=2)
    definicion: str = Field(..., min_length=5)
    dificultad: NivelDificultad


class SalidaAgente2(BaseModel):
    """Resultado del Agente 2 con los términos seleccionados y definidos."""
    tematica_principal: str
    nivel_dificultad: NivelDificultad
    terminos: List[TerminoCrucigrama] = Field(default_factory=list)
    ajuste_aplicado: Optional[str] = None


class PistaUbicada(BaseModel):
    """Representa una palabra ubicada en el tablero con su número, pista y respuesta."""
    numero: int = Field(..., ge=1)
    orientacion: OrientacionPalabra
    fila: int = Field(..., ge=0)
    columna: int = Field(..., ge=0)
    pista: str
    respuesta: str


class SalidaAgente3(BaseModel):
    """Estructura final del crucigrama calculado por el Agente 3."""
    titulo: str
    filas: int = Field(..., ge=1)
    columnas: int = Field(..., ge=1)
    cuadricula_resuelta: List[List[Optional[str]]]
    pistas_horizontales: List[PistaUbicada] = Field(default_factory=list)
    pistas_verticales: List[PistaUbicada] = Field(default_factory=list)


class SalidaAgente4(BaseModel):
    """Confirmación del Agente 4 con la ruta del archivo Word generado."""
    ruta_docx: str
    total_palabras: int = Field(..., ge=0)
    mensaje: str