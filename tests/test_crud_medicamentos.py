import os
import time
import sqlite3
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


BASE_URL = "http://127.0.0.1:5000"
SCREENSHOTS_DIR = "screenshots"
DATABASE = "inventario.db"


def guardar_captura(driver, nombre_archivo):
    os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
    ruta = os.path.join(SCREENSHOTS_DIR, nombre_archivo)
    driver.save_screenshot(ruta)


def limpiar_medicamentos():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM medicamentos")
    conn.commit()
    conn.close()


@pytest.fixture
def driver():
    opciones = webdriver.ChromeOptions()
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opciones)
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(autouse=True)
def preparar_datos():
    limpiar_medicamentos()


def iniciar_sesion(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "username").send_keys("sathadmin@farmacenter.com")
    driver.find_element(By.ID, "password").send_keys("Admin2508*")
    driver.find_element(By.ID, "loginBtn").click()
    time.sleep(1)


def test_crear_medicamento(driver):
    iniciar_sesion(driver)

    driver.find_element(By.ID, "verMedicamentos").click()
    time.sleep(1)

    driver.find_element(By.ID, "agregarMedicamento").click()
    time.sleep(1)

    driver.find_element(By.ID, "nombre").send_keys("Amoxicilina")
    driver.find_element(By.ID, "precio").send_keys("120")
    driver.find_element(By.ID, "cantidad").send_keys("30")
    driver.find_element(By.ID, "fecha_vencimiento").send_keys("15/12/2026")
    driver.find_element(By.ID, "guardarMedicamento").click()
    time.sleep(1)

    guardar_captura(driver, "crud_crear_medicamento.png")

    assert "Amoxicilina" in driver.page_source
    assert "120.0" in driver.page_source or "120" in driver.page_source
    assert "30" in driver.page_source
    assert "15/12/2026" in driver.page_source


def test_visualizar_lista_medicamentos(driver):
    iniciar_sesion(driver)

    driver.find_element(By.ID, "verMedicamentos").click()
    time.sleep(1)

    guardar_captura(driver, "crud_visualizar_lista_vacia.png")

    assert "Lista de medicamentos" in driver.page_source


def test_editar_medicamento(driver):
    iniciar_sesion(driver)

    driver.find_element(By.ID, "verMedicamentos").click()
    time.sleep(1)

    driver.find_element(By.ID, "agregarMedicamento").click()
    time.sleep(1)

    driver.find_element(By.ID, "nombre").send_keys("Ibuprofeno")
    driver.find_element(By.ID, "precio").send_keys("100")
    driver.find_element(By.ID, "cantidad").send_keys("40")
    driver.find_element(By.ID, "fecha_vencimiento").send_keys("12/12/2026")
    driver.find_element(By.ID, "guardarMedicamento").click()
    time.sleep(1)

    enlaces_editar = driver.find_elements(By.LINK_TEXT, "Editar")
    enlaces_editar[0].click()
    time.sleep(1)

    campo_precio = driver.find_element(By.ID, "precio")
    campo_precio.clear()
    campo_precio.send_keys("150")

    campo_cantidad = driver.find_element(By.ID, "cantidad")
    campo_cantidad.clear()
    campo_cantidad.send_keys("55")

    driver.find_element(By.ID, "actualizarMedicamento").click()
    time.sleep(1)

    guardar_captura(driver, "crud_editar_medicamento.png")

    assert "150.0" in driver.page_source or "150" in driver.page_source
    assert "55" in driver.page_source


def test_eliminar_medicamento(driver):
    iniciar_sesion(driver)

    driver.find_element(By.ID, "verMedicamentos").click()
    time.sleep(1)

    driver.find_element(By.ID, "agregarMedicamento").click()
    time.sleep(1)

    driver.find_element(By.ID, "nombre").send_keys("Paracetamol")
    driver.find_element(By.ID, "precio").send_keys("75")
    driver.find_element(By.ID, "cantidad").send_keys("15")
    driver.find_element(By.ID, "fecha_vencimiento").send_keys("25/10/2026")
    driver.find_element(By.ID, "guardarMedicamento").click()
    time.sleep(1)

    assert "Paracetamol" in driver.page_source

    enlaces_eliminar = driver.find_elements(By.LINK_TEXT, "Eliminar")
    enlaces_eliminar[0].click()
    time.sleep(1)

    guardar_captura(driver, "crud_eliminar_medicamento.png")

    assert "Paracetamol" not in driver.page_source