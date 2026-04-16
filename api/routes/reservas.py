from fastapi import APIRouter, HTTPException, Query
from schemas.reserva import ReservaCreate, ReservaOut
from services import reserva_service

router = APIRouter(prefix="/reservas", tags=["Reservas"])


@router.post("", response_model=ReservaOut)
def criar_reserva_route(data: ReservaCreate):
    try:
        reserva = reserva_service.criar_reserva(
            data.usuario_id,
            data.sala_id,
            data.data.isoformat(),
            data.hora_inicio.strftime("%H:%M"),
            data.hora_fim.strftime("%H:%M")
        )
        return {
            "id": reserva.id,
            "usuario_id": reserva.usuario_id,
            "sala_id": reserva.sala_id,
            "data": reserva.data,
            "hora_inicio": reserva.hora_inicio,
            "hora_fim": reserva.hora_fim,
            "status": reserva.status
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("", response_model=list[ReservaOut])
def listar_reservas_route():
    reservas = reserva_service.listar_reservas()
    return [
        {
            "id": r.id,
            "usuario_id": r.usuario_id,
            "sala_id": r.sala_id,
            "data": r.data,
            "hora_inicio": r.hora_inicio,
            "hora_fim": r.hora_fim,
            "status": r.status
        }
        for r in reservas
    ]


@router.get("/usuario/{usuario_id}", response_model=list[ReservaOut])
def listar_reservas_usuario_route(usuario_id: int):
    try:
        reservas = reserva_service.listar_reservas_usuario(usuario_id)
        return [
            {
                "id": r.id,
                "usuario_id": r.usuario_id,
                "sala_id": r.sala_id,
                "data": r.data,
                "hora_inicio": r.hora_inicio,
                "hora_fim": r.hora_fim,
                "status": r.status
            }
            for r in reservas
        ]
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/{reserva_id}", response_model=ReservaOut)
def buscar_reserva_route(reserva_id: int):
    try:
        reserva = reserva_service.buscar_reserva(reserva_id)
        return {
            "id": reserva.id,
            "usuario_id": reserva.usuario_id,
            "sala_id": reserva.sala_id,
            "data": reserva.data,
            "hora_inicio": reserva.hora_inicio,
            "hora_fim": reserva.hora_fim,
            "status": reserva.status
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/{reserva_id}/cancelar", response_model=ReservaOut)
def cancelar_reserva_route(reserva_id: int):
    try:
        reserva = reserva_service.cancelar_reserva(reserva_id)
        return {
            "id": reserva.id,
            "usuario_id": reserva.usuario_id,
            "sala_id": reserva.sala_id,
            "data": reserva.data,
            "hora_inicio": reserva.hora_inicio,
            "hora_fim": reserva.hora_fim,
            "status": reserva.status
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/{reserva_id}/finalizar", response_model=ReservaOut)
def finalizar_reserva_route(reserva_id: int, hora_atual: str = Query(...)):
    try:
        reserva = reserva_service.finalizar_reserva(reserva_id, hora_atual)
        return {
            "id": reserva.id,
            "usuario_id": reserva.usuario_id,
            "sala_id": reserva.sala_id,
            "data": reserva.data,
            "hora_inicio": reserva.hora_inicio,
            "hora_fim": reserva.hora_fim,
            "status": reserva.status
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))