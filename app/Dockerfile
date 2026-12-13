FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir flask redis gunicorn
COPY app.py .
CMD ["gunicorn", "-b", "0.0.0.0:8080", "-w", "2", "app:app"]