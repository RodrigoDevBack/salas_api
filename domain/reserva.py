from datetime import datetime
from enum import Enum


class Status(Enum):
    ACTIVE = "active"
    CANCELED = "canceled"
    FINISHED = "finished"


class Reserva:
    def __init__(
        self,
        id: int,
        usuario_id: int,
        sala_id: int,
        data: str,
        hora_inicio: str,
        hora_fim: str,
        status: str = "active"
    ):
        self.id = id
        self.usuario_id = usuario_id
        self.sala_id = sala_id
        self.data = data
        self.hora_inicio = hora_inicio
        self.hora_fim = hora_fim
        self.status = status

    def cancelar(self):
        if self.status == "canceled":
            raise ValueError("A reserva já foi cancelada")
        if self.status == "finished":
            raise ValueError("Não é possível cancelar uma reserva finalizada")
        self.status = "canceled"

    def finalizar(self, hora_atual: str):
        if self.status == "canceled":
            raise ValueError("Não é possível finalizar uma reserva cancelada")
        if self.status == "finished":
            raise ValueError("A reserva já foi finalizada")
        
        hora_fim_obj = datetime.strptime(self.hora_fim, "%H:%M")
        hora_atual_obj = datetime.strptime(hora_atual, "%H:%M")
        
        if hora_atual_obj <= hora_fim_obj:
            raise ValueError("Não é possível finalizar antes do horário de término")
        
        self.status = "finished"

    def duracao_em_horas(self) -> float:
        hora_inicio_obj = datetime.strptime(str(self.hora_inicio), "%H:%M")
        hora_fim_obj = datetime.strptime(str(self.hora_fim), "%H:%M")
        diferenca = hora_fim_obj - hora_inicio_obj
        return diferenca.total_seconds() / 3600

    def conflita_com(self, outra_reserva) -> bool:
        if str(self.data) != str(outra_reserva.data):
            return False
        
        hora_inicio_obj = datetime.strptime(str(self.hora_inicio), "%H:%M")
        hora_fim_obj = datetime.strptime(str(self.hora_fim), "%H:%M")
        
        outra_inicio_obj = datetime.strptime(str(outra_reserva.hora_inicio), "%H:%M")
        outra_fim_obj = datetime.strptime(str(outra_reserva.hora_fim), "%H:%M")
        
        return hora_inicio_obj < outra_fim_obj and hora_fim_obj > outra_inicio_obj
