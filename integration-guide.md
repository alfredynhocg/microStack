# Guía de Integración de Microservicios — Microstack

Este documento es para los desarrolladores que quieran integrar su microservicio a la arquitectura centralizada del proyecto. Léelo completo antes de empezar a desarrollar.

---

## Contexto general

El proyecto usa una arquitectura de microservicios donde cada módulo es independiente: tiene su propio repositorio, su propio servidor y su propia base de datos. Un servicio central de autenticación (`auth-service`) emite tokens JWT que todos los demás servicios deben validar.

```
                        ┌─────────────────────┐
                        │     auth-service     │
                        │  (gestiona usuarios  │
                        │      y tokens JWT)   │
                        └──────────┬──────────┘
                                   │  valida tokens
              ┌────────────────────┼────────────────────┐
              ▼                    ▼                    ▼
     ┌────────────────┐  ┌────────────────┐  ┌────────────────┐
     │ core-service   │  │ tu-servicio    │  │ servicio-X     │
     │ (items/negocio)│  │ (tu módulo)    │  │ (otro módulo)  │
     └────────────────┘  └────────────────┘  └────────────────┘
```

La comunicación entre servicios se hace **siempre por HTTP**. Ningún servicio comparte código, base de datos ni secretos con otro.

---

## Requisitos obligatorios

Tu microservicio DEBE cumplir los siguientes puntos para poder integrarse.

### 1. Validar el token JWT

Cuando un endpoint tuyo requiera que el usuario esté autenticado, debes validar el token preguntándole al `auth-service`. No recibirás la clave secreta (SECRET_KEY) — la validación se hace por HTTP.

**Cómo hacerlo:**

El frontend enviará el token en el header de cada request:

```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

Tu servicio toma ese token y llama al `auth-service`:

```
GET http://auth-service:8000/api/v1/users/me
Authorization: Bearer <el mismo token que recibiste>
```

Si el `auth-service` responde `200 OK`, el token es válido y recibirás los datos del usuario. Si responde `401`, el token es inválido o expiró — debes rechazar la request del cliente con `401`.

**Ejemplo en FastAPI (copia y adapta):**

```python
import httpx
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

AUTH_SERVICE_URL = "http://auth-service:8000"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{AUTH_SERVICE_URL}/api/v1/auth/token")

async def get_current_user(token: str = Depends(oauth2_scheme)) -> dict:
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(
                f"{AUTH_SERVICE_URL}/api/v1/users/me",
                headers={"Authorization": f"Bearer {token}"},
                timeout=5.0,
            )
        except httpx.RequestError:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Auth service no disponible",
            )

    if response.status_code != 200:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return response.json()
```

Luego usas ese `get_current_user` como dependencia en tus endpoints:

```python
@router.get("/mis-recursos")
async def listar(current_user: dict = Depends(get_current_user)):
    user_id = current_user["id"]
    # tu lógica aquí
```

**Ejemplo en Node.js/Express:**

```javascript
const axios = require('axios')

async function authenticate(req, res, next) {
  const authHeader = req.headers['authorization']
  if (!authHeader) return res.status(401).json({ detail: 'Token requerido' })

  try {
    const response = await axios.get('http://auth-service:8000/api/v1/users/me', {
      headers: { Authorization: authHeader },
      timeout: 5000,
    })
    req.currentUser = response.data
    next()
  } catch (err) {
    if (err.response?.status === 401) {
      return res.status(401).json({ detail: 'Token inválido o expirado' })
    }
    return res.status(503).json({ detail: 'Auth service no disponible' })
  }
}

