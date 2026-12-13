# syntax=docker/dockerfile:1

FROM python:3.15.3-slim-trixie

ARG APP_USERNAME=aws-cli
ARG APP_UID=1000
ARG APP_GROUPNAME=aws-cli
ARG APP_GID=1000
RUN groupadd -g "${APP_GID}" "${APP_GROUPNAME}" && \
    useradd -m -s /bin/bash -u "${APP_UID}" -g "${APP_GID}" -G sudo "${APP_USERNAME}"

USER "${APP_USERNAME}"

RUN --mount=type=bind,source=requirements.txt,target=/tmp/requirements.txt \
    --mount=type=cache,target="/home/${APP_USERNAME}.cache/pip",sharing=locked \
    python -m pip install -U pip \
    && python -m pip install -r /tmp/requirements.txt

WORKDIR /app
COPY create_s3_bucket.py /app/create_s3_bucket.py

CMD ["python", "create_s3_bucket.py"]
