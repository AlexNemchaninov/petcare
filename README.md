```shell
cp .docker/back/.env.debug .docker/back/.env
# Edit .docker/back/.env

docker compose -f .docker/compose.yml up -d --build

docker compose -f .docker/compose.yml exec back bash -c "./manage.py migrate"
docker compose -f .docker/compose.yml exec back bash -c "./manage.py create_super_user"
docker compose -f .docker/compose.yml exec back bash -c "./manage.py collectstatic --noinput"

open hhtp://<host>/admin/  # login as admin:admin and change password
```