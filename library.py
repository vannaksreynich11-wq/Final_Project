import tkinter as tk
from tkinter import ttk, messagebox
import webbrowser

root = tk.Tk()
root.title("My Beloved Library")
root.geometry("1300x700")

books = []
book_rows = []

def open_add_book_dialog():
    dialog = tk.Toplevel(root)
    dialog.title("Add New Book")
    dialog.geometry("400x320")
    dialog.resizable(False, False)
    dialog.grab_set()

    fields_frame = tk.Frame(dialog)
    fields_frame.pack(pady=20, padx=30, fill="both", expand=True)

    tk.Label(fields_frame, text="Title:",  font=("Helvetica", 11)).grid(row=0, column=0, sticky="w", pady=6)
    title_entry = tk.Entry(fields_frame, font=("Helvetica", 11), width=25)
    title_entry.grid(row=0, column=1, pady=6, padx=10)

    tk.Label(fields_frame, text="Author:", font=("Helvetica", 11)).grid(row=1, column=0, sticky="w", pady=6)
    author_entry = tk.Entry(fields_frame, font=("Helvetica", 11), width=25)
    author_entry.grid(row=1, column=1, pady=6, padx=10)

    tk.Label(fields_frame, text="Genre:",  font=("Helvetica", 11)).grid(row=2, column=0, sticky="w", pady=6)
    genre_var = tk.StringVar(value="Fiction")
    ttk.Combobox(fields_frame, textvariable=genre_var, width=22,
                 values=["Fiction", "Non-Fiction", "Mystery", "Fantasy", "Sci-Fi", "Romance", "Other"]
                 ).grid(row=2, column=1, pady=6, padx=10)

    tk.Label(fields_frame, text="Status:", font=("Helvetica", 11)).grid(row=3, column=0, sticky="w", pady=6)
    status_var = tk.StringVar(value="Unread")
    ttk.Combobox(fields_frame, textvariable=status_var, width=22,
                 values=["Read", "Unread", "Reading"]
                 ).grid(row=3, column=1, pady=6, padx=10)

    tk.Label(fields_frame, text="Rating:", font=("Helvetica", 11)).grid(row=4, column=0, sticky="w", pady=6)
    rating_var = tk.StringVar(value="5")
    ttk.Combobox(fields_frame, textvariable=rating_var, width=22,
                 values=["1", "2", "3", "4", "5"]
                 ).grid(row=4, column=1, pady=6, padx=10)

    def save_book():
        title  = title_entry.get().strip()
        author = author_entry.get().strip()
        if not title or not author:
            messagebox.showwarning("Missing Fields", "Title and Author are required!", parent=dialog)
            return
        books.append({
            "title":  title,
            "author": author,
            "genre":  genre_var.get(),
            "status": status_var.get(),
            "rating": rating_var.get()
        })
        refresh_books()
        dialog.destroy()

    tk.Button(dialog, text="Save Book", font=("Helvetica", 11), bg="blue", fg="white",
              command=save_book).pack(pady=15)


def delete_book(index):
    """Remove book by index and re-render."""
    confirm = messagebox.askyesno("Delete Book",
                                  f"Delete '{books[index]['title']}'?")
    if confirm:
        books.pop(index)
        render_books(books)


def render_books(book_list):
    """Clear and re-render a given list of books."""
    for frame in book_rows:
        frame.destroy()
    book_rows.clear()

    for i, book in enumerate(book_list):
        # Find real index in master list (needed for delete when filtered)
        real_index = books.index(book)

        row_frame = tk.Frame(root, bg="white", relief="flat")
        row_frame.pack(pady=2, padx=20, fill="x")
        book_rows.append(row_frame)

        tk.Label(row_frame, text=book["title"],  font=("Helvetica", 11), width=15, anchor="w", bg="white").pack(side="left", padx=50)
        tk.Label(row_frame, text=book["author"], font=("Helvetica", 11), width=15, anchor="w", bg="white").pack(side="left", padx=50)
        tk.Label(row_frame, text=book["genre"],  font=("Helvetica", 11), width=10, anchor="w", bg="white").pack(side="left", padx=50)
        tk.Label(row_frame, text=book["status"], font=("Helvetica", 11), width=10, anchor="w", bg="white").pack(side="left", padx=50)
        tk.Label(row_frame, text="⭐" * int(book["rating"]), font=("Helvetica", 11), bg="white").pack(side="left", padx=50)

        # ── Delete button ──────────────────────────────────────────────
        tk.Button(
            row_frame, text="🗑 Delete",
            font=("Helvetica", 10), bg="#e74c3c", fg="white",
            relief="flat", cursor="hand2",
            command=lambda idx=real_index: delete_book(idx)   # ← capture real_index
        ).pack(side="left", padx=10)


