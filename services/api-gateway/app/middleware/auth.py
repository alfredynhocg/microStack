import re

import httpx
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from app.core.config import settings

PUBLIC_ROUTES = {
    ("GET", "/health"),
    ("POST", "/auth/api/v1/auth/token"),
    ("POST", "/auth/api/v1/users/"),
}


def _requires_auth(method: str, path: str) -> bool:
    if method == "OPTIONS":
        return False
    if (method, path) in PUBLIC_ROUTES:
        return False
    return (
        path.startswith("/auth/")
        or path.startswith("/core/")
        or path.startswith("/compras/")
    )


def _extract_bearer_token(authorization: str | None) -> str | None:
    if not authorization:
        return None
    match = re.match(r"^Bearer\s+(.+)$", authorization, re.IGNORECASE)
    return match.group(1) if match else None


class AuthGatewayMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        path = request.url.path
        method = request.method

        if not _requires_auth(method, path):
            return await call_next(request)

        token = _extract_bearer_token(request.headers.get("authorization"))
        if not token:
            return JSONResponse(
                status_code=401,
                content={"detail": "Token de acceso requerido"},
                headers={"WWW-Authenticate": "Bearer"},
            )

        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(
                    f"{settings.auth_service_url}/api/v1/users/me",
                    headers={"Authorization": f"Bearer {token}"},
                    timeout=5.0,
                )
            except httpx.RequestError:
                return JSONResponse(
                    status_code=503,
                    content={"detail": "Auth service no disponible"},
                )

        if response.status_code != 200:
            return JSONResponse(
                status_code=401,
                content={"detail": "Token inválido o expirado"},
                headers={"WWW-Authenticate": "Bearer"},
            )

        request.state.user = response.json()

        return await call_next(request)
