
# Weather ETL Pipeline

An end-to-end Weather Data ETL Pipeline built using Python, OpenWeather API, Pandas, and Microsoft SQL Server.

## Project Overview

This project extracts real-time weather data for five Egyptian cities, transforms and cleans the data using Pandas, and loads it into a SQL Server database.

## Technologies Used

- Python
- OpenWeather API
- Requests
- Pandas
- Microsoft SQL Server
- PyODBC
- SQL
- Python Logging
- Git & GitHub

## Cities Covered

- Alexandria
- Cairo
- Giza
- Tanta
- Mansoura

## Project Structure

```text
Weather-ETL-Pipeline/
├── data/
│   ├── raw/
│   └── processed/
├── logs/
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
├── .gitignore
├── requirements.txt
└── README.md
```

## ETL Workflow

1. **Extract:** Retrieve weather data using the OpenWeather API.
2. **Transform:** Clean, process, and organize data using Pandas.
3. **Load:** Store transformed data in Microsoft SQL Server.
4. **Logging:** Track pipeline execution and errors.
5. **Idempotency:** Prevent duplicate records using CityID and ObservationDateTime.

## Setup and Installation

1. Clone the repository:

```bash
git clone https://github.com/youseifsamirshabaan/Weather-ETL-Pipeline.git
```

2. Create and activate a virtual environment.

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root:

```env
OPENWEATHER_API_KEY=your_api_key
```

5. Configure your SQL Server connection in `src/load.py`.

6. Create the WeatherDB database and WeatherData table.

## Run the Pipeline

```bash
python src/main.py
```

## Author

Youseif Hegazy
