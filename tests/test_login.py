import os
import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


BASE_URL = "http://127.0.0.1:5000"
SCREENSHOTS_DIR = "screenshots"


def guardar_captura(driver, nombre_archivo):
    os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
    ruta = os.path.join(SCREENSHOTS_DIR, nombre_archivo)
    driver.save_screenshot(ruta)


@pytest.fixture
def driver():
    opciones = webdriver.ChromeOptions()
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opciones)
    driver.maximize_window()
    yield driver
    driver.quit()


def test_login_exitoso(driver):
    driver.get(BASE_URL)

    driver.find_element(By.ID, "username").send_keys("sathadmin@farmacenter.com")
    driver.find_element(By.ID, "password").send_keys("Admin2508*")
    driver.find_element(By.ID, "loginBtn").click()

    time.sleep(1)
    guardar_captura(driver, "login_exitoso.png")

    assert "Bienvenido" in driver.page_source


def test_login_invalido(driver):
    driver.get(BASE_URL)

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("mala123")
    driver.find_element(By.ID, "loginBtn").click()

    time.sleep(1)
    guardar_captura(driver, "login_invalido.png")

    assert "Usuario o contraseña invalido" in driver.page_source


def test_login_campos_vacios(driver):
    driver.get(BASE_URL)

    driver.find_element(By.ID, "loginBtn").click()

    time.sleep(1)
    guardar_captura(driver, "login_campos_vacios.png")

    assert "Por favor, complete el formulario" in driver.page_source


def test_login_sin_usuario(driver):
    driver.get(BASE_URL)

    driver.find_element(By.ID, "password").send_keys("1234")
    driver.find_element(By.ID, "loginBtn").click()

    time.sleep(1)
    guardar_captura(driver, "login_sin_usuario.png")

    assert "Por favor, inserte su usuario" in driver.page_source


def test_login_sin_contrasena(driver):
    driver.get(BASE_URL)

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "loginBtn").click()

    time.sleep(1)
    guardar_captura(driver, "login_sin_contrasena.png")

    assert "Por favor, inserte la contraseña" in driver.page_source