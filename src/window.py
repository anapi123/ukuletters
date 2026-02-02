import tkinter as tk


class TextEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("ukuletters tab maker")
        self.root.geometry("1500x750")
        self.text_area = tk.Text(
            root,
            bg="#e3d3f5",  # background color of text box
            fg="#161f26",  # text color
            insertbackground="#9485ed",  # cursor color
            font=("Consolas", 16),
        )
        self.text_area.pack(expand=1, fill="both")

        self.text_area.bind("<space>", self.insert_dashes_on_space)
        self.text_area.bind("<BackSpace>", self.delete_dashes_on_backspace)

    def insert_dashes_on_space(self, event):
        # Insert "--" at current cursor position
        self.text_area.insert(tk.INSERT, "--")
        # Prevent the default space from being inserted
        return "break"

    def delete_dashes_on_backspace(self, event):
        # Get the current cursor position- line.character# format ex) 1.24
        cursor_pos = self.text_area.index(tk.INSERT)

        # 1.24 -> ["1", "5"]
        split_line_char = cursor_pos.split(".")
        current_line = int(split_line_char[0])
        current_char = int(split_line_char[1])

        # .delete(start, end)
        # Delete from the ending index (not included) to the starting index
        if current_char >= 2:
            self.text_area.delete(
                f"{current_line}.{current_char - 2}", f"{current_line}.{current_char}"
            )
        elif current_char == 1:
            self.text_area.delete(
                f"{current_line}.{current_char - 1}", f"{current_line}.{current_char}"
            )
        # Stop Tkinter from doing the default single-character delete
        return "break"
