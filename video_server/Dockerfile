# Dockerfile

FROM python:3.10-slim

COPY requirements.txt requirements.txt          
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/                    

EXPOSE 5000

CMD ["python", "-m", "app.server"]