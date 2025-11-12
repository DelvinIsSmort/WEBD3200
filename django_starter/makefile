.PHONY: up down logs web makemigrations migrate createsuperuser test clean

up:
	@echo "🚀 Starting stack (db + pgadmin + web)..."
	docker compose up -d --build

down:
	@echo "🧹 Stopping containers..."
	docker compose down

logs:
	docker compose logs -f

web:
	docker compose exec web bash

makemigrations:
	docker compose exec web python manage.py makemigrations

migrate:
	docker compose exec web python manage.py migrate

createsuperuser:
	docker compose exec web python manage.py createsuperuser

test:
	docker compose exec web pytest -q

clean:
	@echo "🧽 Cleaning up Docker artifacts..."
	docker compose down -v --remove-orphans
	docker system prune -f