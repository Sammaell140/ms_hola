FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY main.py /app/main.py
RUN chgrp -R 0 /app && chmod -R g=u /app

EXPOSE 8000
USER 1001
CMD ["python", "/app/main.py"]