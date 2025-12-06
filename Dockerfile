FROM python:3.9-slim-buster

WORKDIR /app

COPY convert_csv_to_json.py /app/convert_csv_to_json.py

RUN pip install --no-cache-dir pandas

ENTRYPOINT ["python", "convert_csv_to_json.py"]
