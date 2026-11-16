#builder
FROM python:3-alpine AS builder
WORKDIR /app

RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#runtime

FROM python:3-alpine AS runtime 
WORKDIR /app
COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY . .
CMD ["gunicorn","-w","2","-b","0.0.0.0:5000","app:app"]


