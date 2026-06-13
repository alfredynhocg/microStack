# Microstack — Arquitectura de Microservicios

Sistema base construido sobre el patrón de microservicios, con dos backends independientes en FastAPI conectados a PostgreSQL y un frontend admin en Vue.js 3 (template Tailwick).

---

## ¿Qué es este proyecto?

Una plantilla de arquitectura lista para usar y extender. Cada servicio tiene su propia responsabilidad y su propia base de datos, comunicándose entre sí a través de HTTP y JWT.

```
Browser
  │
  ▼
Frontend (Vue.js 3 + Tailwick)     → http://localhost
  │
  ├──► Auth Service (FastAPI)       → http://localhost:8001
  │         └── PostgreSQL users_db → puerto 5432
  │
  └──► Core Service (FastAPI)       → http://localhost:8002
            └── PostgreSQL core_db  → puerto 5433
```

---

## Tecnologías

### Backend

| Tecnología | Versión | Para qué sirve |
| --- | --- | --- |
| Python | 3.12 | Lenguaje base |
| FastAPI | 0.115+ | Framework web async con Swagger automático |
| SQLAlchemy | 2.x | ORM async para PostgreSQL |
| asyncpg | 0.30+ | Driver async de PostgreSQL |
| Alembic | 1.14+ | Migraciones de base de datos |
| Pydantic | v2 | Validación de datos y settings |
| python-jose | 3.x | Generación y verificación de tokens JWT |
| bcrypt | 4.x | Hashing seguro de contraseñas |
| uv | latest | Gestor de paquetes Python (más rápido que pip) |

### Frontend

| Tecnología | Versión | Para qué sirve |
| --- | --- | --- |
| Vue.js | 3.x | Framework reactivo (Composition API) |
| TypeScript | 5.x | Tipado estático |
| Vite | 7.x | Build tool y dev server |
| Vue Router | 4.x | Enrutamiento SPA con guards de autenticación |
| Pinia | 3.x | Estado global (auth store) |
| Axios | 1.x | Cliente HTTP hacia los microservicios |
| Tailwind CSS | 4.x | Estilos utilitarios |
| Tailwick | - | Template admin completo (Preline, ApexCharts, FullCalendar) |

### Infraestructura

| Tecnología | Para qué sirve |
| --- | --- |
| Docker | Contenedores independientes por servicio |
| Docker Compose | Orquestación local de todos los servicios |
| PostgreSQL 16 | Base de datos (una instancia por microservicio) |
| pgAdmin 4 | Interfaz visual para administrar PostgreSQL |
| Nginx | Sirve el frontend compilado en producción |
| Make | Comandos simplificados para administrar el proyecto |

---

## Estructura del proyecto

