import tkinter as tk


class EntryWithPlaceholder(tk.Entry):
    def __init__(self, master=None, placeholder="", **kwargs):
        super().__init__(master, **kwargs)
        
        self.placeholder = placeholder
        self.default_fg = self.cget("fg")
        self.placeholder_fg = "grey"
        
        self._show_placeholder()
        
        # Бинды событий
        self.bind("<FocusIn>", self._on_focus_in)
        self.bind("<FocusOut>", self._on_focus_out)
        self.bind("<Button-1>", self._on_click)  # Для Linux (иногда FocusIn не срабатывает)

    def _show_placeholder(self):
        """Показать placeholder."""
        self.delete(0, tk.END)
        self.insert(0, self.placeholder)
        self.config(fg=self.placeholder_fg, state="normal")

    def _hide_placeholder(self):
        """Скрыть placeholder."""
        if self.get() == self.placeholder:
            self.delete(0, tk.END)
            self.config(fg=self.default_fg)

    def _on_focus_in(self, event):
        """Обработчик фокуса (клик в поле)."""
        if self.cget("state") == "disabled":
            self.config(state="normal")
        self._hide_placeholder()

    def _on_focus_out(self, event):
        """Обработчик потери фокуса (клик вне поля)."""
        if not self.get().strip():  # Если поле пустое
            self._show_placeholder()

    def _on_click(self, event):
        """Дополнительный обработчик клика (для Linux)."""
        if self.get() == self.placeholder:
            self.icursor(0)  # Курсор в начало
        self._on_focus_in(event)

    def get_value(self):
        """Получить значение, игнорируя placeholder."""
        text = self.get()
        return text if text != self.placeholder else ""