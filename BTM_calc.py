import tkinter as tk
from tkinter import messagebox


# ---------- Functions ----------
def calculate_average():
    try:
        total_score = 0
        total_time_seconds = 0
        count = 0

        for i in range(5):
            score_text = score_entries[i].get().strip()
            min_text = min_entries[i].get().strip()
            sec_text = sec_entries[i].get().strip()

            # Skip row if all fields empty
            if not score_text and not min_text and not sec_text:
                continue

            # Score is mandatory if any time is filled
            if not score_text:
                raise ValueError(f"Row {i + 1}: Score is missing")

            if not sec_text:
                raise ValueError(f"Row {i + 1}: Seconds is missing")

            score = float(score_text)
            minutes = int(min_text) if min_text else 0  # Treat empty minutes as 0
            seconds = int(sec_text)

            if not (0 <= score <= 100):
                raise ValueError("Score must be between 0 and 100")

            total_score += score
            total_time_seconds += minutes * 60 + seconds
            count += 1

        if count == 0:
            raise ValueError("Fill at least one item")

        avg_score = round(total_score / count)
        avg_time = round(total_time_seconds / count)

        result_label.config(
            text=f"Average Score: {avg_score}\nAverage Time: {avg_time} sec\nItems: {count}"
        )

    except ValueError as e:
        messagebox.showerror("Error", str(e))


def reset_fields():
    for col in columns_entries:
        for entry in col:
            entry.delete(0, tk.END)
    result_label.config(text="")


def set_scores_100():
    for entry in score_entries:
        entry.delete(0, tk.END)
        entry.insert(0, "100")


# ---------- Navigation ----------
def move_focus(event):
    """Arrow key navigation"""
    widget = event.widget
    r, c = positions[widget]

    if event.keysym == "Down":
        next_row = min(r + 1, num_rows - 1)
        columns_entries[c][next_row].focus_set()
    elif event.keysym == "Up":
        prev_row = max(r - 1, 0)
        columns_entries[c][prev_row].focus_set()
    elif event.keysym == "Right":
        next_col = min(c + 1, len(columns_entries) - 1)
        columns_entries[next_col][r].focus_set()
    elif event.keysym == "Left":
        prev_col = max(c - 1, 0)
        columns_entries[prev_col][r].focus_set()


def enter_move(event):
    """Enter moves down, wraps to next column"""
    widget = event.widget
    r, c = positions[widget]
    next_row = r + 1
    if next_row < num_rows:
        columns_entries[c][next_row].focus_set()
    else:
        next_col = c + 1
        if next_col < len(columns_entries):
            columns_entries[next_col][0].focus_set()
    return "break"


# ---------- Window ----------
root = tk.Tk()
root.title("Average Calculator")
root.geometry("480x350")
root.configure(bg="#1e1e1e")

tk.Label(
    root,
    text="Average Calculator",
    font=("Segoe UI", 16, "bold"),
    bg="#1e1e1e",
    fg="white",
).pack(pady=10)

# ---------- Input Grid ----------
grid_frame = tk.Frame(root, bg="#1e1e1e")
grid_frame.pack(fill="both", expand=True, padx=15, pady=10)

num_rows = 5
num_cols = 3  # Score, Minutes, Seconds

# Configure columns
for col in range(num_cols + 1):
    grid_frame.grid_columnconfigure(col, weight=1)

# Headers
headers = ["Item", "Score", "Minutes", "Seconds"]
for col, text in enumerate(headers):
    tk.Label(
        grid_frame, text=text, font=("Segoe UI", 10, "bold"), bg="#1e1e1e", fg="white"
    ).grid(row=0, column=col, sticky="nsew", pady=4)

columns_entries = []
positions = {}

for col_index in range(1, 4):  # 1=Score, 2=Min, 3=Sec
    col_list = []
    for row in range(num_rows):
        entry = tk.Entry(
            grid_frame,
            justify="center",
            bg="#2d2d2d",
            fg="white",
            insertbackground="white",
        )
        entry.grid(row=row + 1, column=col_index, sticky="nsew", padx=5, pady=2)
        entry.bind("<Return>", enter_move)
        entry.bind("<Up>", move_focus)
        entry.bind("<Down>", move_focus)
        entry.bind("<Left>", move_focus)
        entry.bind("<Right>", move_focus)
        col_list.append(entry)
        positions[entry] = (row, col_index - 1)
    columns_entries.append(col_list)

score_entries = columns_entries[0]
min_entries = columns_entries[1]
sec_entries = columns_entries[2]

# Row labels
for row in range(num_rows):
    tk.Label(grid_frame, text=str(row + 1), bg="#1e1e1e", fg="white").grid(
        row=row + 1, column=0, sticky="nsew", pady=2
    )

# ---------- Buttons ----------
btn_frame = tk.Frame(root, bg="#1e1e1e")
btn_frame.pack(pady=10)


def make_button(text, command, color):
    return tk.Button(
        btn_frame, text=text, command=command, bg=color, fg="white", width=12, bd=0
    )


make_button("Calculate", calculate_average, "#4CAF50").grid(row=0, column=0, padx=5)
make_button("Reset", reset_fields, "#e53935").grid(row=0, column=1, padx=5)
make_button("Set 100", set_scores_100, "#1e88e5").grid(row=0, column=2, padx=5)

# ---------- Result ----------
result_label = tk.Label(
    root, text="", font=("Segoe UI", 11), bg="#1e1e1e", fg="#dddddd"
)
result_label.pack(pady=10)

root.mainloop()
