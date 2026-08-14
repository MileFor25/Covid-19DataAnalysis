import requests
from bs4 import BeautifulSoup

# Sending Http request for the html data
url = 'https://www.cdc.gov/nhsn/psc/hospital-respiratory-reporting.html'
response = requests.get(url)

# Parsing the information using BeautifulSoup

soup = BeautifulSoup(response.content, 'html.parser')
print(soup.prettify())

links = soup.find_all('div')

for link in links:
    weblinks = link.find_all('a')
    courseName = link.find('a')
    print(f'weblinks: {len(weblinks)} link: {len(weblinks)}')
    print(f'courseName: {courseName}')

