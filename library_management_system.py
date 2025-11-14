import tkinter as tk
from tkinter import messagebox, ttk

# ===================== BASE PAGE TEMPLATE =====================
class BasePage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller


# ===================== MAIN APPLICATION =====================
class LibrarySystem(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Library Management System")
        self.geometry("1000x650")
        self.resizable(False, False)

        # ===================== MEMORY DATABASE =====================
        # Books: {"B001": {"title": "", "author": "", "copies": 3}}
        self.books = {}

        # Members: {"M001": {"name": "", "type": ""}}
        self.members = {}

        # Issued Books:
        # {"B001": {"member_id": "M001", "issue_date": "", "return_date": ""}}
        self.issued_books = {}

        # ===================== PAGE CONTAINER =====================
        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)

        self.frames = {}

        # Register all pages (we will define them later)
        from_pages = (
            LoginPage, AdminHomePage, UserHomePage,
            SearchBookPage, IssueBookPage, ReturnBookPage,
            PayFinePage, AddBookPage, UpdateBookPage,
            AddMemberPage, UpdateMemberPage
        )

        for P in from_pages:
            frame = P(self.container, self)
            self.frames[P] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        # Show login page initially
        self.show_frame(LoginPage)

    # ===================== PAGE SWITCH FUNCTION =====================
    def show_frame(self, page):
        frame = self.frames[page]
        frame.tkraise()


# ===================== PLACEHOLDER PAGES (WILL BE FILLED LATER) =====================
class LoginPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        tk.Label(self, text="Library Management System", 
                 font=("Arial", 28, "bold")).pack(pady=40)

        frame = tk.Frame(self)
        frame.pack(pady=20)

        tk.Label(frame, text="Username:", font=("Arial", 14)).grid(row=0, column=0, padx=10, pady=10)
        tk.Label(frame, text="Password:", font=("Arial", 14)).grid(row=1, column=0, padx=10, pady=10)

        self.username_entry = tk.Entry(frame, font=("Arial", 14))
        self.password_entry = tk.Entry(frame, font=("Arial", 14), show="*")

        self.username_entry.grid(row=0, column=1, padx=10)
        self.password_entry.grid(row=1, column=1, padx=10)

        tk.Button(self, text="Login", font=("Arial", 16),
                  command=self.login).pack(pady=20)

    # ===================== LOGIN VALIDATION =====================
    def login(self):
        user = self.username_entry.get().strip()
        pwd = self.password_entry.get().strip()

        if user == "" or pwd == "":
            messagebox.showerror("Error", "All fields are required!")
            return

        # Hardcoded credentials
        if user == "admin" and pwd == "admin":
            self.controller.show_frame(AdminHomePage)

        elif user == "user" and pwd == "user":
            self.controller.show_frame(UserHomePage)

        else:
            messagebox.showerror("Invalid", "Wrong username or password!")


