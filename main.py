import tkinter as tk
from widgets.entry_with_placeholder import EntryWithPlaceholder
from config.entries_config import entries_config


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Форма с Placeholder")
        self.geometry("400x300")

        self.entries = {}  # Хранит все созданные поля {name: EntryWithPlaceholder}

        self._create_entries()
        self._add_submit_button()

    def _create_entries(self):
        """Создает поля ввода на основе конфига."""
        for field_name, config in entries_config.items():
            # Создаем Label
            label = tk.Label(self, text=field_name.capitalize() + ":")
            label.pack(pady=(10, 0))

            # Создаем Entry с placeholder
            entry = EntryWithPlaceholder(
                self,
                placeholder=config["placeholder"],
                width=config.get("width", 20),
                font=config.get("font", ("Arial", 10)),
                show=config.get("show", ""),  # Для скрытия символов (пароль)
            )
            entry.pack(pady=5)
            self.entries[field_name] = entry

    def _add_submit_button(self):
        """Добавляет кнопку отправки формы."""
        submit_btn = tk.Button(
            self,
            text="Отправить",
            command=self._on_submit,
        )
        submit_btn.pack(pady=20)

    def _on_submit(self):
        """Обработчик отправки формы."""
        data = {}
        for field_name, entry in self.entries.items():
            data[field_name] = entry.get_value()  # Используем метод get_value()

        print("Отправленные данные:", data)


if __name__ == "__main__":
    app = App()
    app.mainloop()