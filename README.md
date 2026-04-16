# API de Reserva de Salas de Estudo

Uma API REST para gerenciamento de reservas de salas de estudo em grupos, desenvolvida com FastAPI seguindo a arquitetura em camadas.

## 📋 Funcionalidades

- ✅ Cadastro de usuários com validação de email duplicado
- ✅ Cadastro de salas com validação de capacidade
- ✅ Criação de reservas com validações completas
- ✅ Verificação de conflitos de horário (por sala e por usuário)
- ✅ Limite de duração máxima por reserva (2 horas)
- ✅ Limite de 2 reservas ativas por usuário por dia
- ✅ Cancelamento e finalização de reservas
- ✅ Listagem e busca de reservas

## 🚀 Instalação

```bash
# Instalar dependências
pip install -r requirements.txt

# Iniciar servidor
uvicorn main:app --reload
```

## 📚 Endpoints

### Usuários

#### Criar usuário
```
POST /usuarios
Content-Type: application/json

{
  "nome": "Ana Souza",
  "email": "ana@email.com"
}
```

#### Listar usuários
```
GET /usuarios
```

### Salas

#### Criar sala
```
POST /salas
Content-Type: application/json

{
  "nome": "Sala 101",
  "capacidade": 6,
  "bloco": "A"
}
```

#### Listar salas
```
GET /salas
```

### Reservas

#### Criar reserva
```
POST /reservas
Content-Type: application/json

{
  "usuario_id": 1,
  "sala_id": 1,
  "data": "2026-04-20",
  "hora_inicio": "14:00",
  "hora_fim": "15:30"
}
```

#### Listar todas as reservas
```
GET /reservas
```

#### Listar reservas de um usuário
```
GET /reservas/usuario/{usuario_id}
```

#### Buscar reserva específica
```
GET /reservas/{reserva_id}
```

#### Cancelar reserva
```
PUT /reservas/{reserva_id}/cancelar
```

#### Finalizar reserva
```
PUT /reservas/{reserva_id}/finalizar?hora_atual=16:30
```

## 📋 Regras de Negócio

### Usuários
- Nome e email são obrigatórios
- Email deve ser único (não permitir duplicatas)

### Salas
- Nome da sala é obrigatório
- Capacidade deve ser maior que zero

### Reservas
- ❌ Não pode reservar para horário passado
- ❌ Hora final deve ser maior que hora inicial
- ❌ Duração máxima: 2 horas
- ❌ Mesma sala não pode ter reservas sobrepostas na mesma data
- ❌ Mesmo usuário não pode ter reservas sobrepostas na mesma data
- ❌ Máximo 2 reservas ativas por usuário por dia

### Cancelamento
- ❌ Apenas reservas com status `active` podem ser canceladas
- ❌ Não é possível cancelar reserva já cancelada
- ❌ Não é possível cancelar reserva finalizada

### Finalização
- ❌ Apenas reservas ativas podem ser finalizadas
- ❌ Só pode finalizar após o horário de término

## 📊 Status de Reserva

- `active` - Reserva ativa
- `canceled` - Reserva cancelada
- `finished` - Reserva finalizada

## 🏗️ Arquitetura

```
salas_api/
├── domain/              # Entidades do negócio
│   ├── usuario.py
│   ├── sala.py
│   └── reserva.py
├── schemas/             # Schemas Pydantic (validação)
│   ├── usuario.py
│   ├── sala.py
│   └── reserva.py
├── repositories/        # Camada de dados
│   └── memory.py
├── services/            # Lógica de negócio
│   └── reserva_service.py
├── api/
│   └── routes/          # Endpoints
│       ├── usuarios.py
│       ├── salas.py
│       └── reservas.py
└── main.py              # App FastAPI
```

## 🧪 Testes

Execute o arquivo de testes para validar todas as funcionalidades:

```bash
python3 test_api.py
```

## 💡 Exemplos de Uso

### 1. Criar um novo usuário
```python
import requests

url = "http://localhost:8000/usuarios"
data = {
    "nome": "Ana Souza",
    "email": "ana@email.com"
}
response = requests.post(url, json=data)
print(response.json())  # {"id": 1, "nome": "Ana Souza", "email": "ana@email.com"}
```

### 2. Criar uma sala
```python
url = "http://localhost:8000/salas"
data = {
    "nome": "Sala 101",
    "capacidade": 6,
    "bloco": "A"
}
response = requests.post(url, json=data)
print(response.json())
```

### 3. Criar uma reserva
```python
url = "http://localhost:8000/reservas"
data = {
    "usuario_id": 1,
    "sala_id": 1,
    "data": "2026-04-20",
    "hora_inicio": "14:00",
    "hora_fim": "15:30"
}
response = requests.post(url, json=data)
print(response.json())
```

### 4. Cancelar uma reserva
```python
url = "http://localhost:8000/reservas/1/cancelar"
response = requests.put(url)
print(response.json())  # {"id": 1, "status": "canceled", ...}
```

## 📝 Notas Técnicas

- **Database**: Em memória (MemoryDB) - ideal para desenvolvimento e testes
- **Framework**: FastAPI para API de alta performance
- **Validação**: Pydantic para schemas e validações
- **Arquitetura**: Camadas separation (domain, service, repository)

## 🔄 Fluxo da Aplicação

1. Cliente faz requisição à rota
2. Rota recebe e valida o schema Pydantic
3. Rota chama o service apropriado
4. Service valida regras de negócio
5. Service cria/manipula entidades do domain
6. Service interage com repository para persistência
7. Response é retornada ao cliente
