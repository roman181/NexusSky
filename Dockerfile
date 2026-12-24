FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend ./backend
ENV PYTHONPATH=/app/backend
RUN useradd --create-home --uid 10001 nexus && mkdir -p /app/data && chown -R nexus:nexus /app
USER nexus
EXPOSE 8765
CMD ["uvicorn", "nexus_sky.main:app", "--host", "0.0.0.0", "--port", "8765"]
