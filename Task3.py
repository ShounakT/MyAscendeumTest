from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


startBtnXPath = "//div[text()='Start']"
difficultyBtnXPath = "//div[text()='Difficulty']/following-sibling::div[1]"
difficultyLvl = ''
timingsList = []
avgTime = ''

def doTask():

    driver = webdriver.Chrome()
    driver.maximize_window()

    for i in range(1,11):

        #print(f"Iteration {i}")

        startTime = time.time()
        driver.get("https://mathup.com/games/crossbit?mode=championship")

        startBtnElement = WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.XPATH,startBtnXPath)))
        endTime = time.time()
        #startBtnElement.click()

        #difficultyBtnElement = WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.XPATH,difficultyBtnXPath)))
        #difficultyLvl = difficultyBtnElement.text

        totalTimeTaken = endTime - startTime
        timingsList.append(totalTimeTaken)

        #time.sleep(2)
    
    avgTime = sum(timingsList) / len(timingsList)

    print(f"The average time taken for the task is {avgTime:.2f} seconds.")

doTask()