// uso:
app.get('/mis-recursos', authenticate, (req, res) => {
  const userId = req.currentUser.id
  // tu lógica aquí
})
```

---

### 2. Datos del usuario autenticado

Cuando el token es válido, el `auth-service` devuelve este objeto JSON:

```json
{
  "id": 1,
  "email": "usuario@ejemplo.com",
  "full_name": "Juan Pérez",
  "is_active": true,
  "is_superuser": false,
  "created_at": "2024-01-15T10:30:00Z"
}
```

Usa `id` para asociar recursos a usuarios en tu propia base de datos. **No almacenes email ni otros datos del usuario en tu DB** — siempre consulta al `auth-service` si los necesitas. Solo guarda el `user_id` como referencia.

---

### 3. Endpoint de health check

Tu servicio debe tener este endpoint sin autenticación:

```
GET /health
```

Respuesta esperada:

```json
{
  "status": "ok",
  "service": "nombre-de-tu-servicio"
}
```

Esto es necesario para que Docker Compose sepa que tu servicio está listo antes de conectarlo con los demás.

---

### 4. Prefijo de rutas

Todos tus endpoints deben estar bajo `/api/v1/`:

```
✅ /api/v1/ventas/
✅ /api/v1/productos/
✅ /api/v1/reportes/

❌ /ventas/
❌ /v1/ventas/
❌ /api/ventas/
```

---

### 5. CORS

Tu servicio debe permitir requests desde el frontend. Configura CORS aceptando estos orígenes:

```
http://localhost
http://localhost:80
http://localhost:5173
```

**FastAPI:**

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost",
        "http://localhost:80",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Express:**

```javascript
const cors = require('cors')

app.use(cors({
  origin: ['http://localhost', 'http://localhost:80', 'http://localhost:5173'],
  credentials: true,
}))
```

---

### 6. Base de datos propia

Cada microservicio tiene su propia base de datos. **Nunca te conectes a la base de datos de otro servicio.** Si necesitas datos de otro servicio, llama a su API HTTP.

Tu base de datos se configura en el `docker-compose.yml` central. Cuando entregues tu servicio, provee los valores de conexión que necesitas (nombre de DB, usuario, contraseña).

---

### 7. Variables de entorno

Tu servicio no debe tener URLs, contraseñas ni configuraciones hardcodeadas en el código. Todo debe venir de variables de entorno.

Variables mínimas que tu `.env` debe tener:

```bash
DATABASE_URL=postgresql+asyncpg://usuario:password@db-tuservicio/tu_db
AUTH_SERVICE_URL=http://auth-service:8000
```

Puedes agregar las que necesites para tu lógica de negocio.

---

### 8. Dockerfile

Tu servicio debe tener un `Dockerfile` que construya y corra la aplicación. El responsable del hub lo incluirá en el `docker-compose.yml` central.

**Ejemplo mínimo para FastAPI:**

```dockerfile
FROM python:3.12-slim AS builder
WORKDIR /app
RUN pip install uv
COPY pyproject.toml .
RUN uv venv /opt/venv && \
    . /opt/venv/bin/activate && \
    uv pip install -e .

FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /opt/venv /opt/venv
COPY . .
ENV PATH="/opt/venv/bin:$PATH"
ENV PYTHONPATH=/app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
```

**Ejemplo mínimo para Node.js:**

```dockerfile
FROM node:22-alpine
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm install
COPY . .
EXPOSE 3000
CMD ["node", "src/index.js"]
```

---

## Cómo se integra tu servicio al hub

Una vez que tu servicio cumple los requisitos, el responsable del hub (`docker-compose.yml`) agrega una entrada como esta:

```yaml
tu-servicio:
  build:
    context: ./services/tu-servicio
    dockerfile: Dockerfile
  container_name: tu-servicio
  restart: unless-stopped
  env_file:
    - ./services/tu-servicio/.env
  environment:
    DATABASE_URL: postgresql+asyncpg://tu_user:tu_pass@db-tuservicio/tu_db
    AUTH_SERVICE_URL: http://auth-service:8000
  ports:
    - "8003:8000"
  depends_on:
    db-tuservicio:
      condition: service_healthy
    auth-service:
      condition: service_started
```

Y su base de datos:

```yaml
db-tuservicio:
  image: postgres:16-alpine
  container_name: db-tuservicio
  environment:
    POSTGRES_DB: tu_db
    POSTGRES_USER: tu_user
    POSTGRES_PASSWORD: tu_pass
  volumes:
    - pgdata_tuservicio:/var/lib/postgresql/data
  ports:
    - "5434:5432"
  healthcheck:
    test: ["CMD-SHELL", "pg_isready -U tu_user -d tu_db"]
    interval: 5s
    timeout: 5s
    retries: 5
