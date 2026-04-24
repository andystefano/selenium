from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


URL = "https://www.uf-hoy.com/"


def obtener_valor_uf() -> str:
    #options = webdriver.ChromeOptions()
    #options.add_argument("--headless=new")
    #options.add_argument("--disable-gpu")
    #options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome()
    try:
        driver.get(URL)
        wait = WebDriverWait(driver, 15)

        try:
            # Selector solicitado por ti.
            elemento_uf = wait.until(EC.presence_of_element_located((By.ID, "uf-valor")))
            valor = elemento_uf.text.strip()

        except TimeoutException:
            # Fallback por si el sitio cambia el ID.
            elemento_fallback = wait.until(
                EC.presence_of_element_located((By.XPATH, "//*[contains(normalize-space(.), '1 UF')]"))
            )
            valor = elemento_fallback.text.strip()

        return valor
    finally:
        driver.quit()


if __name__ == "__main__":
    uf = obtener_valor_uf()
    print(f"Valor UF encontrado: {uf}")
