from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import UnexpectedAlertPresentException

def login(driver, email, password):
    driver.get("https://thinking-tester-contact-list.herokuapp.com/")
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "email"))
    )
    driver.find_element(By.ID, "email").send_keys(email)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "submit").click()
    WebDriverWait(driver, 10).until(
        EC.url_contains("/contactList")
    )
    print("Login exitoso, estamos en la página de contactos.")

def test_listar_contactos():
    driver = webdriver.Chrome()
    try:
        login(driver, "vipiba8804@cronack.com", "12345678")
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#myTable tr.contactTableBodyRow"))
        )
        filas = driver.find_elements(By.CSS_SELECTOR, "#myTable tr.contactTableBodyRow")
        assert len(filas) > 0, "No se encontraron contactos en la lista."
        print("Test listar contactos: PASADO")
    finally:
        driver.quit()

def test_editar_contacto():
    driver = webdriver.Chrome()
    try:
        login(driver, "vipiba8804@cronack.com", "12345678")

        # Click en primer contacto para ver detalles
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#myTable tr.contactTableBodyRow"))
        )
        filas = driver.find_elements(By.CSS_SELECTOR, "#myTable tr.contactTableBodyRow")
        if not filas:
            raise Exception("No hay contactos para editar.")
        filas[0].click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/contactDetails")
        )

        # Click en botón editar
        edit_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "edit-contact"))
        )
        edit_btn.click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/editContact")
        )

        # Modificar nombre para prueba
        input_firstname = driver.find_element(By.ID, "firstName")
        input_firstname.clear()
        input_firstname.send_keys("Pablo")

        # Enviar formulario
        submit_btn = driver.find_element(By.ID, "submit")
        submit_btn.click()

        # Esperar redirección a detalles
        WebDriverWait(driver, 10).until(
            EC.url_contains("/contactDetails")
        )

        # Verificar que el nombre se haya cambiado leyendo el texto del span
        first_name_span = driver.find_element(By.ID, "firstName")
        nombre_actual = first_name_span.text.strip()
        print(f"Nombre actual después de editar: '{nombre_actual}'")

        assert nombre_actual == "Pablo", "No se actualizó el nombre del contacto."

        print("Test editar contacto: PASADO")

    finally:
        driver.quit()

def test_eliminar_contacto():
    driver = webdriver.Chrome()
    try:
        login(driver, "vipiba8804@cronack.com", "12345678")

        # Ir a detalles de un contacto (click en fila de tabla)
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#myTable tr.contactTableBodyRow"))
        )
        filas = driver.find_elements(By.CSS_SELECTOR, "#myTable tr.contactTableBodyRow")
        if not filas:
            raise Exception("No hay contactos para eliminar.")
        filas[0].click()

        # Esperar carga detalles
        WebDriverWait(driver, 10).until(
            EC.url_contains("/contactDetails")
        )

        # Click en botón eliminar
        delete_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "delete"))
        )
        delete_btn.click()

        # Capturar alerta y aceptar
        WebDriverWait(driver, 10).until(EC.alert_is_present())
        alert = driver.switch_to.alert
        print("Texto alerta:", alert.text)
        alert.accept()

        # Después de aceptar la alerta, esperar redirigir a /contactList
        WebDriverWait(driver, 10).until(
            EC.url_contains("/contactList")
        )

        print("Test eliminar contacto: PASADO")

    finally:
        driver.quit()

# Para ejecutar tests uno por uno o con pytest directamente
if __name__ == "__main__":
    test_listar_contactos()
    test_editar_contacto()
    test_eliminar_contacto()
