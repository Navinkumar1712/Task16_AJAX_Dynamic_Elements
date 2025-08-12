# This test script to test the world population clock live website.
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture(scope="module")
def driver():
    chrome_options = Options()
    # Enable incognito mode
    chrome_options.add_argument("--incognito")  
    driver = webdriver.Chrome(options=chrome_options)
    driver.get("https://www.theworldcounts.com/challenges/planet-earth/state-of-the-planet/world-population-clock-live")
    driver.maximize_window()
    yield driver
    driver.quit()


# Test to fetch and print world population every second
def test_execution(driver):
    # Loop for 20 seconds
    for i in range(20):
        # Storing the population count in a variable count
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[@class='counter-ticker is-size-2-mobile']"))
        ) #using xpath to locate the population count element
        count = driver.find_element(By.XPATH, "//div[@class='counter-ticker is-size-2-mobile']").text
        driver.implicitly_wait(1) # Wait 1 second
        # Print the population count to the console
        print(f"Population at {i} sec: {count}")
    print("Test completed successfully.")

