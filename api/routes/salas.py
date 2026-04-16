from fastapi import APIRouter, HTTPException
from schemas.sala import SalaCreate, SalaOut
from services import reserva_service

router = APIRouter(prefix="/salas", tags=["Salas"])


@router.post("", response_model=SalaOut)
def criar_sala_route(data: SalaCreate):
    try:
        sala = reserva_service.criar_sala(data.nome, data.capacidade, data.bloco)
        return {
            "id": sala.id,
            "nome": sala.nome,
            "capacidade": sala.capacidade,
            "bloco": sala.bloco
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("", response_model=list[SalaOut])
def listar_salas_route():
    salas = reserva_service.listar_salas()
    return [
        {
            "id": s.id,
            "nome": s.nome,
            "capacidade": s.capacidade,
            "bloco": s.bloco
        }
        for s in salas
    ]