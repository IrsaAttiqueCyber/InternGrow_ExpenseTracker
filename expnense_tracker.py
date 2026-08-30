import customtkinter as ctk
from tkinter import ttk, messagebox
import db_manager
from datetime import datetime
import os
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

# Modern UI Theme Setup
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

# Theme Colors
COLOR_BG = "#1A1C1E"
COLOR_CARD = "#23262A"
COLOR_ACCENT = "#3B82F6"
COLOR_SUCCESS = "#10B981"
COLOR_DANGER = "#EF4444"
COLOR_TEXT_DIM = "#9CA3AF"


class ExpenseTrackerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Expense Tracker Pro")
        self.geometry("1150x720")
        self.minsize(1000, 650)
        self.configure(fg_color=COLOR_BG)

        self.current_user_id = None
        self.current_username = None
        self.selected_expense_id = None

        db_manager.initialize_database()
        self.show_login_screen()

    def clear_window(self):
        for widget in self.winfo_children():
            widget.destroy()

    # =========================================================
    # LOGIN SCREEN (Glassmorphism & Clean Card)
    # =========================================================
    def show_login_screen(self):
        self.clear_window()

        self.auth_frame = ctk.CTkFrame(self, corner_radius=20, fg_color=COLOR_CARD, border_width=1, border_color="#2D3139")
        self.auth_frame.place(relx=0.5, rely=0.5, anchor="center")

        title = ctk.CTkLabel(
            self.auth_frame,
            text="✨ Expense Tracker",
            font=ctk.CTkFont(size=26, weight="bold"),
            text_color="#FFFFFF"
        )
        title.pack(padx=40, pady=(35, 5))

        subtitle = ctk.CTkLabel(
            self.auth_frame,
            text="Manage your personal finances effortlessly",
            font=ctk.CTkFont(size=12),
            text_color=COLOR_TEXT_DIM
        )
        subtitle.pack(padx=40, pady=(0, 25))

        self.username_entry = ctk.CTkEntry(
            self.auth_frame, placeholder_text="Username", width=280, height=40, corner_radius=10
        )
        self.username_entry.pack(padx=40, pady=8)

        self.password_entry = ctk.CTkEntry(
            self.auth_frame, placeholder_text="Password", show="*", width=280, height=40, corner_radius=10
        )
        self.password_entry.pack(padx=40, pady=8)

        login_btn = ctk.CTkButton(
            self.auth_frame, text="Log In", width=280, height=42, corner_radius=10,
            fg_color=COLOR_ACCENT, hover_color="#2563EB", font=ctk.CTkFont(weight="bold"),
            command=self.handle_login
        )
        login_btn.pack(padx=40, pady=(20, 8))

        register_btn = ctk.CTkButton(
            self.auth_frame, text="Create New Account", width=280, height=38, corner_radius=10,
            fg_color="transparent", border_width=1, border_color=COLOR_ACCENT,
            text_color=COLOR_ACCENT, hover_color="#1E293B",
            command=self.handle_registration
        )
        register_btn.pack(padx=40, pady=(0, 35))

    def handle_login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showwarning("Input Required", "Please fill in all fields.")
            return

        success, user_id, msg = db_manager.login_user(username, password)
        if success:
            self.current_user_id = user_id
            self.current_username = msg
            self.show_dashboard_screen()
        else:
            messagebox.showerror("Authentication Failed", msg)

    def handle_registration(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showwarning("Input Required", "Please fill in all fields.")
            return

        success, msg = db_manager.register_user(username, password)
        if success:
            messagebox.showinfo("Success", msg)
        else:
            messagebox.showerror("Error", msg)

    # =========================================================
    # MAIN DASHBOARD (Sleek Sidebar & Cards Layout)
    # =========================================================
    def show_dashboard_screen(self):
        self.clear_window()

        # Left Sidebar
        sidebar = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color=COLOR_CARD)
        sidebar.pack(side="left", fill="y")

        brand_lbl = ctk.CTkLabel(
            sidebar, text="⚡ Dashboard", font=ctk.CTkFont(size=20, weight="bold"), text_color="#FFFFFF"
        )
        brand_lbl.pack(padx=20, pady=(25, 20), anchor="w")

        user_card = ctk.CTkFrame(sidebar, fg_color="#1A1C1E", corner_radius=10)
        user_card.pack(fill="x", padx=15, pady=(0, 20))

        user_lbl = ctk.CTkLabel(
            user_card, text=f"👤  {self.current_username}", font=ctk.CTkFont(size=13, weight="bold")
        )
        user_lbl.pack(padx=12, pady=10, anchor="w")

        logout_btn = ctk.CTkButton(
            sidebar, text="🚪  Logout", fg_color="transparent", text_color=COLOR_DANGER,
            hover_color="#2D1A1A", anchor="w", command=self.show_login_screen
        )
        logout_btn.pack(side="bottom", fill="x", padx=15, pady=20)

        # Main Workspace
        workspace = ctk.CTkFrame(self, fg_color="transparent")
        workspace.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        # Header Row (Stat Banner & Export Actions)
        top_bar = ctk.CTkFrame(workspace, fg_color="transparent")
        top_bar.pack(fill="x", pady=(0, 15))

        self.stat_card = ctk.CTkFrame(top_bar, fg_color=COLOR_CARD, corner_radius=12, border_width=1, border_color="#2D3139")
        self.stat_card.pack(side="left", padx=(0, 15), ipadx=10)

        lbl = ctk.CTkLabel(self.stat_card, text="TOTAL EXPENSES", font=ctk.CTkFont(size=10, weight="bold"), text_color=COLOR_TEXT_DIM)
        lbl.pack(padx=15, pady=(10, 0), anchor="w")

        self.total_val_lbl = ctk.CTkLabel(
            self.stat_card, text="$0.00", font=ctk.CTkFont(size=24, weight="bold"), text_color=COLOR_SUCCESS
        )
        self.total_val_lbl.pack(padx=15, pady=(0, 10), anchor="w")

        # Action Buttons
        btn_pdf = ctk.CTkButton(
            top_bar, text="📄 PDF Export", fg_color="#2D3139", hover_color="#3B82F6",
            height=38, corner_radius=8, command=self.export_to_pdf
        )
        btn_pdf.pack(side="right", padx=(5, 0))

        btn_excel = ctk.CTkButton(
            top_bar, text="📊 Excel Export", fg_color="#2D3139", hover_color="#10B981",
            height=38, corner_radius=8, command=self.export_to_excel
        )
        btn_excel.pack(side="right", padx=5)

        # Center Content Split
        content_split = ctk.CTkFrame(workspace, fg_color="transparent")
        content_split.pack(fill="both", expand=True)

        # Left Column: Add Entry, Search Bar, Table
        left_col = ctk.CTkFrame(content_split, fg_color="transparent")
        left_col.pack(side="left", fill="both", expand=True, padx=(0, 15))

        # Modern Form
        form_card = ctk.CTkFrame(left_col, fg_color=COLOR_CARD, corner_radius=12)
        form_card.pack(fill="x", pady=(0, 12), ipady=5)

        self.title_entry = ctk.CTkEntry(form_card, placeholder_text="Title (e.g. Groceries)", height=36, corner_radius=8)
        self.title_entry.grid(row=0, column=0, padx=10, pady=10, sticky="ew")

        self.amount_entry = ctk.CTkEntry(form_card, placeholder_text="Amount ($)", width=100, height=36, corner_radius=8)
        self.amount_entry.grid(row=0, column=1, padx=5, pady=10)

        self.category_opt = ctk.CTkOptionMenu(
            form_card, values=["Food", "Transport", "Utilities", "Entertainment", "Shopping", "Others"],
            height=36, corner_radius=8, fg_color="#2D3139", button_color=COLOR_ACCENT
        )
        self.category_opt.grid(row=0, column=2, padx=5, pady=10)

        add_btn = ctk.CTkButton(
            form_card, text="+ Add", width=80, height=36, corner_radius=8,
            fg_color=COLOR_ACCENT, hover_color="#2563EB", command=self.add_expense
        )
        add_btn.grid(row=0, column=3, padx=10, pady=10)

        form_card.grid_columnconfigure(0, weight=1)

        # Search & Table Controls
        search_card = ctk.CTkFrame(left_col, fg_color="transparent")
        search_card.pack(fill="x", pady=(0, 8))

        self.search_entry = ctk.CTkEntry(search_card, placeholder_text="🔍 Search entries...", height=34, corner_radius=8)
        self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

        search_btn = ctk.CTkButton(search_card, text="Search", width=70, height=34, corner_radius=8, fg_color="#2D3139", command=self.load_expenses)
        search_btn.pack(side="right")

        # Treeview Styling
        table_container = ctk.CTkFrame(left_col, fg_color=COLOR_CARD, corner_radius=12)
        table_container.pack(fill="both", expand=True)

        columns = ("ID", "Title", "Amount", "Category", "Date")
        self.tree = ttk.Treeview(table_container, columns=columns, show="headings", selectmode="browse")

        for col in columns:
            self.tree.heading(col, text=col.upper())
            self.tree.column(col, width=80 if col in ["ID", "Amount"] else 120, anchor="center" if col in ["ID", "Amount", "Date"] else "w")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview", background=COLOR_CARD, foreground="#FFFFFF", fieldbackground=COLOR_CARD,
            rowheight=32, borderwidth=0, font=("Segoe UI", 9)
        )
        style.configure("Treeview.Heading", background="#2D3139", foreground="#FFFFFF", relief="flat", font=("Segoe UI", 9, "bold"))
        style.map("Treeview", background=[("selected", COLOR_ACCENT)])

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.on_expense_select)

        del_btn = ctk.CTkButton(
            left_col, text="Delete Selected Entry", fg_color="transparent", text_color=COLOR_DANGER,
            hover_color="#2D1A1A", height=30, command=self.delete_expense
        )
        del_btn.pack(anchor="e", pady=(6, 0))

        # Right Column: Chart Panel
        right_col = ctk.CTkFrame(content_split, width=320, fg_color=COLOR_CARD, corner_radius=12)
        right_col.pack(side="right", fill="both", expand=False)

        chart_title = ctk.CTkLabel(right_col, text="Category Split", font=ctk.CTkFont(size=14, weight="bold"))
        chart_title.pack(pady=(15, 5))

        self.chart_container = ctk.CTkFrame(right_col, fg_color="transparent")
        self.chart_container.pack(fill="both", expand=True, padx=10, pady=10)

        self.load_expenses()

    # =========================================================
    # CORE LOGIC
    # =========================================================
    def add_expense(self):
        title = self.title_entry.get().strip()
        amount = self.amount_entry.get().strip()
        category = self.category_opt.get()
        date_str = datetime.now().strftime("%Y-%m-%d")

        if not title or not amount:
            messagebox.showwarning("Input Error", "Title and amount are required.")
            return

        try:
            db_manager.add_expense(self.current_user_id, title, float(amount), category, date_str)
            self.title_entry.delete(0, "end")
            self.amount_entry.delete(0, "end")
            self.load_expenses()
        except ValueError:
            messagebox.showerror("Value Error", "Amount must be a valid number.")

    def load_expenses(self):
        query = self.search_entry.get().strip() if hasattr(self, 'search_entry') else ""

        for row in self.tree.get_children():
            self.tree.delete(row)

        expenses = db_manager.fetch_expenses(self.current_user_id, query)
        total_spending = 0.0

        for item in expenses:
            exp_id, title, amount, category, date = item
            total_spending += amount
            self.tree.insert("", "end", values=(exp_id, title, f"${amount:.2f}", category, date))

        self.total_val_lbl.configure(text=f"${total_spending:,.2f}")
        self.update_chart()

    def on_expense_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            self.selected_expense_id = item['values'][0]

    def delete_expense(self):
        if not self.selected_expense_id:
            messagebox.showwarning("Selection Required", "Please select an entry to delete.")
            return

        db_manager.delete_expense(self.selected_expense_id)
        self.selected_expense_id = None
        self.load_expenses()

    def update_chart(self):
        for widget in self.chart_container.winfo_children():
            widget.destroy()

        data = db_manager.get_category_totals(self.current_user_id)
        if not data:
            empty_lbl = ctk.CTkLabel(self.chart_container, text="No expense data available", text_color=COLOR_TEXT_DIM)
            empty_lbl.pack(expand=True)
            return

        categories = [row[0] for row in data]
        amounts = [row[1] for row in data]

        # Matplotlib Dark Theme Sync
        fig, ax = plt.subplots(figsize=(3.2, 3.2), facecolor=COLOR_CARD)
        ax.set_facecolor(COLOR_CARD)

        colors = ['#3B82F6', '#10B981', '#F59E0B', '#EC4899', '#8B5CF6', '#64748B']
        wedges, texts, autotexts = ax.pie(
            amounts, labels=categories, autopct='%1.0f%%', startangle=140,
            colors=colors[:len(categories)], textprops=dict(color="#FFFFFF", fontsize=8)
        )

        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_weight('bold')

        plt.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=self.chart_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def export_to_excel(self):
        expenses = db_manager.fetch_expenses(self.current_user_id)
        if not expenses:
            messagebox.showwarning("Export Failed", "No records found.")
            return

        df = pd.DataFrame(expenses, columns=["ID", "Title", "Amount", "Category", "Date"])
        export_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exports")
        os.makedirs(export_dir, exist_ok=True)
        filepath = os.path.join(export_dir, "Expense_Report.xlsx")

        df.to_excel(filepath, index=False)
        messagebox.showinfo("Exported", f"Saved successfully:\n{filepath}")

    def export_to_pdf(self):
        expenses = db_manager.fetch_expenses(self.current_user_id)
        if not expenses:
            messagebox.showwarning("Export Failed", "No records found.")
            return

        export_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exports")
        os.makedirs(export_dir, exist_ok=True)
        filepath = os.path.join(export_dir, "Expense_Report.pdf")

        c = canvas.Canvas(filepath, pagesize=letter)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, 750, "Expense Tracker Statement")
        c.setFont("Helvetica", 10)
        c.drawString(50, 730, f"Generated: {datetime.now().strftime('%Y-%m-%d')} | User: {self.current_username}")

        y = 690
        c.setFont("Helvetica-Bold", 10)
        c.drawString(50, y, "Title")
        c.drawString(220, y, "Amount")
        c.drawString(320, y, "Category")
        c.drawString(450, y, "Date")
        c.line(50, y - 5, 550, y - 5)

        y -= 20
        c.setFont("Helvetica", 9)
        for exp in expenses:
            _, title, amount, category, date = exp
            c.drawString(50, y, str(title)[:22])
            c.drawString(220, y, f"${amount:.2f}")
            c.drawString(320, y, str(category))
            c.drawString(450, y, str(date))
            y -= 20
            if y < 50:
                c.showPage()
                y = 750

        c.save()
        messagebox.showinfo("Exported", f"Saved successfully:\n{filepath}")


if __name__ == "__main__":
    app = ExpenseTrackerApp()
    app.mainloop()