```

---

## Comunicación entre microservicios

Si tu servicio necesita datos de otro servicio (no solo del `auth-service`), la comunicación es siempre por HTTP usando el nombre del contenedor como hostname.

Dentro de la red Docker, los servicios se llaman entre sí por su nombre:

| Servicio | URL interna |
| --- | --- |
| auth-service | `http://auth-service:8000` |
| core-service | `http://core-service:8000` |
| tu-servicio | `http://tu-servicio:8000` |

Ejemplo: si tu servicio de RRHH necesita verificar items del `core-service`:

```python
async with httpx.AsyncClient() as client:
    response = await client.get(
        "http://core-service:8000/api/v1/items/",
        headers={"Authorization": f"Bearer {token}"},
    )
```

**Regla importante:** si el otro servicio requiere autenticación, pasa el mismo token JWT que recibiste del cliente. No generes tokens nuevos.

---

## Puertos disponibles

Para evitar conflictos, usa el siguiente rango de puertos. Coordina con el responsable del hub antes de elegir:

| Rango | Uso |
| --- | --- |
| `8001` | auth-service (reservado) |
| `8002` | core-service (reservado) |
| `8003 – 8020` | disponibles para nuevos microservicios |
| `5432` | db-auth (reservado) |
| `5433` | db-core (reservado) |
| `5434 – 5450` | disponibles para nuevas bases de datos |

---

## Checklist antes de entregar tu servicio

Antes de pedir que integren tu servicio al hub, verifica que cumples todo:

- [ ] El servicio corre con `docker build` sin errores
- [ ] Tiene `GET /health` que responde `{"status": "ok", "service": "..."}`
- [ ] Todos los endpoints protegidos validan el JWT llamando a `auth-service`
- [ ] Todos los endpoints están bajo `/api/v1/`
- [ ] CORS configurado para los tres orígenes del frontend
- [ ] No tiene URLs ni contraseñas hardcodeadas en el código
- [ ] Tiene un `.env.example` con las variables que necesita (sin valores reales)
- [ ] Tiene un `Dockerfile` funcional
- [ ] Su base de datos solo es accedida por su propio servicio
- [ ] Documentación básica de sus endpoints (Swagger automático o Postman collection)

---

## Referencia rápida — Endpoints del auth-service

Tu servicio puede usar estos endpoints del `auth-service` en cualquier momento:

| Método | Endpoint | Descripción | Auth requerida |
| --- | --- | --- | --- |
| POST | `/api/v1/auth/token` | Login — devuelve JWT | No |
| POST | `/api/v1/users/` | Registrar usuario | No |
| GET | `/api/v1/users/me` | Datos del usuario autenticado | Sí |
| GET | `/health` | Estado del servicio | No |

**URL base en producción (Docker):** `http://auth-service:8000`

**URL base en desarrollo local:** `http://localhost:8001`

---

## Preguntas frecuentes

**¿Puedo usar otro lenguaje que no sea Python?**
Sí. Node.js, Go, Java, PHP — cualquiera que pueda hacer requests HTTP y exponer una API REST. Los ejemplos de esta guía son en FastAPI y Express, pero el contrato es el mismo.

**¿Qué pasa si el auth-service está caído?**
Tu servicio debe devolver `503 Service Unavailable` cuando no pueda contactar al `auth-service`. No dejes pasar requests sin validar.

**¿Puedo tener más de una base de datos?**
Sí, si tu módulo lo requiere. Coordina los puertos con el responsable del hub.

**¿Dónde guardo archivos/imágenes?**
No los guardes en el contenedor (se pierden al reiniciar). Usa un volumen Docker o un servicio de almacenamiento externo. Coordina con el responsable del hub.

**¿Cómo pruebo mi servicio antes de integrarlo?**
Levanta solo el `auth-service` y tu servicio con Docker Compose. Usa Postman para obtener un token del `auth-service` y úsalo para probar tus endpoints.

```bash
docker compose up auth-service db-auth tu-servicio db-tuservicio
```
