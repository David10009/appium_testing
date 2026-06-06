from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time
import sys

# ========== КЛАСС УПРАВЛЕНИЯ TODOIST ==========
class TodoistController:
    def __init__(self):
        self.driver = None
        self.wait = None
        self.connected = False
    
    def check_todoist_open(self):
        """Проверяет, открыт ли Todoist на телефоне"""
        try:
            current_package = self.driver.current_package
            return current_package == "com.todoist"
        except:
            return False
    
    def connect(self):
        try:
            options = UiAutomator2Options()
            options.platform_name = "Android"
            options.automation_name = "UiAutomator2"
            options.device_name = "Android Phone"
            options.app_package = "com.todoist"
            options.app_activity = "com.todoist.activity.HomeActivity"
            options.no_reset = True
            
            self.driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
            self.wait = WebDriverWait(self.driver, 15)
            
            # Проверяем, открыт ли Todoist
            todoist_is_open = self.check_todoist_open()
            
            if not todoist_is_open:
                # Если закрыт - открываем
                self.driver.activate_app("com.todoist")
                time.sleep(2)
                # Пропускаем обучение
                try:
                    skip_btn = self.driver.find_element(By.ID, "com.todoist:id/btn_skip")
                    skip_btn.click()
                except:
                    pass
            
            self.connected = True
            return True, "Подключено успешно!"
        except Exception as e:
            self.connected = False
            return False, f"Ошибка подключения: {e}"
    
    def get_status(self):
        """Возвращает статус для отображения"""
        if not self.connected:
            return "⚫ НЕ ПОДКЛЮЧЕН"
        if self.check_todoist_open():
            return "✅ Todoist открыт"
        else:
            return "⚠️ Todoist закрыт"
    
    def press_back(self):
        try:
            self.driver.back()
            print("🔙 Нажата кнопка 'Назад'")
            time.sleep(0.5)
            return True
        except Exception as e:
            print(f"❌ Ошибка при нажатии 'Назад': {e}")
            return False
    
    def close_todoist(self):
        """Закрывает Todoist"""
        try:
            if self.connected:
                self.driver.terminate_app("com.todoist")
                time.sleep(1)
                return True
            return False
        except Exception as e:
            print(f"❌ Ошибка при закрытии Todoist: {e}")
            return False
    
    def create_one_note(self, text):
        try:
            if not self.check_todoist_open():
                self.driver.activate_app("com.todoist")
                time.sleep(2)
            
            add_button = self.wait.until(EC.element_to_be_clickable((By.ID, "com.todoist:id/fab")))
            add_button.click()
            time.sleep(0.5)
            
            task_input = self.wait.until(EC.presence_of_element_located((By.ID, "android:id/message")))
            task_input.send_keys(text)
            time.sleep(0.5)
            
            submit_button = self.wait.until(EC.element_to_be_clickable((By.ID, "android:id/button1")))
            submit_button.click()
            time.sleep(1)
            
            self.press_back()
            
            return True, f"✅ Заметка '{text}' создана"
        except Exception as e:
            return False, f"❌ Ошибка: {e}"
    
    def create_multiple_notes(self, texts):
        if not self.check_todoist_open():
            self.driver.activate_app("com.todoist")
            time.sleep(2)
        
        results = []
        for i, text in enumerate(texts):
            if i == 0:
                try:
                    add_button = self.wait.until(EC.element_to_be_clickable((By.ID, "com.todoist:id/fab")))
                    add_button.click()
                    time.sleep(0.5)
                    
                    task_input = self.wait.until(EC.presence_of_element_located((By.ID, "android:id/message")))
                    task_input.send_keys(text)
                    time.sleep(0.5)
                    
                    submit_button = self.wait.until(EC.element_to_be_clickable((By.ID, "android:id/button1")))
                    submit_button.click()
                    time.sleep(1)
                    results.append(f"✅ Заметка '{text}' создана")
                except Exception as e:
                    results.append(f"❌ Ошибка: {e}")
            else:
                try:
                    task_input = self.wait.until(EC.presence_of_element_located((By.ID, "android:id/message")))
                    task_input.send_keys(text)
                    time.sleep(0.5)
                    
                    submit_button = self.wait.until(EC.element_to_be_clickable((By.ID, "android:id/button1")))
                    submit_button.click()
                    time.sleep(1)
                    results.append(f"✅ Заметка '{text}' создана")
                except Exception as e:
                    results.append(f"❌ Ошибка: {e}")
        
        self.press_back()
        return results
    
    def delete_one_note(self):
        if not self.check_todoist_open():
            self.driver.activate_app("com.todoist")
            time.sleep(2)
        
        try:
            all_texts = self.driver.find_elements(By.XPATH, "//android.widget.TextView")
            for element in all_texts:
                if element.location['y'] < 500 and element.text and element.text not in ["Входящие", "Сегодня", "Предстоящее", "Обзор"]:
                    self.driver.execute_script("mobile: clickGesture", {"x": 80, "y": element.location['y'] + 15})
                    time.sleep(1)
                    return True, f"✅ Удалена заметка: '{element.text}'"
            return False, "❌ Нет заметок для удаления"
        except Exception as e:
            return False, f"❌ Ошибка: {e}"
    
    def delete_all_notes(self):
        if not self.check_todoist_open():
            self.driver.activate_app("com.todoist")
            time.sleep(2)
        
        try:
            deleted_count = 0
            while True:
                found = False
                all_texts = self.driver.find_elements(By.XPATH, "//android.widget.TextView")
                for element in all_texts:
                    if element.location['y'] < 500 and element.text and element.text not in ["Входящие", "Сегодня", "Предстоящее", "Обзор"]:
                        self.driver.execute_script("mobile: clickGesture", {"x": 80, "y": element.location['y'] + 15})
                        deleted_count += 1
                        found = True
                        time.sleep(1)
                        break
                if not found:
                    break
            return True, f"✅ Удалено заметок: {deleted_count}"
        except Exception as e:
            return False, f"❌ Ошибка: {e}"
    
    def disconnect(self):
        if self.driver:
            self.driver.quit()
            self.connected = False