```
arqui/
│
├── docker-compose.yml              ← Orquesta todos los servicios
├── Makefile                        ← Comandos simplificados
├── .env.example                    ← Plantilla de variables de entorno
├── .gitignore
├── microstack.postman_collection.json ← Colección Postman lista para usar
├── readme.md
│
├── services/
│   │
│   ├── auth-service/               ← MICROSERVICIO 1: Autenticación
│   │   ├── Dockerfile
│   │   ├── pyproject.toml          ← Dependencias Python
│   │   ├── .env                    ← Variables de entorno
│   │   ├── alembic/                ← Migraciones de base de datos
│   │   │   ├── env.py
│   │   │   ├── alembic.ini
│   │   │   └── versions/
│   │   └── app/
│   │       ├── main.py             ← Entry point FastAPI
│   │       ├── core/
│   │       │   ├── config.py       ← Settings desde variables de entorno
│   │       │   ├── security.py     ← bcrypt + JWT
│   │       │   └── dependencies.py ← get_current_user (protege endpoints)
│   │       ├── db/
│   │       │   ├── base.py         ← Base declarativa SQLAlchemy
│   │       │   ├── session.py      ← Engine async + get_db
│   │       │   └── models/
│   │       │       └── user.py     ← Tabla "users"
│   │       ├── schemas/
│   │       │   └── user.py         ← UserCreate, UserResponse, Token
│   │       ├── crud/
│   │       │   └── user.py         ← create_user, authenticate_user
│   │       ├── api/v1/
│   │       │   ├── router.py
│   │       │   └── endpoints/
│   │       │       ├── auth.py     ← POST /auth/token
│   │       │       └── users.py    ← POST /users/, GET /users/me
│   │       └── tests/
│   │           ├── conftest.py     ← DB SQLite en memoria para tests
│   │           └── test_auth.py
│   │
│   └── core-service/               ← MICROSERVICIO 2: Lógica de negocio
│       ├── Dockerfile
│       ├── pyproject.toml
│       ├── .env
│       ├── alembic/
│       └── app/
│           ├── main.py
│           ├── core/
│           │   ├── config.py
│           │   └── dependencies.py ← Valida JWT consultando al auth-service
│           ├── db/
│           │   ├── base.py
│           │   ├── session.py
│           │   └── models/
│           │       └── item.py     ← Tabla "items"
│           ├── schemas/
│           │   └── item.py         ← ItemCreate, ItemUpdate, ItemResponse
│           ├── crud/
│           │   └── item.py         ← CRUD completo de items
│           └── api/v1/
│               ├── router.py
│               └── endpoints/
│                   └── items.py    ← GET/POST/PATCH/DELETE /items/
│
└── frontend/                       ← SPA Vue.js 3 (template Tailwick)
    ├── Dockerfile                  ← Build con Vite → Nginx
    ├── nginx.conf                  ← SPA routing
    ├── package.json
    ├── vite.config.ts
    ├── tsconfig.json
    ├── .env.development            ← URLs de servicios en desarrollo
    ├── .env.production             ← URLs de servicios en producción
    └── src/
        ├── main.ts                 ← Registra Vue, Pinia, Router, Preline
        ├── App.vue
        ├── types/
        │   └── api.ts              ← Interfaces: User, Item, Token...
        ├── services/
        │   ├── api.ts              ← Instancias Axios por microservicio
        │   ├── auth.service.ts     ← login(), register(), getMe()
        │   └── core.service.ts     ← getItems(), createItem()...
        ├── stores/
        │   ├── auth.ts             ← Estado de autenticación (Pinia)
        │   └── layout.ts           ← Estado del layout del template
        ├── router/
        │   └── index.ts            ← Rutas + guard global de auth
        ├── composables/
        │   └── useFetch.ts         ← Hook async reutilizable
        └── views/
            └── (auth)/
                └── basic-auth/
                    └── login/
                        └── index.vue ← Login conectado al auth-service
```

---

## Requisitos previos

