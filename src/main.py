from extract import extract_weather
from transform import transform_weather
from load import load_weather


def main():

    extract_weather()
    transform_weather()
    load_weather()

if __name__ == "__main__":
    main()