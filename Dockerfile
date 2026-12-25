FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY train.py app.py ./
ARG N_TREES=50
ARG MODEL_VERSION=v1
ENV MODEL_VERSION=$MODEL_VERSION
RUN N_TREES=$N_TREES python train.py
RUN useradd --uid 10001 appuser
USER 10001
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
