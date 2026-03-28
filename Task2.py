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
driver.get("https://www.myntra.com/")
## Maximizing the window
driver.maximize_window()
## Hover on Genz
Genz = driver.find_element(By.XPATH,"(//a[text()='Genz'])[1]")
actions.move_to_element(Genz).perform()
## Clicking on Jackets Under ₹899
jackets = driver.find_element(By.XPATH,"(//a[text()='Jackets Under ₹899'])[1]")
jackets.click()
## Adding one brand filter
brand = driver.find_element(By.XPATH,"(//div[@class='common-checkboxIndicator'])[11]")
actions.scroll_to_element(brand).pause(3).perform()
brand.click()
driver.implicitly_wait(10)
## Adding color filter
color = driver.find_element(By.XPATH,"//label[text()='Navy Blue']")
actions.scroll_to_element(color).pause(3).perform()
color.click()
## sorted product on the basis of popularity
sort = driver.find_element(By.XPATH,"//div[@class='sort-sortBy']")
actions.move_to_element(sort).perform()
option_to_select = driver.find_element(By.XPATH,"//label[text()='Popularity']")
option_to_select.click()
## click on any product
product = driver.find_element(By.XPATH,"(//img[@class='img-responsive'])[4]")
product.click()
## switch the window
driver.switch_to.window(driver.window_handles[1])
## choose size
size=driver.find_element(By.XPATH,"(//p[@class='size-buttons-unified-size'])[3]")
size.click()
## Product added to cart
add_to_bag=driver.find_element(By.XPATH,"//div[text()='ADD TO BAG']")
add_to_bag.click()
sleep(2)
## close current tab
driver.close()



