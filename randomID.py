import random
import requests
from bs4 import BeautifulSoup
import time
def generate():
    result = ""
    for i in range(5):
        result += chr(random.randint(ord('A'), ord('Z')))
        result += chr(random.randint(ord('a'), ord('z')))
    return result



#res  = requests.get("https://shopee.ph/Nintendo-Switch-OLED-Console-i.54415693.13929473025?xptdk=226cfcce-47f5-46b0-8f7b-d6510aa481ea")

#print(res.text)
"""from selenium import webdriver

from selenium.webdriver.common.keys import Keys


driver = webdriver.Chrome('./chromedriver')

driver.get("https://www.python.org")
print(driver.title)
search_bar = driver.find_element_by_name("q")
search_bar.clear()
search_bar.send_keys("getting started with python")
search_bar.send_keys(Keys.RETURN)
print(driver.current_url)
driver.close()"""

""
# ...
"""
def scraper(url):

    # request the target website
    response = requests.get(url)

    # verify the response status
    if response.status_code != 200:
        return f"status failed with {response.status_code}"
    else:

        # parse the HTML content
        soup = BeautifulSoup(response.text, "html.parser")

        # empty list to collect data
        scraped_data = []
        print(soup)
        # get the product containers
        products = soup.find("div", class_="IZPeQz B67UQ0")

        # iterate through the product containers and extract the product content
      for product in products:
            name_tag = product.find(class_="product-name")
            price_tag = product.find(class_="product-price")

            data = {
                "name": name_tag.text if name_tag else "",
                "price": price_tag.text if price_tag else "",
            }

            # append the data to the empty list
            scraped_data.append(data)return products.text

# pip3 install selenium
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
service = Service()
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=service, options=options)

# URL of the web page to scrape
url = "https://shopee.ph/Nintendo-Switch-OLED-Console-i.54415693.13929473025"

# open the specified URL in the browser
driver.get(url)
time.sleep(10)
elemnets = driver.find_element(By.CLASS_NAME,"jGQ1bj kB_Wye x1Iuwl")
# print the page source
print(elemnets)

soup = BeautifulSoup(driver.page_source, "html.parser")
#price = soup.find("div", class_="IZPeQz B67UQ0")
# close the browser
driver.quit()"""""
