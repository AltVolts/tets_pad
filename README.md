alembic init -t async migration

alembic revision --autogenerate -m "Initial revision"

alembic revision --autogenerate -m "Initial revision"

alembic upgrade head
