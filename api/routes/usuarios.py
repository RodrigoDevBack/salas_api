from fastapi import APIRouter, HTTPException
from schemas.usuario import UsuarioCreate, UsuarioOut
from services import reserva_service

router = APIRouter(prefix="/usuarios", tags=["Usuários"])


@router.post("", response_model=UsuarioOut)
def criar_usuario_route(data: UsuarioCreate):
    try:
        usuario = reserva_service.criar_usuario(data.nome, data.email)
        return {
            "id": usuario.id,
            "nome": usuario.nome,
            "email": usuario.email
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("", response_model=list[UsuarioOut])
def listar_usuarios_route():
    usuarios = reserva_service.listar_usuarios()
    return [
        {
            "id": u.id,
            "nome": u.nome,
            "email": u.email
        }
        for u in usuarios
    ]
