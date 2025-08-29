make up:
	docker compose up --build

make down:
	docker compose down
	docker stop snapnscrape-redis
	docker rm snapnscrape-redis
	docker stop snapnscrape-app
	docker rm snapnscrape-app