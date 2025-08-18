FROM python:3.8
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir Flask==2.0.1 Werkzeug==2.0.3
EXPOSE 8888
CMD ["python", "app.py"]
