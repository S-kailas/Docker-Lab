FROM python:3-alpine

WORKDIR app

RUN addgroup -g 1001 flaskgroup && \
    adduser -D -u 1001 -G flaskgroup flaskuser

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

     #giving flaskuser the ownership & copying the files from host to image(excluding .dockerignore)
COPY --chown=1001:1001 . .
#run as flaskuser
USER flaskuser
CMD ["gunicorn","-w","2","-b","0.0.0.0:8000","app:app"]
