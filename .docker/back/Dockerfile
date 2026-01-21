FROM python:3.11.5-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV WORK_DIR="/application/src"
ENV USER=petcare
ENV GROUP=petcare

EXPOSE 8000

WORKDIR ${WORK_DIR}

RUN addgroup --system ${GROUP} &&\
    adduser --system --home ${WORK_DIR}/../user --ingroup ${GROUP} ${USER} --shell /bin/bash &&\
    chown -R ${USER}:${GROUP} ${WORK_DIR}/..

RUN pip install --no-cache-dir poetry &&\
    poetry config virtualenvs.create false
COPY poetry.lock pyproject.toml .
RUN poetry install --no-interaction --no-ansi --without dev

COPY . ${WORK_DIR}
RUN chown -R ${USER}:${GROUP} ${WORK_DIR}
#USER ${USER}

ENTRYPOINT ["/application/src/docker-entrypoint.sh"]
