# CSV to JSON Converter

This is a Python script that converts CSV files into JSON format. **The script only works with CSV files that follow the predefined schema provided in the technical test**. It parses the CSV file and formats the output according to this specific schema.

## Features:
- Handles missing values in the CSV file and outputs them as `null` in JSON.
- Supports multiple date formats and converts them into ISO 8601 format (`YYYY-MM-DDTHH:MM:SS.000Z`).
- Strips and cleans up whitespace from input values.

## Dockerized Application

This application is packaged with Docker. You can easily build and run it in a containerized environment.

### Prerequisites:
1. Docker must be installed on your machine. 
   - You can install Docker from [here](https://docs.docker.com/get-docker/).

2. A CSV file that you want to convert to JSON.

### Steps to run:

1. **Clone this repository or download the files**:
   - You should have the following files:
     - `convert_csv_to_json.py`
     - `Dockerfile`
     - `README.md`

2. **Build the Docker image**:
    Open your terminal in the directory containing the `Dockerfile` and run:

    ```bash
    docker build -t csv-to-json-converter . 
    ```
    
    This will build a Docker image named csv-to-json-converter.

3. **Run the Docker container**:
    
    After the image is built, run the container with the following command:

    ```bash 
    docker run -v /path/to/your/csv/folder:/data csv-to-json-converter /data/input.csv /data/output.json
    ```

    Replace /path/to/your/csv/folder with the full path to the directory that contains your input CSV file.

    input.csv is the name of the CSV file you want to convert.

    output.json is the name of the output JSON file that will be generated.

4. **Check the output**:

    After running the container, check the output JSON file (output.json) in the same folder.

    Example:

    For an input file input.csv with the following content:

    ```csv 2651,2018-04-09 06:41:05.123,2018-04-09 06:44:05.123,,Pieter,628216552944,Male,1980-02-06,TRUE,Jakarta,Karyawan Swasta
    199632,2019-01-11 03:41:05.000,2019-01-11 03:41:05.000,,,"628784088573",,,"",,,,
    20710,2016-08-09 01:53:20.000,2017-05-31 03:16:02.000,2016-08-09 03:01:20.000,Michael Gurning,628218662689,Male,1997-07-15,TRUE,,,
    ```

    The output file output.json will look like:

    ```json {"id":2651,"createdAt":"2018-04-09T06:41:05.000Z","updatedAt":"2018-04-09T06:44:05.000Z","confirmedAt":null,"name":"Pieter","phone":"628216552944","gender":"Male","birthday":"1980-02-06","active":true,"city":"Jakarta","occupation":"Karyawan Swasta"}
    {"id":199632,"createdAt":"2019-01-11T03:41:05.000Z","updatedAt":"2019-01-11T03:41:05.000Z","confirmedAt":null,"name":null,"phone":"628784088573","gender":null,"birthday":null,"active":null,"city":null,"occupation":null}
    {"id":20710,"createdAt":"2016-08-09T01:53:20.000Z","updatedAt":"2017-05-31T03:16:02.000Z","confirmedAt":"2016-08-09T03:01:20.000Z","name":"Michael Gurning","phone":"628218662689","gender":"Male","birthday":"1997-07-15","active":true,"city":null,"occupation":null}
    ```

### 4. **Build and Run the Docker Container**

1. **Clone/download the project** and ensure the following files are in the same directory:
   - `convert_csv_to_json.py`
   - `Dockerfile`
   - `README.md`

2. **Build the Docker image**:
    ```bash
    docker build -t csv-to-json-converter .
    ```

3. **Run the container**

    ```bash docker run --rm \
    -v "$(pwd)/data:/app/data" \
    -v "$(pwd)/output:/app/output" \
    csv-to-json-converter \
    data/member_registration.csv \
    output/output.json
    ```

    data/member_registration.csv → the input CSV file inside the container.

    output/output.json → the path where the JSON output will be saved inside the container.



License:
MIT License

---