FROM python:3.9-slim
WORKDIR /app
RUN pip install flask
COPY app.py .
# Espone la porta 5000 del container
EXPOSE 5000
CMD ["python", "app.py"]