include .env
export $(shell sed 's/=.*//' .env)

.PHONY: build up down logs shell migrate makemigrations superuser clean

build:
	docker compose build

up:
	docker compose up -d

down:
	docker compose down

logs:
	docker compose logs -f

shell:
	docker compose run --rm web bash

migrate:
	docker compose run --rm web python manage.py migrate

makemigrations:
	docker compose run --rm web python manage.py makemigrations

superuser:
	docker compose run --rm web python manage.py createsuperuser

clean:
	docker compose down -v --remove-orphans
	docker system prune -f