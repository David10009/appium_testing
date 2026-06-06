from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time

# ========== НАСТРОЙКИ ==========
options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.device_name = "Android Phone"
options.app_package = "com.todoist"
options.app_activity = "com.todoist.activity.HomeActivity"
options.no_reset = True

# ========== ПОДКЛЮЧЕНИЕ ==========
driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
wait = WebDriverWait(driver, 15)

print("✅ Подключение к устройству установлено")

# ========== ПРИНУДИТЕЛЬНО ОТКРЫВАЕМ TODOIST ==========
try:
    # Активируем Todoist (если уже открыт — просто переключится, если нет — откроет)
    driver.activate_app("com.todoist")
    print("📱 Todoist открыт (или уже был открыт)")
    time.sleep(1)
except Exception as e:
    print(f"❌ Ошибка при открытии Todoist: {e}")

# ========== ПРОПУСК ОБУЧЕНИЯ ==========
try:
    skip_btn = driver.find_element(By.ID, "com.todoist:id/btn_skip")
    skip_btn.click()
    print("🎬 Пропустили обучение")
except:
    pass

# ========== ПЕРВАЯ ЗАМЕТКА ==========
def add_first_note(text):
    try:
        add_button = wait.until(EC.element_to_be_clickable((By.ID, "com.todoist:id/fab")))
        add_button.click()
        print(f"➕ Нажали кнопку добавления")
        
        task_input = wait.until(EC.presence_of_element_located((By.ID, "android:id/message")))
        task_input.send_keys(text)
        print(f"📝 Ввели текст: {text}")
        
        submit_button = wait.until(EC.element_to_be_clickable((By.ID, "android:id/button1")))
        submit_button.click()
        print(f"✅ Заметка '{text}' отправлена!")
        return True
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

# ========== ПОСЛЕДУЮЩИЕ ЗАМЕТКИ ==========
def add_next_note(text):
    try:
        task_input = wait.until(EC.presence_of_element_located((By.ID, "android:id/message")))
        task_input.send_keys(text)
        print(f"📝 Ввели текст: {text}")
        
        submit_button = wait.until(EC.element_to_be_clickable((By.ID, "android:id/button1")))
        submit_button.click()
        print(f"✅ Заметка '{text}' отправлена!")
        return True
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False

# ========== ВЫПОЛНЯЕМ АЛГОРИТМ ==========
print("\n🔄 Начинаем выполнение алгоритма...\n")

add_first_note("Купить молоко")
time.sleep(1)

add_next_note("Позвонить маме")
time.sleep(1)

add_next_note("Записаться к врачу")
time.sleep(1)

# Нажимаем кнопку "Назад"
print("🔙 Нажимаем кнопку 'Назад'")
driver.back()

print("\n🎉 Алгоритм успешно выполнен!")

time.sleep(2)
driver.quit()