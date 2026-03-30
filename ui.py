import tkinter as tk
from tkinter import filedialog
from comparator import compare_files

class ComparatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("File Comparator Pro")
        self.root.geometry("950x750")

        # COLORS
        self.bg_color = "#1e1e1e"
        self.card_color = "#2b2b2b"
        self.text_color = "#ffffff"

        self.root.configure(bg=self.bg_color)

        # TITLE
        tk.Label(
            root,
            text="FILE COMPARATOR TOOL",
            font=("Times New Roman", 25, "bold"),
            bg=self.bg_color,
            fg="white"
        ).pack(pady=15)

        # FILE FRAME
        file_frame = tk.Frame(root, bg=self.bg_color)
        file_frame.pack(pady=10)

        # FILE 1
        self.file1_label = tk.Label(
            file_frame,
            text="FILE 1: NOT SELECTED",
            bg=self.bg_color,
            fg=self.text_color,
            font=("Times New Roman", 16)
        )
        self.file1_label.grid(row=0, column=0, padx=10)

        tk.Button(
            file_frame,
            text="SELECT FILE 1",
            command=self.select_file1,
            bg="#007acc",
            fg="white",
            padx=10,
            pady=5,
            font=("Times New Roman", 14, "bold")

        ).grid(row=1, column=0, padx=10)

        # FILE 2
        self.file2_label = tk.Label(
            file_frame,
            text="FILE 2: NOT SELECTED",
            bg=self.bg_color,
            fg=self.text_color,
            font=("Times New Roman", 16)
        )
        self.file2_label.grid(row=2, column=0, padx=10, pady=10)

        tk.Button(
            file_frame,
            text="SELECT FILE 2",
            command=self.select_file2,
            bg="#007acc",
            fg="white",
            padx=10,
            pady=5,
            font=("Times New Roman", 14, "bold")
        ).grid(row=3, column=0, padx=10)

        # COMPARE BUTTON
        tk.Button(
            root,
            text="COMPARE FILES",
            command=self.run_comparison,
            bg="#28a745",
            fg="white",
            font=("Times New Roman", 12, "bold"),
            padx=20,
            pady=10
        ).pack(pady=15)


        # RESULTS BOX
        self.result_box = tk.Text(
            root,
            height=20,
            bg=self.card_color,
            fg="white",
            insertbackground="white"
        )
        self.result_box.pack(fill="both", expand=True, padx=15, pady=10)

        # COLOR TAGS
        self.result_box.tag_config("removed", foreground="red")
        self.result_box.tag_config("added", foreground="lightgreen")
        self.result_box.tag_config("modified", foreground="yellow")

    def select_file1(self):
        self.file1_path = filedialog.askopenfilename()
        self.file1_label.config(text=f"File 1: {self.file1_path}")

    def select_file2(self):
        self.file2_path = filedialog.askopenfilename()
        self.file2_label.config(text=f"File 2: {self.file2_path}")

    def run_comparison(self):
        self.result_box.delete(1.0, tk.END)

        if not hasattr(self, "file1_path") or not hasattr(self, "file2_path"):
            self.result_box.insert(tk.END, "Please select both files\n")
            return

        diffs = compare_files(self.file1_path, self.file2_path)

        if not diffs:
            self.result_box.insert(tk.END, "No differences found ✅\n")
            return

        # COUNT
        added_count = sum(1 for d in diffs if d["type"] == "added")
        removed_count = sum(1 for d in diffs if d["type"] == "removed")
        modified_count = sum(1 for d in diffs if d["type"] == "modified")
        total = len(diffs)

        # HEADER
        self.result_box.insert(tk.END, f"Total Differences: {total}\n")
        self.result_box.insert(tk.END, f"Added: {added_count}\n")
        self.result_box.insert(tk.END, f"Removed: {removed_count}\n")
        self.result_box.insert(tk.END, f"Modified: {modified_count}\n")
        self.result_box.insert(tk.END, "=" * 50 + "\n\n")

        # DETAILS
        for diff in diffs:
            if diff["type"] == "removed":
                self.result_box.insert(
                    tk.END,
                    f"Line {diff['line']} - REMOVED: {diff['content']}\n",
                    "removed"
                )

            elif diff["type"] == "added":
                self.result_box.insert(
                    tk.END,
                    f"Line {diff['line']} - ADDED: {diff['content']}\n",
                    "added"
                )

            elif diff["type"] == "modified":
                self.result_box.insert(
                    tk.END,
                    f"Line {diff['line']} - MODIFIED:\n",
                    "modified"
                )
                self.result_box.insert(
                    tk.END,
                    f"   FROM: {diff['from']}\n",
                    "removed"
                )
                self.result_box.insert(
                    tk.END,
                    f"   TO:   {diff['to']}\n",
                    "added"
                )

            self.result_box.insert(tk.END, "-" * 40 + "\n")