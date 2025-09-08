from selenium import webdriver 
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By 
from answerpage1 import answerfirstpage 
from answerpage2 import answersecondpage
from answerpage3 import answerthirdpage
import time
import random

service = Service(executable_path="chromedriver.exe")
driver = webdriver.Chrome(service=service)
driver.get('https://docs.google.com/forms/d/e/1FAIpQLSfbY9UF_VW-pE5mYYbA8iPl78EqqNyWb2YvHyvkmABRCho4Ug/viewform?pli=1')
driver.maximize_window
time.sleep(3)

male_names = ["joaquin reyes", "zyren Ramos", "Brylle", "cedric cruz", "Kenzo Villanueva", 
              "EJ De Leon", " ", "Renzo Gutierrez", "Zion Velasco", "Jansen Mercado", 
              "Nathan serrano", "Darren villanueva", "Kian ramos", "Axel Domingo", 
              "enzo", "kurt navarro", "Ralph garcia", "Paolo castillo", 
              "Gabriel sy", " ", "Tristan Del Rosario", "Jairo Cruz", " "]
female_names = ["andrea dela cruz", "maxine Tan", "Shaira santos", "lianne fajardo", "Daphne bautista", 
                "althea robles", "camille navarro", "castillo", "Bea herrera", "Cheska soriano", 
                "trisha alonzo", "ysabel cruz", "monica Salazar", "Nadine Torres", "Louise Gonzales", 
                "Roxanne rivera", "Denise Santiago", "Fiona Lim", "angela Ferrer", "Nicole vergara", 
                "elaine", "mika samson", "hannah evangelista", " "]
other_names = ["alex Cruz", "jordan", "sam velasco", "taylor navarro", 
               "Charlie bautista", "Morgan santos", "Drew villanueva", "Skyler ramos", "Jamie castillo", " ", " "]

#Sex choices XPaths
sex_choices = {
    "male": '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[4]/div/div/div[2]/div/div/span/div/div[1]/label/div/div[2]/div/span',
    "female": '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[4]/div/div/div[2]/div/div/span/div/div[2]/label/div/div[2]/div/span',
    "other": '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[4]/div/div/div[2]/div/div/span/div/div[3]/label/div/div[2]/div/span'
}

#Combine into one list with genders
all_names = [(name, "male") for name in male_names] + [(name, "female") for name in female_names] + [(name, "other") for name in other_names] 

#Randomize the order of submission
random.shuffle(all_names)

#Loop through randomized names
for i, (respondent, gender) in enumerate(all_names):
    age = str(random.randint(25, 35))  

    print(f"Submitting form {i+1} - Name: {respondent}, Age: {age}, Gender: {gender}")

    #Introductory Page
    driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div/span/div/div[1]/label/div/div[2]/div/span').click()
    driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div/span/div/div[1]/label/div/div[2]/div/span').click()
    time.sleep(3)
    driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span').click()

    time.sleep(5)

    #Biography Page
    driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input').send_keys(respondent)
    driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input').send_keys(age)

    #Select gender based on name
    driver.find_element(By.XPATH, sex_choices[gender]).click()
    time.sleep(3)
    driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div[2]/span/span').click()
    time.sleep(5)

    #First Answer Page
    answerfirstpage(driver)
    time.sleep(3)
    driver.find_element('xpath','//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div[2]/span').click()

    #Second Answer Page
    answersecondpage(driver)
    time.sleep(3)
    driver.find_element('xpath','//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div[2]/span').click()

    #Third Answer Page
    answerthirdpage(driver)
    time.sleep(3)
    driver.find_element('xpath','//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div[2]/span/span').click()
    
    print(f"Form {i+1} submitted successfully!")

    time.sleep(3)
    driver.find_element('xpath','/html/body/div[1]/div[2]/div[1]/div/div[4]/a').click()

    time.sleep(5)

print("All forms submitted!")