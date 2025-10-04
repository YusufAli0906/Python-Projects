"""
Canada Weather Scraper

A class-based weather data scraper for Government of Canada Weather Service.
This module provides a CanadaWeatherScraper class that scrapes current weather
conditions from weather.gc.ca and saves them to both console output and a text file

Features:
- Fetches weather data automatically upon initialization
- Extracts four main categories of weather information:
    - Location and observation time
    - Sky conditions and pressure
    - Temperature data (temp, dew point, humidity)
    - Wind and visibility data
- Provides both console display and file output
- Handles various HTMl structure edge cases

Class Methods:
    __init__(url) - Intializes with URL, automatically fetches data
    fetch_data() - Performs HTTP request and HTML parsing
    extract_weather_information() - Processes HTML elements into dictionaries
    print_results() - Displays formatted results to console and saves to file
    save_information() - Saves weather data to 'forecast.txt'
"""

from bs4 import BeautifulSoup
import requests 


class CanadaWeatherScraper():
     
    def __init__(self, url):
        self.url = url
        self.fetch_data() # Run the fetch_data() method

    def fetch_data(self):
        # Make a Request object, takes a string URL to download
        req = requests.get(self.url)
        req.raise_for_status()
        
        self.html_text = req.text
        
        

        # Create a BeautifulSoup object
        self.soup = BeautifulSoup(self.html_text, 'lxml')

        # Find the element that contains all of the weather information
        self.content = self.soup.find('div', class_='col-sm-10 text-center currcond-height hidden-print')
        
        self.weather_location_dl = self.content.find('dl', 'dl-horizontal mrgn-tp-sm mrgn-bttm-0 brdr-bttm wxo-conds-tmp')
        self.weather_condition_dl = self.content.find('dl', 'dl-horizontal wxo-conds-col1')
        self.weather_temp_dl = self.content.find('dl', 'dl-horizontal wxo-conds-col2')
        self.weather_wind_dl = self.content.find('dl', 'dl-horizontal wxo-conds-col3')
        
        self.last_updated = self.soup.find('time', 'ga-last-updated-button').text
        
        self.location_dt_elements = self.weather_location_dl.find_all('dt')
        self.condition_dt_elements = self.weather_condition_dl.find_all('dt')
        self.temperature_dt_elements = self.weather_temp_dl.find_all('dt')
        self.wind_dt_elements = self.weather_wind_dl.find_all('dt')

    
    # === DATA PROCESSING === 
    def extract_weather_information(self, dt_elements):
        """
        Extracts weather data from description term (<dt>) elements

        Args:
            dt_elements: BeautifulSoup ResultSet of <dt> elements
            containing weather metric labels

        Returns:
            dict: Dictionary where keys are weather metric names and values are
            the corresponding measurements
        """
        result_dict = {}
        for dt in dt_elements:
            dd = dt.find_next_sibling('dd')

            result_dict.setdefault(dt.text, 0)

            # Check if <dd> element contains a <span> element
            if dd.find('span'):
                # Get the value inside the <span> element
                value = dd.find('span').text
            else:
                # Get the value inside the <dd> element, direct text content
                value = dd.get_text().strip()


            if dd.find('time'):
                value = dd.get_text().strip()

            # Set the value of the key to the value retrieved from the <dd> element
            result_dict[dt.text] = value

        return result_dict # Return a dictionary as a value

    # === PRINTING RESULTS === 
    def print_dictionary(self, title, dictionary):
        print(f"\n---{title}---")
        for k, v in dictionary.items():
            print(f"{k} {v}")
    
    # === FILE WRITING ===        
    def save_information(self):
        # Store all weather dictionaries in a main dictionary
        # The keys being the title of each weather dictionary
        dictionary = {'Location/Time': self.location_dict, 'Sky Conditions': self.condition_dict,
                      'Thermal Data': self.temperature_dict, 'Wind/Visibility': self.wind_dict}
        # Temporarily open a text file
        with open('forecast.txt', 'w') as file:
            # Loop through the main dictionary
            for title, dict in dictionary.items():
                #print(f'---{title}---')
                file.write(f'---{title}---\n')
                # Loop through the value (dictionary) of the main dictionary
                for k, v in dict.items():
                    file.write(f'{k} {v}\n')
                    #print(f'{k} {v}')
                file.write('\n')


    def print_results(self):     
        self.location_dict = self.extract_weather_information(self.location_dt_elements)
        self.temperature_dict = self.extract_weather_information(self.temperature_dt_elements)
        self.condition_dict = self.extract_weather_information(self.condition_dt_elements)
        self.wind_dict = self.extract_weather_information(self.wind_dt_elements)

        self.print_dictionary('Location/Time', self.location_dict)
        self.print_dictionary('Sky Conditions', self.condition_dict)
        self.print_dictionary('Thermal Data', self.temperature_dict)
        self.print_dictionary('Wind/Visiblity', self.wind_dict)

        print('\n')
        print(f'Last updated: {self.last_updated}')

        self.save_information()
    
    
url = 'https://weather.gc.ca/en/location/index.html?coords=43.688,-79.761'

weather = CanadaWeatherScraper(url)
weather.print_results()