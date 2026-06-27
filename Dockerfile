FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
ENV APP_HOST=0.0.0.0
CMD ["python", "app.py"]