class AdminHomePage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        # ----- Title -----
        tk.Label(self, text="Admin Dashboard",
                 font=("Arial", 24, "bold")).pack(pady=20)

        # Main container for sections
        main_frame = tk.Frame(self)
        main_frame.pack(pady=10)

        # ======================= MAINTENANCE =======================
        tk.Label(main_frame, text="Maintenance",
                 font=("Arial", 18, "bold")).pack(pady=10)

        tk.Button(main_frame, text="Add Book", width=25,
                  command=lambda: controller.show_frame(AddBookPage)).pack(pady=5)

        tk.Button(main_frame, text="Update Book", width=25,
                  command=lambda: controller.show_frame(UpdateBookPage)).pack(pady=5)

        tk.Button(main_frame, text="Add Member", width=25,
                  command=lambda: controller.show_frame(AddMemberPage)).pack(pady=5)

        tk.Button(main_frame, text="Update Member", width=25,
                  command=lambda: controller.show_frame(UpdateMemberPage)).pack(pady=5)

        # ======================= REPORTS =======================
        tk.Label(main_frame, text="Reports",
                 font=("Arial", 18, "bold")).pack(pady=15)

        tk.Button(main_frame, text="View Books Report", width=25,
                  command=self.show_books_report).pack(pady=5)

        tk.Button(main_frame, text="View Members Report", width=25,
                  command=self.show_members_report).pack(pady=5)

        tk.Button(main_frame, text="View Issued Books Report", width=25,
                  command=self.show_issued_books_report).pack(pady=5)

        # ======================= TRANSACTIONS =======================
        tk.Label(main_frame, text="Transactions",
                 font=("Arial", 18, "bold")).pack(pady=15)

        tk.Button(main_frame, text="View All Transactions", width=25,
                  command=self.show_transactions).pack(pady=5)

        # ======================= LOGOUT =======================
        tk.Button(self, text="Logout", width=15,
                  command=lambda: controller.show_frame(LoginPage)).pack(pady=25)

    # =========================================================
    #                 REPORT FUNCTIONS
    # =========================================================

    def show_books_report(self):
        books = self.controller.app_data["books"]
        if not books:
            messagebox.showinfo("Books Report", "No books available.")
            return

        report = ""
        for b in books:
            report += (
                f"Book ID: {b['id']}\n"
                f"Title: {b['title']}\n"
                f"Author: {b['author']}\n"
                f"Copies: {b['copies']}\n\n"
            )

        messagebox.showinfo("Books Report", report)

    def show_members_report(self):
        members = self.controller.app_data["members"]
        if not members:
            messagebox.showinfo("Members Report", "No members available.")
            return

        report = ""
        for m in members:
            report += (
                f"Member ID: {m['id']}\n"
                f"Name: {m['name']}\n"
                f"Phone: {m['phone']}\n\n"
            )

        messagebox.showinfo("Members Report", report)

    def show_issued_books_report(self):
        issued = self.controller.app_data["issued"]
        if not issued:
            messagebox.showinfo("Issued Books Report", "No issued books.")
            return

        report = ""
        for i in issued:
            report += (
                f"Book ID: {i['book_id']}\n"
                f"Member ID: {i['member_id']}\n"
                f"Issue Date: {i['issue_date']}\n\n"
            )

        messagebox.showinfo("Issued Books Report", report)

    def show_transactions(self):
        transactions = self.controller.app_data["transactions"]
        if not transactions:
            messagebox.showinfo("Transactions", "No transactions available.")
            return

        report = ""
        for t in transactions:
            report += (
                f"Type: {t['type']}\n"
                f"Book ID: {t['book_id']}\n"
                f"Member ID: {t['member_id']}\n"
                f"Date: {t['date']}\n\n"
            )

        messagebox.showinfo("All Transactions", report)


class UserHomePage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        tk.Label(self, text="User Dashboard",
                 font=("Arial", 26, "bold")).pack(pady=30)

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=20)

        # ===================== BUTTONS FOR USER =====================
        tk.Button(btn_frame, text="Search Book", font=("Arial", 16), width=18,
                  command=lambda: controller.show_frame(SearchBookPage)).grid(row=0, column=0, padx=20, pady=10)

        tk.Button(btn_frame, text="Issue Book", font=("Arial", 16), width=18,
                  command=lambda: controller.show_frame(IssueBookPage)).grid(row=0, column=1, padx=20, pady=10)

        tk.Button(btn_frame, text="Return Book", font=("Arial", 16), width=18,
                  command=lambda: controller.show_frame(ReturnBookPage)).grid(row=1, column=0, padx=20, pady=10)

        tk.Button(btn_frame, text="Pay Fine", font=("Arial", 16), width=18,
                  command=lambda: controller.show_frame(PayFinePage)).grid(row=1, column=1, padx=20, pady=10)

        # ===================== LOGOUT =====================
        tk.Button(self, text="Logout", font=("Arial", 16), width=15,
                  command=lambda: controller.show_frame(LoginPage)).pack(pady=40)


class SearchBookPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        tk.Label(self, text="Search Books",
                 font=("Arial", 26, "bold")).pack(pady=30)

        form = tk.Frame(self)
        form.pack(pady=10)

        # ===================== INPUT FIELDS =====================
        tk.Label(form, text="Book ID:", font=("Arial", 14)).grid(row=0, column=0, padx=10, pady=5)
        tk.Label(form, text="Title:", font=("Arial", 14)).grid(row=1, column=0, padx=10, pady=5)
        tk.Label(form, text="Author:", font=("Arial", 14)).grid(row=2, column=0, padx=10, pady=5)

        self.book_id_entry = tk.Entry(form, font=("Arial", 14), width=25)
        self.title_entry = tk.Entry(form, font=("Arial", 14), width=25)
        self.author_entry = tk.Entry(form, font=("Arial", 14), width=25)

        self.book_id_entry.grid(row=0, column=1, padx=10)
        self.title_entry.grid(row=1, column=1, padx=10)
        self.author_entry.grid(row=2, column=1, padx=10)

        tk.Button(self, text="Search", font=("Arial", 16),
                  command=self.search_book).pack(pady=15)

        # ===================== RESULT TABLE =====================
        self.result_table = ttk.Treeview(self, columns=("ID", "Title", "Author", "Copies"), show="headings", height=8)
        self.result_table.pack(pady=20)

        self.result_table.heading("ID", text="Book ID")
        self.result_table.heading("Title", text="Title")
        self.result_table.heading("Author", text="Author")
        self.result_table.heading("Copies", text="Copies Available")

        self.result_table.column("ID", width=120)
        self.result_table.column("Title", width=250)
        self.result_table.column("Author", width=200)
        self.result_table.column("Copies", width=150)

        # ===================== BACK BUTTON =====================
        tk.Button(self, text="Back", font=("Arial", 16),
                  command=lambda: controller.show_frame(AdminHomePage)
                  ).pack(pady=20)

    # ===================== SEARCH FUNCTION =====================
    def search_book(self):
        book_id = self.book_id_entry.get().strip().lower()
        title = self.title_entry.get().strip().lower()
        author = self.author_entry.get().strip().lower()

        # Clear previous results
        for row in self.result_table.get_children():
            self.result_table.delete(row)

        if book_id == "" and title == "" and author == "":
            messagebox.showerror("Error", "Enter at least one field to search.")
            return

        books = self.controller.books
        found = False

        for b_id, data in books.items():
            if (book_id and book_id == b_id.lower()) or \
               (title and title in data["title"].lower()) or \
               (author and author in data["author"].lower()):

                self.result_table.insert("", tk.END,
                                         values=(b_id, data["title"], data["author"], data["copies"]))
                found = True

        if not found:
            messagebox.showinfo("No Results", "No books found matching your search.")


class IssueBookPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)

        tk.Label(self, text="Issue Book",
                 font=("Arial", 26, "bold")).pack(pady=30)

        form = tk.Frame(self)
        form.pack(pady=10)

        # ===================== INPUT FIELDS =====================
        tk.Label(form, text="Book ID:", font=("Arial", 14)).grid(row=0, column=0, padx=10, pady=10)
        tk.Label(form, text="Member ID:", font=("Arial", 14)).grid(row=1, column=0, padx=10, pady=10)
        tk.Label(form, text="Issue Date (DD/MM/YYYY):", font=("Arial", 14)).grid(row=2, column=0, padx=10, pady=10)

        self.book_id = tk.Entry(form, font=("Arial", 14), width=25)
        self.member_id = tk.Entry(form, font=("Arial", 14), width=25)
        self.issue_date = tk.Entry(form, font=("Arial", 14), width=25)

        self.book_id.grid(row=0, column=1)
        self.member_id.grid(row=1, column=1)
        self.issue_date.grid(row=2, column=1)

        tk.Button(self, text="Issue Book", font=("Arial", 16),
                  command=self.issue_book).pack(pady=20)

        tk.Button(self, text="Back", font=("Arial", 16),
                  command=lambda: controller.show_frame(AdminHomePage)).pack(pady=10)


    # ===================== ISSUE BOOK FUNCTION =====================
    def issue_book(self):
        book_id = self.book_id.get().strip()
        member_id = self.member_id.get().strip()
        issue_date = self.issue_date.get().strip()

        # ---------------- VALIDATION ----------------
        if book_id == "" or member_id == "" or issue_date == "":
            messagebox.showerror("Error", "All fields are required.")


class ReturnBookPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.controller = controller

        tk.Label(self, text="Return Book", font=("Arial", 20)).pack(pady=20)

        # Book ID
        tk.Label(self, text="Book ID:", font=("Arial", 12)).pack()
        self.book_id_entry = tk.Entry(self, width=30)
        self.book_id_entry.pack(pady=5)

        # Member ID
        tk.Label(self, text="Member ID:", font=("Arial", 12)).pack()
        self.member_id_entry = tk.Entry(self, width=30)
        self.member_id_entry.pack(pady=5)

        # Return Button
        tk.Button(
            self, text="Return Book", font=("Arial", 14),
            command=self.process_return
        ).pack(pady=20)

        tk.Button(
            self, text="Back", font=("Arial", 12),
            command=lambda: controller.show_frame(UserHomePage)
        ).pack(pady=10)


    # ===================== PROCESS RETURN =====================
    def process_return(self):
        book_id = self.book_id_entry.get().strip()
        member_id = self.member_id_entry.get().strip()

        # Validation
        if not book_id or not member_id:
            messagebox.showerror("Error", "All fields are required!")
            return

        # Check if this book was issued
        if book_id not in self.controller.issued_books:
            messagebox.showerror("Error", "This book was not issued!")
            return

        issued_info = self.controller.issued_books[book_id]

        if issued_info["member_id"] != member_id:
            messagebox.showerror("Error", "This book was not issued to this member!")
            return

        # Add the copy back
        self.controller.books[book_id]["copies"] += 1

        # Remove issued record
        del self.controller.issued_books[book_id]

        messagebox.showinfo("Success", "Book returned successfully!")

        # Clear fields
        self.book_id_entry.delete(0, tk.END)
        self.member_id_entry.delete(0, tk.END)



