# Imported some modules

from time import sleep
from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

## using Chrome browser
## Added some extra settings of browser
o=ChromeOptions()
o.add_experimental_option("detach", True)
driver = Chrome(options=o)

## Adding Action Chains
actions = ActionChains(driver)
## Opening a webpage
driver.get("https://www.shoppersstack.com/")
## Maximizing the window
driver.maximize_window()
## added implicit wait
driver.implicitly_wait(10)
## Selecting any "Apple" Product
product=driver.find_element(By.XPATH,'(//div[@class="featuredProducts_cardBody__l4gLE"])[2]')
actions.scroll_to_element(product).pause(3).perform()
product.click()
## writing pincode
pincode = driver.find_element(By.ID,'Check Delivery')
pincode.send_keys("302034")
## clicking on check (added explicit wait)
wait = WebDriverWait(driver, 10)
check = wait.until(EC.visibility_of_element_located((By.ID,'Check')))
sleep(2)
check.click()
## closing the browser
driver.close()


