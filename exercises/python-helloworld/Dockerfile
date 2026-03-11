FROM python:3.11-slim as build
WORKDIR /app
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install -r requirements.txt
COPY . .

FROM python:3.11-slim as runtime
WORKDIR /app
COPY --from=build /app /app/
COPY --from=build /usr/local/lib/python3.11/site-packages/ /app
ENV PYTHONPATH=/app
ENTRYPOINT [ "python3", "app.py" ]