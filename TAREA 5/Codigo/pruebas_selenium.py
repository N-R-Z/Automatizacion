from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

# Ruta correcta al chromedriver.exe
driver_path = r"C:\Users\Usuario\Desktop\PROGRAMACION 3\TAREAS INDIVIDUALES\TAREA 5\chromedriver-win64\chromedriver.exe"

# Inicializar el navegador
service = Service(driver_path)
driver = webdriver.Chrome(service=service)

# Abrir la página de prueba
driver.get("https://www.demoblaze.com/")  # Aquí irá tu página de CRUD
driver.maximize_window()

time.sleep(3)  # Esperar un poco para que cargue

# Ejemplo: buscar un elemento por ID
login_link = driver.find_element(By.ID, "login2")
login_link.click()

time.sleep(3)

# Cerrar navegador
driver.quit()