# ========== КОНСОЛЬНОЕ МЕНЮ ==========
def clear_screen():
    print("\n" * 3)

def print_menu():
    print("=" * 50)
    print("           TODOIST AUTOMATION TOOL")
    print("=" * 50)
    print("  📱 Управление заметками в Todoist")
    print("-" * 50)
    print("  1. 📝 Создать 1 заметку")
    print("  2. 🗑️ Удалить 1 заметку")
    print("  3. 📝📝 Создать 3 заметки (тестовые)")
    print("  4. 💣 Удалить ВСЕ заметки")
    print("  0. 🚪 Выход")
    print("-" * 50)

def main():
    controller = TodoistController()
    
    # ПОДКЛЮЧАЕМСЯ АВТОМАТИЧЕСКИ ПРИ ЗАПУСКЕ
    print("\n⏳ Автоматическое подключение к Todoist...")
    success, msg = controller.connect()
    print(msg)
    time.sleep(1)
    
    while True:
        clear_screen()
        print_menu()
        
        # Показываем статус (он зависит от того, открыт ли Todoist)
        print(f"  Статус: {controller.get_status()}")
        print("-" * 50)
        
        choice = input("  Выберите действие (0-5): ").strip()
        
        if choice == '0':
            print("\n📱 Закрываю Todoist...")
            controller.close_todoist()
            print("\n👋 До свидания!")
            controller.disconnect()
            sys.exit(0)
        
        elif choice == '1':
            text = input("\n📝 Введите текст заметки: ").strip()
            if not text:
                text = "Тестовая заметка"
            
            print("\n⏳ Создаю заметку...")
            success, msg = controller.create_one_note(text)
            print(msg)
            input("\nНажмите Enter для продолжения...")
        
        elif choice == '2':
            print("\n⏳ Удаляю заметку...")
            success, msg = controller.delete_one_note()
            print(msg)
            input("\nНажмите Enter для продолжения...")
        
        elif choice == '3':
            texts = ["Купить молоко", "Позвонить маме", "Записаться к врачу"]
            print("\n⏳ Создаю 3 заметки...")
            results = controller.create_multiple_notes(texts)
            for msg in results:
                print(msg)
                time.sleep(0.5)
            print("🔙 После создания всех заметок нажата кнопка 'Назад'")
            input("\nНажмите Enter для продолжения...")
        
        elif choice == '4':
            confirm = input("\n⚠️ ВНИМАНИЕ! Это удалит ВСЕ заметки. Уверены? (y/n): ").strip().lower()
            if confirm == 'y':
                print("\n⏳ Удаляю все заметки...")
                success, msg = controller.delete_all_notes()
                print(msg)
            else:
                print("\n❌ Отменено")
            input("\nНажмите Enter для продолжения...")
        
        else:
            print("\n❌ Неверный выбор!")
            input("\nНажмите Enter для продолжения...")

if __name__ == "__main__":
    main()