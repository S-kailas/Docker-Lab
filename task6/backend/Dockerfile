FROM python:3.12.16-slim
WORKDIR /app

RUN groupadd -g 1001 flaskgroup && \
    useradd -u 1001 -g 1001 -m -s /bin/bash flaskuser

COPY requirements.txt .
RUN pip install -r requirements.txt --no-cache-dir 


COPY --chown=flaskuser:flaskgroup . .

USER flaskuser
CMD ["sh", "-c", "python init_db.py && gunicorn -w 3 -b 0.0.0.0:5000 app:app"]
