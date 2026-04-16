class MemoryDB:
    def __init__(self):
        self.usuarios = {}
        self.salas = {}
        self.reservas = {}
        self.next_usuario_id = 1
        self.next_sala_id = 1
        self.next_reserva_id = 1

    def criar_usuario(self, usuario):
        usuario_com_id = usuario.__class__(self.next_usuario_id, usuario.nome, usuario.email)
        self.usuarios[self.next_usuario_id] = usuario_com_id
        self.next_usuario_id += 1
        return usuario_com_id

    def listar_usuarios(self):
        return list(self.usuarios.values())

    def buscar_usuario(self, usuario_id: int):
        return self.usuarios.get(usuario_id)

    def usuario_existe(self, usuario_id: int) -> bool:
        return usuario_id in self.usuarios

    def email_existe(self, email: str) -> bool:
        return any(u.email == email for u in self.usuarios.values())

    def criar_sala(self, sala):
        sala_com_id = sala.__class__(self.next_sala_id, sala.nome, sala.capacidade, sala.bloco)
        self.salas[self.next_sala_id] = sala_com_id
        self.next_sala_id += 1
        return sala_com_id

    def listar_salas(self):
        return list(self.salas.values())

    def buscar_sala(self, sala_id: int):
        return self.salas.get(sala_id)

    def sala_existe(self, sala_id: int) -> bool:
        return sala_id in self.salas

    def criar_reserva(self, reserva):
        reserva_com_id = reserva.__class__(
            self.next_reserva_id,
            reserva.usuario_id,
            reserva.sala_id,
            reserva.data,
            reserva.hora_inicio,
            reserva.hora_fim,
            reserva.status
        )
        self.reservas[self.next_reserva_id] = reserva_com_id
        self.next_reserva_id += 1
        return reserva_com_id

    def listar_reservas(self):
        return list(self.reservas.values())

    def listar_reservas_usuario(self, usuario_id: int):
        return [r for r in self.reservas.values() if r.usuario_id == usuario_id]

    def listar_reservas_sala(self, sala_id: int):
        return [r for r in self.reservas.values() if r.sala_id == sala_id]

    def buscar_reserva(self, reserva_id: int):
        return self.reservas.get(reserva_id)

    def reserva_existe(self, reserva_id: int) -> bool:
        return reserva_id in self.reservas

    def atualizar_reserva(self, reserva):
        if reserva.id in self.reservas:
            self.reservas[reserva.id] = reserva
            return reserva
        return None


db = MemoryDB()