class PayFinePage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.controller = controller

        tk.Label(self, text="Pay Fine", font=("Arial", 18)).pack(pady=20)

        tk.Label(self, text="User ID:").pack()
        self.user_id_entry = tk.Entry(self)
        self.user_id_entry.pack()

        tk.Label(self, text="Amount to Pay (₹):").pack()
        self.amount_entry = tk.Entry(self)
        self.amount_entry.pack()

        tk.Button(self, text="Pay Fine", command=self.pay_fine).pack(pady=20)

        tk.Button(self, text="Back to User Home",
                  command=lambda: controller.show_frame(UserHomePage)).pack(pady=10)

    def pay_fine(self):
        user_id = self.user_id_entry.get()
        amount = self.amount_entry.get()

        if not user_id or not amount:
            messagebox.showerror("Error", "All fields are required!")
            return

        try:
            amount = float(amount)
        except:
            messagebox.showerror("Error", "Amount must be a number!")
            return

        # Just a simple confirmation (no fine database needed)
        messagebox.showinfo("Success", f"₹{amount} fine paid successfully by {user_id}!")

        self.user_id_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)


class AddBookPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.controller = controller

        tk.Label(self, text="Add New Book", font=("Arial", 18)).pack(pady=20)

        # --- Book ID ---
        tk.Label(self, text="Book ID:").pack()
        self.book_id_entry = tk.Entry(self)
        self.book_id_entry.pack()

        # --- Book Title ---
        tk.Label(self, text="Title:").pack()
        self.title_entry = tk.Entry(self)
        self.title_entry.pack()

        # --- Author ---
        tk.Label(self, text="Author:").pack()
        self.author_entry = tk.Entry(self)
        self.author_entry.pack()

        # --- Copies ---
        tk.Label(self, text="Number of Copies:").pack()
        self.copies_entry = tk.Entry(self)
        self.copies_entry.pack()

        tk.Button(self, text="Add Book", command=self.add_book).pack(pady=20)

        tk.Button(self, text="Back to Admin Home",
                  command=lambda: controller.show_frame(AdminHomePage)).pack(pady=10)

    def add_book(self):
        book_id = self.book_id_entry.get()
        title = self.title_entry.get()
        author = self.author_entry.get()
        copies = self.copies_entry.get()

        if not book_id or not title or not author or not copies:
            messagebox.showerror("Error", "All fields are required!")
            return

        # Ensure copies is a number
        try:
            copies = int(copies)
        except:
            messagebox.showerror("Error", "Copies must be a number!")
            return

        # Check if book already exists
        for book in self.controller.books.values():
            if book_id in self.controller.books:
                messagebox.showerror("Error", "Book ID already exists!")
                return

        # Add book to dictionary
        self.controller.books[book_id] = {
            "title": title,
            "author": author,
            "copies": copies
        }

        messagebox.showinfo("Success", "Book added successfully!")

        # Clear fields
        self.book_id_entry.delete(0, tk.END)
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.copies_entry.delete(0, tk.END)


class UpdateBookPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.controller = controller

        tk.Label(self, text="Update Book Details", font=("Arial", 18)).pack(pady=20)

        # --- Book ID to update ---
        tk.Label(self, text="Enter Book ID:").pack()
        self.book_id_entry = tk.Entry(self)
        self.book_id_entry.pack()

        tk.Button(self, text="Search Book", command=self.search_book).pack(pady=10)

        # Fields to update
        self.title_label = tk.Label(self, text="New Title:")
        self.title_entry = tk.Entry(self)

        self.author_label = tk.Label(self, text="New Author:")
        self.author_entry = tk.Entry(self)

        self.copies_label = tk.Label(self, text="New Copies:")
        self.copies_entry = tk.Entry(self)

        tk.Button(self, text="Update Book", command=self.update_book).pack(pady=10)

        tk.Button(self, text="Back to Admin Home",
                  command=lambda: controller.show_frame(AdminHomePage)).pack(pady=10)

    def search_book(self):
        book_id = self.book_id_entry.get()

        if book_id not in self.controller.books:
            messagebox.showerror("Error", "Book ID not found!")
            return

        book = self.controller.books[book_id]

        # Display fields and pre-fill details
        self.title_label.pack()
        self.title_entry.pack()
        self.title_entry.delete(0, tk.END)
        self.title_entry.insert(0, book["title"])

        self.author_label.pack()
        self.author_entry.pack()
        self.author_entry.delete(0, tk.END)
        self.author_entry.insert(0, book["author"])

        self.copies_label.pack()
        self.copies_entry.pack()
        self.copies_entry.delete(0, tk.END)
        self.copies_entry.insert(0, book["copies"])

    def update_book(self):
        book_id = self.book_id_entry.get()

        if book_id not in self.controller.books:
            messagebox.showerror("Error", "Book not found!")
            return

        title = self.title_entry.get()
        author = self.author_entry.get()
        copies = self.copies_entry.get()

        if not title or not author or not copies:
            messagebox.showerror("Error", "All fields must be filled!")
            return

        try:
            copies = int(copies)
        except:
            messagebox.showerror("Error", "Copies must be a number!")
            return

        # Update the data
        self.controller.books[book_id] = {
            "title": title,
            "author": author,
            "copies": copies
        }

        messagebox.showinfo("Success", "Book updated successfully!")


class AddMemberPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.controller = controller

        tk.Label(self, text="Add New Member", font=("Arial", 18)).pack(pady=20)

        # --- Member ID ---
        tk.Label(self, text="Member ID:").pack()
        self.member_id_entry = tk.Entry(self)
        self.member_id_entry.pack()

        # --- Name ---
        tk.Label(self, text="Name:").pack()
        self.name_entry = tk.Entry(self)
        self.name_entry.pack()

        # --- Member Type ---
        tk.Label(self, text="Member Type (Student/Teacher):").pack()
        self.type_entry = tk.Entry(self)
        self.type_entry.pack()

        tk.Button(self, text="Add Member", command=self.add_member).pack(pady=20)

        tk.Button(self, text="Back to Admin Home",
                  command=lambda: controller.show_frame(AdminHomePage)).pack(pady=10)

    def add_member(self):
        member_id = self.member_id_entry.get()
        name = self.name_entry.get()
        m_type = self.type_entry.get()

        if not member_id or not name or not m_type:
            messagebox.showerror("Error", "All fields are required!")
            return

        # Check if member already exists
        if member_id in self.controller.members:
            messagebox.showerror("Error", "Member ID already exists!")
            return

        # Add member
        self.controller.members[member_id] = {
            "name": name,
            "type": m_type
        }

        messagebox.showinfo("Success", "Member added successfully!")

        # Clear fields
        self.member_id_entry.delete(0, tk.END)
        self.name_entry.delete(0, tk.END)
        self.type_entry.delete(0, tk.END)


class UpdateMemberPage(BasePage):
    def __init__(self, parent, controller):
        super().__init__(parent, controller)
        self.controller = controller

        tk.Label(self, text="Update Member Details", font=("Arial", 18)).pack(pady=20)

        # --- Member ID Search ---
        tk.Label(self, text="Enter Member ID:").pack()
        self.member_id_entry = tk.Entry(self)
        self.member_id_entry.pack()

        tk.Button(self, text="Search Member", command=self.search_member).pack(pady=10)

        # Fields to update (initially hidden)
        self.name_label = tk.Label(self, text="New Name:")
        self.name_entry = tk.Entry(self)

        self.type_label = tk.Label(self, text="New Member Type (Student/Teacher):")
        self.type_entry = tk.Entry(self)

        tk.Button(self, text="Update Member", command=self.update_member).pack(pady=10)

        tk.Button(self, text="Back to Admin Home",
                  command=lambda: controller.show_frame(AdminHomePage)).pack(pady=10)

    def search_member(self):
        member_id = self.member_id_entry.get()

        if member_id not in self.controller.members:
            messagebox.showerror("Error", "Member ID not found!")
            return

        member = self.controller.members[member_id]

        # Display fields and pre-fill values
        self.name_label.pack()
        self.name_entry.pack()
        self.name_entry.delete(0, tk.END)
        self.name_entry.insert(0, member["name"])

        self.type_label.pack()
        self.type_entry.pack()
        self.type_entry.delete(0, tk.END)
        self.type_entry.insert(0, member["type"])

    def update_member(self):
        member_id = self.member_id_entry.get()

        if member_id not in self.controller.members:
            messagebox.showerror("Error", "Member not found!")
            return

        new_name = self.name_entry.get()
        new_type = self.type_entry.get()

        if not new_name or not new_type:
            messagebox.showerror("Error", "All fields must be filled!")
            return

        # Update the member
        self.controller.members[member_id] = {
            "name": new_name,
            "type": new_type
        }

        messagebox.showinfo("Success", "Member updated successfully!")



# ===================== RUN APPLICATION =====================
if __name__ == "__main__":
    app = LibrarySystem()
    app.mainloop()