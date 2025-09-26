from selenium import webdriver
#to hold the website
from selenium.webdriver.chrome.options import Options

#to hold the website
options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
#driver = webdriver.Chrome() #this line is commented because due to this line my webpage is unable to hold
driver.get("https://demo.itlearn360.com/")

