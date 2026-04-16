from datetime import datetime, date, time
from pydantic import BaseModel


class ReservaCreate(BaseModel):
    usuario_id: int
    sala_id: int
    data: date
    hora_inicio: time
    hora_fim: time


class ReservaOut(BaseModel):
    id: int
    usuario_id: int
    sala_id: int
    data: str
    hora_inicio: str
    hora_fim: str
    status: str
