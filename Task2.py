from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


startBtnXPath = "//div[text()='Start']"
difficultyBtnXPath = "//div[text()='Difficulty']/following-sibling::div[1]"
difficultyLvl = ''

def doTask():

    driver = webdriver.Chrome()
    driver.maximize_window()

    for i in range(1,10):

        print(f"Iteration {i}")

        driver.get("https://mathup.com/games/crossbit?mode=championship")

        startBtnElement = WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.XPATH,startBtnXPath)))
        startBtnElement.click()

        difficultyBtnElement = WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.XPATH,difficultyBtnXPath)))
        difficultyLvl = difficultyBtnElement.text

        print(difficultyLvl)

        time.sleep(2)

doTask()