lint:
	@pre-commit run --all-files

update-isort:
	@seed-isort-config

cp:
	@rsync -avz \
 		--exclude 'tmp' \
 		--exclude '.env' \
 		--exclude '.venv' \
 		--exclude '.idea' \
 		--exclude '.DS_Store' \
 		--exclude '.git' \
 		--exclude '*.pyc' \
 		--exclude '__pycache__' \
 		--exclude 'data' \
 		--exclude 'media' \
 		--exclude 'static' \
 		--exclude 'bandit-report.html' \
 		. petcare:/opt/back/

deploy:
	@ssh petcare 'cd /opt/back ; docker compose -f .docker/compose.yml up -d --build --force-recreate -t 0'
