from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL_FORMULARIO = "https://pythonaiep.andy.cl/formulario-usuario"

# Arreglo de personas para registrar en lote.
PERSONAS = [
    {
        "email": "alex@example.com",
        "nombre": "alex Perez",
        "password": "Ana12345!",
    },
    {
        "email": "victor.soto@example.com",
        "nombre": "victor Soto",
        "password": "Car12345!",
    },
    {
        "email": "mamanuelria.rojas@example.com",
        "nombre": "mamanuelria Rojas",
        "password": "Mar12345!",
    },
]


def buscar_input(wait: WebDriverWait, posibles_selectores: list[tuple[str, str]]):
    for by, value in posibles_selectores:
        elementos = wait.until(EC.presence_of_all_elements_located((by, value)))
        if elementos:
            return elementos[0]
    raise TimeoutException("No se encontro el input esperado en el formulario.")


def completar_y_guardar_usuario(driver: webdriver.Chrome, wait: WebDriverWait, persona: dict[str, str]) -> None:
    driver.get(URL_FORMULARIO)

    input_email = buscar_input(
        wait,
        [
            (By.NAME, "email"),
            (By.ID, "email"),
            (By.CSS_SELECTOR, "input[type='email']"),
        ],
    )
    input_nombre = buscar_input(
        wait,
        [
            (By.NAME, "nombre"),
            (By.ID, "nombre"),
            (By.CSS_SELECTOR, "input[name*='name']"),
            (By.XPATH, "//input[contains(@placeholder, 'Nombre')]"),
        ],
    )
    input_password = buscar_input(
        wait,
        [
            (By.NAME, "password"),
            (By.ID, "password"),
            (By.CSS_SELECTOR, "input[type='password']"),
        ],
    )

    input_email.clear()
    input_email.send_keys(persona["email"])

    input_nombre.clear()
    input_nombre.send_keys(persona["nombre"])

    input_password.clear()
    input_password.send_keys(persona["password"])

    boton_guardar = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(normalize-space(.), 'Guardar') or @type='submit']")
        )
    )
    boton_guardar.click()

    # Espera breve para permitir que la app procese el submit.
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))


def registrar_personas(personas: list[dict[str, str]]) -> None:
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 15)

    try:
        for i, persona in enumerate(personas, start=1):
            completar_y_guardar_usuario(driver, wait, persona)
            print(f"[OK] Registro {i}: {persona['email']}")
    finally:
        driver.quit()


if __name__ == "__main__":
    registrar_personas(PERSONAS)
