import pandas as pd
import re
from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.common.by import By

url = 'https://www.audible.com/adblbestsellers?ref_pageloadid=ZNkGvyDo0Fsth7rL&ref=a_adblbests_b1_desktop_footer_column_2_0&pf_rd_p=6a55a63d-48d3-4d5e-857f-ae6682380e4d&pf_rd_r=BY48ACR931MMM7XCG86C&pageLoadId=vLZuuZCkIQR1Jog3&ref_plink=not_applicable&creativeId=2d835e86-1f10-4f6e-a4c6-33d2001684e6'

driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
driver.get(url)

container = driver.find_element(By.CLASS_NAME, 'adbl-impression-container')
products = container.find_elements(By.XPATH, './/li[contains(@class, "productListItem")]')



titles = []
authors = []
runtimes = []
releaseDates = []
list_nums = list(range(1,21))

for product in products:
    book = product.find_element(By.XPATH, './/h3[contains(@class, "bc-heading")]').text
    book = re.sub(r'^\d+\.\s', '', book)
    titles.append(book)

for product in products:
    author = product.find_element(By.XPATH, './/li[contains(@class, "authorLabel")]').text
    author = author.replace('By: ','',1)
    authors.append(author)

for product in products:
    runtime = product.find_element(By.XPATH, './/li[contains(@class, "runtimeLabel")]').text
    runtime = runtime.strip('Length: ')
    runtimes.append(runtime)

for product in products:
    releaseDate = product.find_element(By.XPATH, './/li[contains(@class, "releaseDateLabel")]').text
    releaseDate = releaseDate.strip('Release date: ')
    releaseDates.append(releaseDate)

df = pd.DataFrame(list(zip(titles, authors, runtimes, releaseDates, list_nums)),
                  columns =['Title', 'Author', 'Runtime', 'Release Date', 'Ranking'])

df.to_csv("audiobooks.csv", index=None)

driver.quit()