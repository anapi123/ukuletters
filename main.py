import tkinter as tk
from src.window import TextEditor

def main():
    root = tk.Tk()

    app = TextEditor(root)

    root.mainloop()


if __name__ == "__main__":
    main()
