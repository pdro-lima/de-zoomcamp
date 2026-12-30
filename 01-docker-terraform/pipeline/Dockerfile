FROM python:3.13.18-slim 

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

WORKDIR /app

ENV PATH="/app/.venv/bin:$PATH"

COPY .python-version pyproject.toml uv.lock ./
## --locked assegura igualdade com pyproject.toml
RUN uv sync --locked --no-dev
# copiamos em cláusulas separadas a infra e depois o script pra evitar carregamento redundante da infra toda vez que alteramos o pipeline
COPY pg_ingest.py pg_ingest.py
# comando fixo. toda vez que iniciarmos o container com docker run o comando vai ser inicializado e é possível passar argumento apenas pro pipeline.py. CMD trocaria o comando todo pelo argumento.
ENTRYPOINT [ "python", "pg_ingest.py" ]
