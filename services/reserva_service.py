from datetime import datetime
from domain.usuario import Usuario
from domain.sala import Sala
from domain.reserva import Reserva
from repositories.memory import db


def criar_usuario(nome: str, email: str):
    if not nome or not email:
        raise ValueError("Nome e email são obrigatórios")
    
    if db.email_existe(email):
        raise ValueError("Email já cadastrado")
    
    usuario = Usuario(id=0, nome=nome, email=email)
    return db.criar_usuario(usuario)


def listar_usuarios():
    return db.listar_usuarios()


def criar_sala(nome: str, capacidade: int, bloco: str):
    if not nome:
        raise ValueError("Nome da sala é obrigatório")
    
    if capacidade <= 0:
        raise ValueError("Capacidade deve ser maior que zero")
    
    sala = Sala(id=0, nome=nome, capacidade=capacidade, bloco=bloco)
    return db.criar_sala(sala)


def listar_salas():
    return db.listar_salas()


def criar_reserva(usuario_id: int, sala_id: int, data: str, hora_inicio: str, hora_fim: str):
    if not db.usuario_existe(usuario_id):
        raise ValueError(f"Usuário com ID {usuario_id} não existe")
    
    if not db.sala_existe(sala_id):
        raise ValueError(f"Sala com ID {sala_id} não existe")
    
    hora_inicio_obj = datetime.strptime(hora_inicio, "%H:%M")
    hora_fim_obj = datetime.strptime(hora_fim, "%H:%M")
    
    if hora_fim_obj <= hora_inicio_obj:
        raise ValueError("Hora final deve ser maior que hora inicial")
    
    duracao_horas = (hora_fim_obj - hora_inicio_obj).total_seconds() / 3600
    if duracao_horas > 2:
        raise ValueError("Duração máxima de uma reserva é 2 horas")
    
    hoje = datetime.now().strftime("%Y-%m-%d")
    agora = datetime.now().strftime("%H:%M")
    
    if data < hoje or (data == hoje and hora_inicio < agora):
        raise ValueError("Não é possível reservar para horário passado")
    
    reservas_existentes = db.listar_reservas_sala(sala_id)
    reserva_temp = Reserva(0, usuario_id, sala_id, data, hora_inicio, hora_fim)
    
    for reserva in reservas_existentes:
        if reserva.status != "canceled" and reserva_temp.conflita_com(reserva):
            raise ValueError("Já existe uma reserva neste horário para esta sala")
    
    reservas_usuario = db.listar_reservas_usuario(usuario_id)
    for reserva in reservas_usuario:
        if reserva.status != "canceled" and reserva_temp.conflita_com(reserva):
            raise ValueError("Você já possui uma reserva em conflito de horário nesta data")
    
    reservas_usuario_ativas_hoje = [
        r for r in reservas_usuario
        if r.data == data and r.status == "active"
    ]
    
    if len(reservas_usuario_ativas_hoje) >= 2:
        raise ValueError("Você já possui 2 reservas ativas neste dia")
    
    reserva = Reserva(0, usuario_id, sala_id, data, hora_inicio, hora_fim, "active")
    return db.criar_reserva(reserva)


def listar_reservas():
    return db.listar_reservas()


def listar_reservas_usuario(usuario_id: int):
    if not db.usuario_existe(usuario_id):
        raise ValueError(f"Usuário com ID {usuario_id} não existe")
    return db.listar_reservas_usuario(usuario_id)


def buscar_reserva(reserva_id: int):
    reserva = db.buscar_reserva(reserva_id)
    if not reserva:
        raise ValueError(f"Reserva com ID {reserva_id} não encontrada")
    return reserva


def cancelar_reserva(reserva_id: int):
    reserva = db.buscar_reserva(reserva_id)
    if not reserva:
        raise ValueError(f"Reserva com ID {reserva_id} não encontrada")
    
    reserva.cancelar()
    db.atualizar_reserva(reserva)
    return reserva


def finalizar_reserva(reserva_id: int, hora_atual: str):
    reserva = db.buscar_reserva(reserva_id)
    if not reserva:
        raise ValueError(f"Reserva com ID {reserva_id} não encontrada")
    
    reserva.finalizar(hora_atual)
    db.atualizar_reserva(reserva)
    return reserva
