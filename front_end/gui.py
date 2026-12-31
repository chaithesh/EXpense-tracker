
import tkinter as tk
from tkinter import ttk, messagebox


class ExpenseTrackerApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("1050x700")
        self.root.minsize(850, 600)

        self.root.configure(bg="#F4F6F9")

        self.create_styles()
        self.create_header()
        self.create_dashboard()
        self.create_expense_section()

    # ---------------- STYLES ----------------

    def create_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground="#263238",
            rowheight=35,
            fieldbackground="white",
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#E9EEF5",
            foreground="#263238",
            font=("Arial", 10, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#DCEBFF")],
            foreground=[("selected", "#172337")]
        )

    # ---------------- HEADER ----------------

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg="#172337",
            height=90
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Expense Tracker",
            font=("Arial", 23, "bold"),
            fg="white",
            bg="#172337"
        ).pack(side="left", padx=30, pady=25)

        tk.Label(
            header,
            text="PERSONAL FINANCE MANAGER",
            font=("Arial", 9),
            fg="#AFC0D5",
            bg="#172337"
        ).pack(side="right", padx=30)

    # ---------------- DASHBOARD ----------------

    def create_dashboard(self):

        dashboard = tk.Frame(
            self.root,
            bg="#F4F6F9"
        )

        dashboard.pack(fill="x", padx=25, pady=20)

        self.total_label = self.create_card(
            dashboard,
            "Total Expenses",
            "₹ 0"
        )

        self.count_label = self.create_card(
            dashboard,
            "Total Transactions",
            "0"
        )

        self.category_label = self.create_card(
            dashboard,
            "Categories",
            "0"
        )

    def create_card(self, parent, title, value):

        card = tk.Frame(
            parent,
            bg="white",
            padx=25,
            pady=18,
            highlightbackground="#E1E6ED",
            highlightthickness=1
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=8
        )

        tk.Label(
            card,
            text=title,
            font=("Arial", 10),
            fg="#718096",
            bg="white"
        ).pack(anchor="w")

        value_label = tk.Label(
            card,
            text=value,
            font=("Arial", 22, "bold"),
            fg="#172337",
            bg="white"
        )

        value_label.pack(anchor="w", pady=(8, 0))

        return value_label

    # ---------------- EXPENSE SECTION ----------------

    def create_expense_section(self):

        section = tk.Frame(
            self.root,
            bg="white",
            padx=20,
            pady=20
        )

        section.pack(
            fill="both",
            expand=True,
            padx=33,
            pady=(0, 25)
        )

        # Heading

        top = tk.Frame(section, bg="white")
        top.pack(fill="x", pady=(0, 20))

        tk.Label(
            top,
            text="All Expenses",
            font=("Arial", 17, "bold"),
            bg="white",
            fg="#172337"
        ).pack(side="left")

        tk.Button(
            top,
            text="+ Add Expense",
            bg="#2563EB",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            padx=15,
            pady=9,
            cursor="hand2",
            command=self.open_add_form
        ).pack(side="right")

        # Table

        columns = ("id", "title", "amount", "category", "date")

        self.expense_table = ttk.Treeview(
            section,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        self.expense_table.heading("id", text="ID")
        self.expense_table.heading("title", text="TITLE")
        self.expense_table.heading("amount", text="AMOUNT")
        self.expense_table.heading("category", text="CATEGORY")
        self.expense_table.heading("date", text="DATE")

        self.expense_table.column("id", width=60, anchor="center")
        self.expense_table.column("title", width=220)
        self.expense_table.column("amount", width=120, anchor="center")
        self.expense_table.column("category", width=160, anchor="center")
        self.expense_table.column("date", width=150, anchor="center")

        self.expense_table.pack(fill="both", expand=True)

        # Action buttons

        actions = tk.Frame(section, bg="white")
        actions.pack(fill="x", pady=(15, 0))

        tk.Button(
            actions,
            text="Update Selected",
            bg="#E9A23B",
            fg="white",
            relief="flat",
            padx=15,
            pady=9,
            command=self.open_update_form
        ).pack(side="left", padx=(0, 10))

        tk.Button(
            actions,
            text="Delete Selected",
            bg="#DC3545",
            fg="white",
            relief="flat",
            padx=15,
            pady=9,
            command=self.delete_selected
        ).pack(side="left")

        tk.Button(
            actions,
            text="Refresh",
            bg="#64748B",
            fg="white",
            relief="flat",
            padx=15,
            pady=9,
            command=self.load_expenses
        ).pack(side="right")

        tk.Button(
            actions,
            text="Category Summary",
            bg="#16866A",
            fg="white",
            relief="flat",
            padx=15,
            pady=9,
            command=self.show_category_summary
        ).pack(side="right", padx=10)

    # ---------------- ADD FORM ----------------

    def open_add_form(self):

        self.open_expense_form("Add Expense")

    # ---------------- UPDATE FORM ----------------

    def open_update_form(self):

        selected = self.expense_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select an expense to update."
            )
            return

        expense_id = self.expense_table.item(
            selected[0]
        )["values"][0]

        # TODO: Retrieve the expense using expense_id
        # and pass its existing values to the form.

        self.open_expense_form(
            "Update Expense",
            expense_id=expense_id
        )

    # ---------------- COMMON FORM ----------------

    def open_expense_form(self, title, expense_id=None):

        form = tk.Toplevel(self.root)
        form.title(title)
        form.geometry("400x430")
        form.configure(bg="white")
        form.resizable(False, False)
        form.transient(self.root)
        form.grab_set()

        tk.Label(
            form,
            text=title,
            font=("Arial", 19, "bold"),
            bg="white",
            fg="#172337"
        ).pack(pady=20)

        fields = {}

        for field in ["Title", "Amount", "Category", "Date"]:

            tk.Label(
                form,
                text=field,
                bg="white",
                font=("Arial", 10, "bold")
            ).pack(anchor="w", padx=35, pady=(8, 3))

            entry = tk.Entry(
                form,
                font=("Arial", 11),
                relief="solid",
                bd=1
            )

            entry.pack(
                fill="x",
                padx=35,
                ipady=7
            )

            fields[field] = entry

        # TODO: For update, populate fields with existing values.

        def save():

            title_value = fields["Title"].get().strip()
            amount_value = fields["Amount"].get().strip()
            category_value = fields["Category"].get().strip()
            date_value = fields["Date"].get().strip()

            if not all([
                title_value,
                amount_value,
                category_value,
                date_value
            ]):
                messagebox.showwarning(
                    "Missing Fields",
                    "Please fill all fields."
                )
                return

            # TODO: Connect this to add_expense()
            # or update_expense(), depending on expense_id.

            messagebox.showinfo(
                "Form Submitted",
                "Next step: connect this form to SQLite."
            )

        tk.Button(
            form,
            text="Save Changes",
            bg="#2563EB",
            fg="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            pady=10,
            command=save
        ).pack(fill="x", padx=35, pady=25)

    # ---------------- DELETE ----------------

    def delete_selected(self):

        selected = self.expense_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select an expense to delete."
            )
            return

        expense_id = self.expense_table.item(
            selected[0]
        )["values"][0]

        # TODO: Call your delete function using expense_id.

        messagebox.showinfo(
            "Selected Expense",
            f"Selected expense ID: {expense_id}"
        )

    # ---------------- REFRESH ----------------

    def load_expenses(self):

        # TODO: Fetch expenses from SQLite.
        # Clear existing rows and insert fetched records.

        pass

    # ---------------- CATEGORY SUMMARY ----------------

    def show_category_summary(self):

        # TODO: Connect your category_data() function.

        messagebox.showinfo(
            "Category Summary",
            "Connect your category summary function here."
        )


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":

    root = tk.Tk()

    app = ExpenseTrackerApp(root)

    root.mainloop()
