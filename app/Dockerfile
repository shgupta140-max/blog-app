FROM python:3.12 AS build
WORKDIR /app
COPY requirements.txt .
RUN pip install --prefix=/install -r requirements.txt
COPY . .

FROM python:3.12-slim
WORKDIR /app
COPY --from=build /install /install
COPY . .
ENV PYTHONPATH=/install/lib/python3.12/site-packages
EXPOSE 5000
CMD ["python", "app.py"]

