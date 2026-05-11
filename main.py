import tkinter as tk
from tkinter import ttk
from datetime import datetime
import os

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Мои задачи")
        self.root.geometry("500x400")
        
        self.data_file = "tasks.txt"
        
        self.create_widgets()
        self.load_and_display_tasks()
    
    def calculate_days(self, deadline_str):
        if not deadline_str:
            return None
        try:
            deadline = datetime.strptime(deadline_str, '%Y-%m-%d').date()
            today = datetime.now().date()
            days_diff = (deadline - today).days
            return days_diff
        except:
            return None
    
    def get_status_text(self, days):
        if days is None:
            return "без дедлайна"
        elif days > 0:
            return f"осталось {days} дней"
        elif days == 0:
            return "прямо сейчас происходит"
        else:
            return f"прошло {abs(days)} дней"
    
    def load_and_display_tasks(self):
        self.task_listbox.delete(0, 'end')
        
        if not os.path.exists(self.data_file):
            self.task_listbox.insert('end', "Файл tasks.txt не найден")
            return
        
        tasks = []
        with open(self.data_file, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    parts = line.split('|')
                    task_name = parts[0].strip()
                    deadline = parts[1].strip() if len(parts) > 1 and parts[1].strip() else None
                    
                    days = self.calculate_days(deadline)
                    tasks.append((task_name, days))
        
        # Разделяем по категориям
        overdue = [t for t in tasks if t[1] is not None and t[1] < 0]  # просроченные (отрицательные)
        current = [t for t in tasks if t[1] == 0]
        future = [t for t in tasks if t[1] is not None and t[1] > 0]
        no_deadline = [t for t in tasks if t[1] is None]
        
        # Сортировка просроченных: от меньшего к большему ( -1, -2, -3, -10...)
        # То есть 1 день прошел сверху, 10 дней снизу
        overdue.sort(key=lambda x: x[1])
        
        # Сортировка будущих: от меньшего к большему (1, 2, 5, 10...)
        # То есть 1 день остался сверху, 10 дней снизу
        future.sort(key=lambda x: x[1])
        
        # Собираем в нужном порядке
        sorted_tasks = overdue + current + future + no_deadline
        
        for task_name, days in sorted_tasks:
            status = self.get_status_text(days)
            display_text = f"{task_name} - {status}"
            self.task_listbox.insert('end', display_text)
    
    def create_widgets(self):
        title_label = ttk.Label(self.root, text="Мои текущие задачи", font=('Arial', 14, 'bold'))
        title_label.pack(pady=10)
        
        list_frame = ttk.Frame(self.root)
        list_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')
        
        self.task_listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set, font=('Arial', 10))
        self.task_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=self.task_listbox.yview)
        
        refresh_button = ttk.Button(self.root, text="Обновить", command=self.load_and_display_tasks)
        refresh_button.pack(pady=10)

def main():
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()