.PHONY: up up-detached down down-clean restart build logs-auth logs-core logs-frontend \
        shell-auth shell-core migrate-auth migrate-core test-auth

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

logs-auth:
	docker compose logs -f auth-service

logs-core:
	docker compose logs -f core-service

logs-frontend:
	docker compose logs -f frontend

shell-auth:
	docker compose exec auth-service bash

shell-core:
	docker compose exec core-service bash

migrate-auth:
	docker compose exec auth-service alembic upgrade head

migrate-core:
	docker compose exec core-service alembic upgrade head

test-auth:
	docker compose exec auth-service pytest