def refresh_books():
    search_entry.delete(0, tk.END)
    search_entry.insert(0, "Search title or author...")
    search_entry.config(fg="gray")
    render_books(books)


def do_search():
    query = search_entry.get().strip().lower()
    if not query or query == "search title or author...":
        render_books(books)
        return
    filtered = [b for b in books
                if query in b["title"].lower() or query in b["author"].lower()]
    render_books(filtered)


def filter_by_status(status):
    filtered = [b for b in books if b["status"].lower() == status.lower()]
    render_books(filtered)


# ─────────────────────────── Menubar ───────────────────────────
menubar = tk.Menu(root)
menubar.add_command(label="Add Book", command=open_add_book_dialog)

view_menu   = tk.Menu(menubar, tearoff=0)
sort_options = tk.Menu(view_menu, tearoff=0)
sort_options.add_command(label="Title",  command=lambda: render_books(sorted(books, key=lambda b: b["title"].lower())))
sort_options.add_command(label="Author", command=lambda: render_books(sorted(books, key=lambda b: b["author"].lower())))
sort_options.add_command(label="Genre",  command=lambda: render_books(sorted(books, key=lambda b: b["genre"].lower())))
view_menu.add_cascade(label="Sort by", menu=sort_options)
view_menu.add_separator()
view_menu.add_command(label="Refresh", command=refresh_books)
menubar.add_cascade(label="View Books", menu=view_menu)

help_menu = tk.Menu(menubar, tearoff=0)
help_menu.add_command(label="📱 Contact on Telegram",
                      command=lambda: webbrowser.open("https://t.me/vannak_sreynich168"))
help_menu.add_separator()
help_menu.add_command(label="ℹ️ About",
                      command=lambda: messagebox.showinfo(
                          "About", "My Beloved Library\nVersion 1.0\n\nContact support via Telegram."))
menubar.add_cascade(label="Help & Support", menu=help_menu)

# ─────────────────────────── Header ────────────────────────────
header_frame = tk.Frame(root)
header_frame.pack(pady=20, padx=20, fill="x")

tk.Label(header_frame, text="Beloved \nLibrary", font=("Helvetica", 14), fg="blue").pack(side="left")

search_entry = tk.Entry(header_frame, font=("Helvetica", 12), width=30, fg="gray")
search_entry.insert(0, "Search title or author...")

def on_focus_in(e):
    if search_entry.get() == "Search title or author...":
        search_entry.delete(0, tk.END)
        search_entry.config(fg="black")

def on_focus_out(e):
    if not search_entry.get().strip():
        search_entry.insert(0, "Search title or author...")
        search_entry.config(fg="gray")

search_entry.bind("<FocusIn>",  on_focus_in)
search_entry.bind("<FocusOut>", on_focus_out)
search_entry.bind("<Return>",   lambda e: do_search())
search_entry.pack(side="left", padx=20)

tk.Button(header_frame, text="Search",        command=do_search).pack(side="left")
tk.Button(header_frame, text="All Books",     command=refresh_books).pack(side="left", padx=10)
tk.Button(header_frame, text="Read Books",    command=lambda: filter_by_status("Read")).pack(side="left", padx=10)
tk.Button(header_frame, text="Unread Books",  command=lambda: filter_by_status("Unread")).pack(side="left", padx=10)
# ── New Reading button ──────────────────────────────────────────
tk.Button(header_frame, text="Reading Books", command=lambda: filter_by_status("Reading")).pack(side="left", padx=10)

# ─────────────────────────── Column Headers ────────────────────
info_frame = tk.Frame(root)
info_frame.pack(pady=10, padx=20, fill="x")

for col in ["TITLE", "\t    AUTHOR", "\tGENRE", "       STATUS", "\tRATING"]:
    tk.Label(info_frame, text=col, font=("Helvetica", 12), fg="gray").pack(side="left", padx=50)

root.config(menu=menubar)
root.mainloop()