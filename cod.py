from tkinter import *
from tkinter import messagebox

# Создаем главное окно
root = Tk()
root.title("Ежедневник")


# Функция для сохранения записи
def save_entry():
    entry = text_entry.get("1.0", "end-1c")
    category = category_var.get()

    # Дополнительно можно добавить проверку на заполнение полей
    if entry:
        with open("entries.txt", "a") as file:
            file.write(f"{category}: {entry}\n")
            messagebox.showinfo("Сохранено", "Запись сохранена успешно!")
    else:
        messagebox.showerror("Ошибка", "Пожалуйста, введите текст записи")


# Функция для просмотра записей
def view_entries():
    with open("entries.txt", "r") as file:
        entries = file.readlines()
        entry_text = "\n".join(entries)

        messagebox.showinfo("Записи", entry_text)


# Создаем текстовое поле для записей
text_entry = Text(root, width=40, height=10)
text_entry.pack()

# Создаем выпадающий список для выбора категории записи
category_var = StringVar(root)
category_var.set("Учеба/работа")
Category_options = OptionMenu(root, category_var, "Учеба/работа", "Бытовое", "Личная жизнь")
Category_options.pack()

# Создаем кнопки для сохранения и просмотра записей
save_button = Button(root, text="Сохранить запись", command=save_entry)
save_button.pack()

view_button = Button(root, text="Просмотреть записи", command=view_entries)
view_button.pack()

root.mainloop()
