.PHONY: up up-detached down down-clean restart build logs-auth logs-core logs-frontend logs-gateway logs-compras \
        shell-auth shell-core shell-gateway shell-compras migrate-auth migrate-core test-auth restart-gateway restart-compras \
        seed-compras seed-compras-reset

up:
	docker compose up --build

up-detached:
	docker compose up --build -d

down:
	docker compose down

down-clean:
	docker compose down -v

restart-auth:
	docker compose restart auth-service

restart-core:
	docker compose restart core-service

restart-frontend:
	docker compose restart frontend

restart-gateway:
	docker compose restart api-gateway

restart-compras:
	docker compose restart compras-service

logs-auth:
	docker compose logs -f auth-service

logs-core:
	docker compose logs -f core-service

logs-frontend:
	docker compose logs -f frontend

logs-gateway:
	docker compose logs -f api-gateway

logs-compras:
	docker compose logs -f compras-service

shell-auth:
	docker compose exec auth-service bash

shell-core:
	docker compose exec core-service bash

shell-gateway:
	docker compose exec api-gateway bash

shell-compras:
	docker compose exec compras-service bash

migrate-auth:
	docker compose exec auth-service alembic upgrade head

migrate-core:
	docker compose exec core-service alembic upgrade head

test-auth:
	docker compose exec auth-service pytest

seed-compras:
	docker compose exec compras-service python -m app.seeds

seed-compras-reset:
	docker compose exec db-compras psql -U compras_user -d compras_db -c \
		"TRUNCATE bonificacion_compras, detalle_compras, compras, proveedores, sucursales, productos RESTART IDENTITY CASCADE;"
	docker compose exec compras-service python -m app.seeds
