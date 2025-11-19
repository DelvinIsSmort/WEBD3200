include .env
export $(shell sed 's/=.*//' .env)

.PHONY: build up down logs shell migrate makemigrations superuser clean

build:
\tdocker compose build

up:
\tdocker compose up

down:
\tdocker compose down

logs:
\tdocker compose logs -f

shell:
\tdocker compose run --rm web bash

migrate:
\tdocker compose run --rm web python manage.py migrate

makemigrations:
\tdocker compose run --rm web python manage.py makemigrations

superuser:
\tdocker compose run --rm web python manage.py createsuperuser

clean:
\tdocker compose down -v --remove-orphans
\tdocker system prune -f