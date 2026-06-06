from appium import webdriver
from appium.options.android import UiAutomator2Options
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

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)

print("✅ Подключение установлено")

# Открываем Todoist
driver.activate_app("com.todoist")
print("📱 Todoist открыт")
time.sleep(2)

# Пропускаем обучение
try:
    driver.find_element(By.ID, "com.todoist:id/btn_skip").click()
    print("🎬 Пропустили обучение")
except:
    pass

# ========== ПРОВЕРКА НАЛИЧИЯ ЗАМЕТКИ ==========
def has_task():
    try:
        texts = driver.find_elements(By.XPATH, "//android.widget.TextView")
        for el in texts:
            if el.location['y'] < 500 and el.text and el.text not in ["Входящие", "Сегодня", "Предстоящее", "Обзор"]:
                print(f"📋 Есть заметка: {el.text}")
                return True
        return False
    except:
        return False

# ========== ОСНОВНОЙ ЦИКЛ ==========
completed = 0

while has_task():
    print("🖱️ Нажимаем на кружок...")
    driver.execute_script("mobile: clickGesture", {"x": 80, "y": 344})
    completed += 1
    print(f"✅ Завершено заметок: {completed}")
    print("⏳ Ждем 2 секунды...\n")
    time.sleep(2)

print(f"\n🎉 Готово! Все заметки обработаны. Всего завершено: {completed}")
driver.quit()