- **Docker Desktop** instalado y corriendo — [Descargar](https://www.docker.com/products/docker-desktop/)
- **Git** — [Descargar](https://git-scm.com/)
- **Make** (opcional, para usar el Makefile)
  - Windows: `winget install GnuWin32.Make`
  - Mac: viene incluido
  - Linux: `sudo apt install make`

---

## Cómo levantar el proyecto

### Con Docker (recomendado)

```bash
# 1. Clonar el repositorio
git clone <url-del-repo>
cd arqui

# 2. Levantar todos los servicios
make up

# o sin Make:
docker compose up --build
```

La primera vez tarda unos minutos mientras descarga las imágenes y compila el frontend. Las siguientes veces es mucho más rápido.

### En segundo plano (sin ver logs)

```bash
make up-detached

# o sin Make:
docker compose up --build -d
```

### Detener

```bash
make down            # Detiene todo, conserva los datos de la DB

make down-clean      # Detiene todo y borra los datos de la DB
```

---

## URLs de acceso

Una vez levantado el proyecto:

| Servicio | URL | Descripción |
| --- | --- | --- |
| **Frontend** | [localhost](http://localhost) | App Vue.js 3 con template Tailwick |
| **Auth Service** | [localhost:8001/docs](http://localhost:8001/docs) | Swagger — registro y login |
| **Core Service** | [localhost:8002/docs](http://localhost:8002/docs) | Swagger — lógica de negocio |
| **pgAdmin** | [localhost:5050](http://localhost:5050) | Administrador visual de PostgreSQL |
| Auth health | [localhost:8001/health](http://localhost:8001/health) | Estado del auth-service |
| Core health | [localhost:8002/health](http://localhost:8002/health) | Estado del core-service |

---

## Cómo usar el sistema por primera vez

### Paso 1 — Crear un usuario

Usa la colección Postman incluida (`microstack.postman_collection.json`) o curl:

```bash
curl -X POST http://localhost:8001/api/v1/users/ \
  -H "Content-Type: application/json" \
  -d '{"email": "tu@email.com", "password": "password123", "full_name": "Tu Nombre"}'
```

### Paso 2 — Iniciar sesión

```bash
curl -X POST http://localhost:8001/api/v1/auth/token \
  -d "username=tu@email.com&password=password123"
```

Respuesta:

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Paso 3 — Acceder al frontend

Abre [localhost/basic-auth/login](http://localhost/basic-auth/login) e ingresa con las credenciales del paso 1. Si el login es exitoso, serás redirigido al dashboard del template Tailwick.

---

## Postman

El archivo `microstack.postman_collection.json` en la raíz del proyecto contiene todos los endpoints listos para usar.

**Cómo importarlo:**

1. Abre Postman → **Import** → selecciona el archivo
2. La colección tiene dos carpetas: **Auth Service** y **Core Service**

**Flujo recomendado:**

1. Ejecuta **Registrar usuario**
2. Ejecuta **Login** — el token JWT se guarda automáticamente en `{{token}}` gracias al script del request
3. Todos los demás endpoints ya usan `{{token}}` en el header Authorization

### Endpoints disponibles

**Auth Service (`http://localhost:8001`)**

| Método | Endpoint | Descripción |
| --- | --- | --- |
| POST | `/api/v1/users/` | Registrar usuario |
| POST | `/api/v1/auth/token` | Login — devuelve JWT |
| GET | `/api/v1/users/me` | Perfil del usuario autenticado |
| GET | `/health` | Estado del servicio |

**Core Service (`http://localhost:8002`)** — todos requieren JWT

| Método | Endpoint | Descripción |
| --- | --- | --- |
| GET | `/api/v1/items/` | Listar mis items |
| POST | `/api/v1/items/` | Crear item |
| GET | `/api/v1/items/{id}` | Obtener item por ID |
| PATCH | `/api/v1/items/{id}` | Actualizar item |
| DELETE | `/api/v1/items/{id}` | Eliminar item |
| GET | `/health` | Estado del servicio |

---

## pgAdmin — Administrar las bases de datos

### Acceder

1. Abre [localhost:5050](http://localhost:5050)
2. Ingresa con:
   - **Email:** `admin@admin.com`
   - **Password:** `admin`

### Conectarse a las bases de datos

Dentro de pgAdmin: clic derecho en **Servers → Register → Server**

**Auth Service — base de datos de usuarios:**

| Campo | Valor |
| --- | --- |
| Name (pestaña General) | `Auth DB` |
| Host (pestaña Connection) | `db-auth` |
| Port | `5432` |
| Maintenance database | `users_db` |
| Username | `auth_user` |
| Password | `auth_pass` |

**Core Service — base de datos de negocio:**

| Campo | Valor |
| --- | --- |
| Name (pestaña General) | `Core DB` |
| Host (pestaña Connection) | `db-core` |
| Port | `5432` |
| Maintenance database | `core_db` |
| Username | `core_user` |
| Password | `core_pass` |

> Los hostnames `db-auth` y `db-core` funcionan porque pgAdmin corre dentro de la misma red Docker que las bases de datos. Desde tu máquina local usarías `localhost` con los puertos `5432` y `5433` respectivamente.

---

## Cómo funciona la autenticación

```text
1. Usuario completa el formulario de login en el frontend

2. Frontend llama a POST /api/v1/auth/token en el Auth Service
   enviando email y contraseña como form-data

3. Auth Service verifica la contraseña con bcrypt
   y devuelve un token JWT firmado con SECRET_KEY

4. Frontend guarda el token en Pinia (memoria) y localStorage
   e inyecta "Authorization: Bearer <token>" en todas las llamadas

5. Al llamar al Core Service, este consulta GET /api/v1/users/me
   al Auth Service para validar el token (no conoce la SECRET_KEY)

6. Si el token es válido, el Core Service procesa la solicitud

7. Si el token es inválido o expirado, ambos servicios devuelven 401
   y el frontend redirige automáticamente al login
```

---

## Variables de entorno

### Auth Service — `services/auth-service/.env`

```bash
DATABASE_URL=postgresql+asyncpg://auth_user:auth_pass@db-auth/users_db
SECRET_KEY=cambia-esta-clave-en-produccion
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

> Genera una clave segura con: `python -c "import secrets; print(secrets.token_hex(32))"`

### Core Service — `services/core-service/.env`

```bash
DATABASE_URL=postgresql+asyncpg://core_user:core_pass@db-core/core_db
AUTH_SERVICE_URL=http://auth-service:8000
```

### Frontend — variables de build

Las URLs de los microservicios se inyectan en tiempo de build de Vite mediante `docker-compose.yml`:

```yaml
build:
  args:
    VITE_AUTH_SERVICE_URL: http://localhost:8001
    VITE_CORE_SERVICE_URL: http://localhost:8002
```

Para desarrollo local sin Docker, usa `frontend/.env.development`:

```bash
VITE_AUTH_SERVICE_URL=http://localhost:8001
VITE_CORE_SERVICE_URL=http://localhost:8002
```

---

## Migraciones de base de datos (Alembic)

Cuando agregues o modifiques modelos ORM, crea y aplica una migración:

```bash
# Crear migración automática basada en los cambios del modelo
docker compose exec auth-service alembic revision --autogenerate -m "descripcion"

# Aplicar todas las migraciones pendientes
docker compose exec auth-service alembic upgrade head

# Ver el historial de migraciones
docker compose exec auth-service alembic history

# Revertir la última migración
docker compose exec auth-service alembic downgrade -1
```

Con Make:

```bash
make migrate-auth
make migrate-core
```

---

## Desarrollo local (sin Docker)

Útil para editar código con hot reload inmediato sin reconstruir imágenes.

**Paso 1** — Levanta solo las bases de datos

```bash
docker compose up db-auth db-core pgadmin
```

**Paso 2** — Auth Service (terminal 1)

```bash
cd services/auth-service
uv venv
uv pip install -e ".[dev]"

# Windows
.venv\Scripts\activate
# Mac/Linux
source .venv/bin/activate

uvicorn app.main:app --reload --port 8001
```

**Paso 3** — Core Service (terminal 2)

```bash
cd services/core-service
uv venv
uv pip install -e ".[dev]"
.venv\Scripts\activate   # o source .venv/bin/activate
uvicorn app.main:app --reload --port 8002
```

**Paso 4** — Frontend (terminal 3)

```bash
cd frontend
npm install
npm run dev
```

Frontend disponible en [localhost:5173](http://localhost:5173)

---

## Tests

```bash
# Con Docker
make test-auth

# En local (con entorno virtual activado)
cd services/auth-service
pytest

# Los tests usan SQLite en memoria — no necesitan PostgreSQL corriendo
```

---

## Comandos Make

```bash
# ── Levantar ──────────────────────────────────────────
make up                # Levanta todo con logs en consola
make up-detached       # Levanta todo en segundo plano

# ── Detener ───────────────────────────────────────────
make down              # Detiene todo, conserva datos
make down-clean        # Detiene todo y borra datos de DB

# ── Logs ──────────────────────────────────────────────
make logs-auth         # Logs del auth-service en tiempo real
make logs-core         # Logs del core-service en tiempo real
make logs-frontend     # Logs del frontend en tiempo real

# ── Reiniciar ─────────────────────────────────────────
make restart-auth      # Reinicia solo el auth-service
make restart-core      # Reinicia solo el core-service
make restart-frontend  # Reinicia solo el frontend

# ── Base de datos ─────────────────────────────────────
make migrate-auth      # Alembic upgrade head en auth-service
make migrate-core      # Alembic upgrade head en core-service

# ── Shell y tests ─────────────────────────────────────
make shell-auth        # Terminal dentro del contenedor auth-service
make shell-core        # Terminal dentro del contenedor core-service
make test-auth         # Corre pytest en el auth-service
```

---

## Referencia rápida Docker (sin Make)

```bash
docker compose up --build              # Levantar todo
docker compose up --build -d           # Levantar en segundo plano
docker compose down                    # Detener
docker compose down -v                 # Detener y borrar datos
docker compose logs -f auth-service    # Logs en tiempo real
docker compose restart auth-service    # Reiniciar un servicio
docker compose exec auth-service bash  # Shell en el contenedor
docker compose up --build frontend     # Rebuild solo del frontend
```
