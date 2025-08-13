import pytest
import time
import json
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities

gecko_path = r"C:\Users\agustinp2\Downloads\FirefoxPortable\geckodriver.exe"
firefox_binary = r"C:\Users\agustinp2\Downloads\FirefoxPortable\App\Firefox64\firefox.exe"

class TestSmokeTest:
  def setup_method(self, method):
    options = Options()
    options.binary_location = firefox_binary  # point to FirefoxPortable.exe
    # options.add_argument("--headless")  # optional
    service = Service(gecko_path)  # THIS must be geckodriver.exe, not Firefox
    self.driver = webdriver.Firefox(service=service, options=options)
    self.vars = {}

# class TestSmokeTest():
#   def setup_method(self, method):
#     self.driver = webdriver.Firefox()
#     self.vars = {}
  
  def teardown_method(self, method):
    self.driver.quit()
  
  def test_adminerrormessage(self):
    self.driver.get("http://127.0.0.1:5500/cse270-v16/cse270/teton/1.6/index.html")
    self.driver.set_window_size(1295, 687)
    self.driver.find_element(By.LINK_TEXT, "Admin").click()
    self.driver.find_element(By.ID, "username").click()
    self.driver.find_element(By.ID, "username").send_keys("agu")
    self.driver.find_element(By.ID, "password").click()
    self.driver.find_element(By.ID, "password").send_keys("nose")
    self.driver.find_element(By.CSS_SELECTOR, ".mysubmit:nth-child(4)").click()
    assert self.driver.find_element(By.CSS_SELECTOR, ".errorMessage").text == "Invalid username and password."
  
  def test_adminusername(self):
    self.driver.get("http://127.0.0.1:5500/cse270-v16/cse270/teton/1.6/index.html")
    self.driver.set_window_size(1295, 687)
    self.driver.find_element(By.LINK_TEXT, "Admin").click()
    self.driver.find_element(By.ID, "username").click()
    elements = self.driver.find_elements(By.ID, "username")
    assert len(elements) > 0
  
  def test_directorybusinesspresent(self):
    self.driver.get("http://127.0.0.1:5500/cse270-v16/cse270/teton/1.6/index.html")
    self.driver.set_window_size(1295, 687)
    self.driver.find_element(By.LINK_TEXT, "Directory").click()
    self.driver.find_element(By.ID, "directory-grid").click()
    elements = self.driver.find_elements(By.CSS_SELECTOR, ".gold-member:nth-child(9) > img")
    assert len(elements) > 0
  
  def test_directorylistbusinesspresent(self):
    self.driver.get("http://127.0.0.1:5500/cse270-v16/cse270/teton/1.6/index.html")
    self.driver.set_window_size(1295, 687)
    self.driver.find_element(By.LINK_TEXT, "Directory").click()
    self.driver.find_element(By.ID, "directory-list").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, ".gold-member:nth-child(9) a")))
  
  def test_headertitledisplayed(self):
    self.driver.get("http://127.0.0.1:5500/cse270-v16/cse270/teton/1.6/index.html")
    self.driver.set_window_size(719, 672)
    assert self.driver.find_element(By.CSS_SELECTOR, ".header-title > h1").text == "Teton Idaho"
    assert self.driver.find_element(By.CSS_SELECTOR, ".header-title > h2").text == "Chamber of Commerce"
  
  def test_joinfillingandemail(self):
    self.driver.get("http://127.0.0.1:5500/cse270-v16/cse270/teton/1.6/index.html")
    self.driver.set_window_size(1295, 687)
    self.driver.find_element(By.LINK_TEXT, "Join").click()
    self.driver.find_element(By.CSS_SELECTOR, ".myinput:nth-child(3)").click()
    self.driver.find_element(By.NAME, "fname").click()
    self.driver.find_element(By.NAME, "fname").send_keys("Agustin")
    self.driver.find_element(By.NAME, "lname").click()
    self.driver.find_element(By.NAME, "lname").send_keys("Pariente")
    self.driver.find_element(By.NAME, "bizname").click()
    self.driver.find_element(By.NAME, "bizname").send_keys("Your point is?")
    self.driver.find_element(By.NAME, "biztitle").click()
    self.driver.find_element(By.NAME, "biztitle").send_keys("Engineer")
    self.driver.find_element(By.NAME, "submit").click()
    self.driver.find_element(By.NAME, "email").click()
    elements = self.driver.find_elements(By.NAME, "email")
    assert len(elements) > 0
  
  def test_functionalJoinuslink(self):
    self.driver.get("http://127.0.0.1:5500/cse270-v16/cse270/teton/1.6/index.html")
    self.driver.set_window_size(1295, 687)
    self.driver.find_element(By.LINK_TEXT, "Join").click()
    elements = self.driver.find_elements(By.CSS_SELECTOR, ".myinput:nth-child(2)")
    assert len(elements) > 0
  
  def test_websitetitlepresent(self):
    self.driver.get("http://127.0.0.1:5500/cse270-v16/cse270/teton/1.6/index.html")
    self.driver.set_window_size(550, 672)
    assert self.driver.title == "Teton Idaho CoC"
  
  def test_spotlightspresent(self):
    self.driver.get("http://127.0.0.1:5500/cse270-v16/cse270/teton/1.6/index.html")
    self.driver.set_window_size(1295, 687)
    element = self.driver.find_element(By.CSS_SELECTOR, "html")
    actions = ActionChains(self.driver)
    actions.move_to_element(element).click_and_hold().perform()
    element = self.driver.find_element(By.CSS_SELECTOR, "html")
    actions = ActionChains(self.driver)
    actions.move_to_element(element).perform()
    element = self.driver.find_element(By.CSS_SELECTOR, "html")
    actions = ActionChains(self.driver)
    actions.move_to_element(element).release().perform()
    elements = self.driver.find_elements(By.CSS_SELECTOR, ".spotlight1 > .centered-image")
    assert len(elements) > 0
    elements = self.driver.find_elements(By.CSS_SELECTOR, ".spotlight2 > .centered-image")
    assert len(elements) > 0
    self.driver.close()
  
  def test_logodisplayed(self):
    self.driver.get("http://127.0.0.1:5500/cse270-v16/cse270/teton/1.6/index.html")
    self.driver.set_window_size(550, 672)
    elements = self.driver.find_elements(By.CSS_SELECTOR, ".header-logo img")
    assert len(elements) > 0
  
  def test_joinuslinkpresent(self):
    self.driver.get("http://127.0.0.1:5500/cse270-v16/cse270/teton/1.6/index.html")
    self.driver.set_window_size(1295, 687)
    elements = self.driver.find_elements(By.LINK_TEXT, "Join")
    assert len(elements) > 0
  
  def test_joinfirstnamepresent(self):
    self.driver.get("http://127.0.0.1:5500/cse270-v16/cse270/teton/1.6/index.html")
    self.driver.set_window_size(1295, 687)
    self.driver.find_element(By.LINK_TEXT, "Join").click()
    elements = self.driver.find_elements(By.NAME, "fname")
    assert len(elements) > 0
  
