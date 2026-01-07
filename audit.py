"""
==========================================================================
SISTEM AUDIT KEUANGAN DENGAN INPUT MANUAL (BISA DIKETIK)
FINANCIAL AUDIT SYSTEM WITH MANUAL INPUT (TYPING ENABLED)
==========================================================================
"""

import json
import os
import tkinter as tk
from datetime import datetime, timedelta
from tkinter import filedialog, messagebox, scrolledtext, ttk
from typing import Dict, List, Optional

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ==========================================================================
# KELAS SISTEM AUDIT DENGAN INPUT MANUAL
# ==========================================================================
class AuditSystemWithManualInput:
    def __init__(self, language="id"):
        self.language = language
        self.data = None
        self.results = {}
        self.input_history = []
        self.setup_language()

    def setup_language(self):
        """Setup multi-language texts"""
        self.texts = {
            "id": {
                "app_title": "SISTEM AUDIT KEUANGAN - INPUT MANUAL",
                "load_data": "📂 Muat Data CSV",
                "manual_input": "⌨️ Input Manual",
                "create_sample": "🎲 Buat Data Sample",
                "analyze": "🔍 Analisis Data",
                "create_chart": "📊 Buat Grafik",
                "save_results": "💾 Simpan Hasil",
                "reset": "🔄 Reset",
                "exit": "🚪 Keluar",
                "input_title": "INPUT DATA TRANSAKSI MANUAL",
                "input_date": "Tanggal Transaksi:",
                "input_amount": "Jumlah Transaksi:",
                "input_category": "Kategori Transaksi:",
                "input_description": "Deskripsi/Keterangan:",
                "input_vendor": "Vendor/Penerima:",
                "input_payment_method": "Metode Pembayaran:",
                "input_department": "Departemen:",
                "input_add": "➕ Tambah Data",
                "input_add_multiple": "➕➕ Tambah Banyak",
                "input_clear": "🧹 Bersihkan Form",
                "input_save": "💾 Simpan ke CSV",
                "input_load": "📂 Load dari CSV",
                "input_total": "Total Data Input:",
                "input_quick_add": "Tambah Cepat:",
                "quick_add_amounts": [
                    "50,000",
                    "100,000",
                    "500,000",
                    "1,000,000",
                    "5,000,000",
                ],
                "quick_add_categories": [
                    "Makanan",
                    "Transportasi",
                    "Internet",
                    "Listrik",
                    "Sewa",
                ],
                "quick_add_vendors": [
                    "Toko A",
                    "Toko B",
                    "Online Shop",
                    "Bank",
                    "Pemerintah",
                ],
                "validation_date": "Format tanggal: DD/MM/YYYY atau YYYY-MM-DD",
                "validation_amount": "Masukkan angka (contoh: 1500000 atau 1,500,000)",
                "validation_required": "Field ini wajib diisi",
                "date_format": "DD/MM/YYYY",
                "today": "Hari ini",
                "yesterday": "Kemarin",
                "last_week": "7 hari lalu",
                "category_options": [
                    "Penjualan",
                    "Pembelian",
                    "Gaji & Upah",
                    "Operasional",
                    "Transportasi",
                    "Komunikasi",
                    "Utilitas",
                    "Pajak",
                    "Perlengkapan",
                    "Pemeliharaan",
                    "Lain-lain",
                ],
                "payment_methods": [
                    "Tunai",
                    "Transfer Bank",
                    "Kartu Kredit",
                    "Debit",
                    "E-Wallet",
                    "Cek",
                    "Giro",
                ],
                "departments": [
                    "Keuangan",
                    "Penjualan",
                    "Pemasaran",
                    "Operasional",
                    "SDM",
                    "IT",
                    "Produksi",
                    "Gudang",
                ],
                "history_title": "RIWAYAT INPUT",
                "no_history": "Belum ada data input",
                "stats_title": "STATISTIK INPUT",
                "stats_total": "Total Transaksi",
                "stats_sum": "Total Nilai",
                "stats_avg": "Rata-rata",
                "stats_today": "Hari Ini",
                "success_add": "Data berhasil ditambahkan!",
                "error_add": "Gagal menambahkan data",
                "success_save": "Data berhasil disimpan ke CSV!",
                "error_save": "Gagal menyimpan data",
                "currency": "Rp",
                "decimal_separator": ",",
                "thousand_separator": ".",
                "date_separator": "/",
                "template_food": "Makan Siang Kantor",
                "template_fuel": "Bensin Mobil",
                "template_internet": "Internet Bulanan",
                "template_electricity": "Listrik",
                "template_salary": "Gaji Karyawan",
                "template_restaurant": "Restoran",
                "template_gas_station": "SPBU",
                "template_provider": "Provider",
                "template_pln": "PLN",
                "template_employee": "Karyawan",
                "template_lunch": "Makan siang tim",
                "template_monthly_fuel": "Isi bensin bulanan",
                "template_internet_bill": "Tagihan internet",
                "template_electricity_bill": "Tagihan listrik",
                "template_monthly_salary": "Gaji bulanan",
                "template_use": "Gunakan",
                "template_label": "Template Transaksi Cepat",
                "column_no": "No",
                "column_date": "Tanggal",
                "column_amount": "Jumlah",
                "column_category": "Kategori",
                "column_description": "Deskripsi",
                "column_vendor": "Vendor",
                "column_payment_method": "Metode Bayar",
                "column_department": "Departemen",
                "date_format_desc": "Format tanggal: DD/MM/YYYY atau YYYY-MM-DD",
                "amount_format_desc": "Masukkan angka (contoh: 1500000 atau 1,500,000)",
                "no_data_message": "Belum ada data input",
                "category_distribution": "Distribusi Kategori:",
                "ready_message": "Ready - Start by adding transactions",
                "form_cleared": "Formulir dibersihkan",
                "form_cleared_en": "Form cleared",
                "template_applied": "Template diterapkan",
                "template_applied_en": "Template applied",
                "transaction_added": "Transaksi ditambahkan",
                "transaction_added_en": "Transaction added",
                "transaction_deleted": "Transaksi dihapus",
                "transaction_deleted_en": "Transaction deleted",
                "transaction_duplicated": "Transaksi diduplikasi",
                "transaction_duplicated_en": "Transaction duplicated",
                "transaction_edited": "Transaksi diedit",
                "transaction_edited_en": "Transaction edited",
                "csv_saved": "Data disimpan ke CSV",
                "csv_saved_en": "Data saved to CSV",
                "csv_load_failed": "Gagal memuat CSV",
                "csv_load_failed_en": "Failed to load CSV",
                "csv_save_failed": "Gagal menyimpan",
                "csv_save_failed_en": "Failed to save",
                "sample_created": "Data sampel dibuat",
                "sample_created_en": "Sample data created",
                "sample_failed": "Gagal membuat sampel",
                "sample_failed_en": "Failed to create sample",
                "analysis_completed": "Analisis selesai",
                "analysis_completed_en": "Analysis completed",
                "chart_created": "Grafik berhasil dibuat",
                "chart_created_en": "Chart created successfully",
                "results_saved": "Hasil disimpan",
                "results_saved_en": "Results saved",
                "app_reset": "Aplikasi direset",
                "app_reset_en": "Application reset",
                # Terjemahan kategori transaksi
                "sales": "Penjualan",
                "purchase": "Pembelian",
                "salary_wages": "Gaji & Upah",
                "operational": "Operasional",
                "transportation": "Transportasi",
                "communication": "Komunikasi",
                "utilities": "Utilitas",
                "tax": "Pajak",
                "supplies": "Perlengkapan",
                "maintenance": "Pemeliharaan",
                "miscellaneous": "Lain-lain",
                # Terjemahan metode pembayaran
                "cash": "Tunai",
                "bank_transfer": "Transfer Bank",
                "credit_card": "Kartu Kredit",
                "debit": "Debit",
                "e_wallet": "E-Wallet",
                "check": "Cek",
                "giro": "Giro",
                # Terjemahan departemen
                "finance": "Keuangan",
                "sales_dept": "Penjualan",
                "marketing": "Pemasaran",
                "operations": "Operasional",
                "hr": "SDM",
                "it": "IT",
                "production": "Produksi",
                "warehouse": "Gudang",
            },
            "en": {
                "app_title": "FINANCIAL AUDIT SYSTEM - MANUAL INPUT",
                "load_data": "📂 Load CSV Data",
                "manual_input": "⌨️ Manual Input",
                "create_sample": "🎲 Create Sample Data",
                "analyze": "🔍 Analyze Data",
                "create_chart": "📊 Create Charts",
                "save_results": "💾 Save Results",
                "reset": "🔄 Reset",
                "exit": "🚪 Exit",
                "input_title": "MANUAL TRANSACTION INPUT",
                "input_date": "Transaction Date:",
                "input_amount": "Transaction Amount:",
                "input_category": "Transaction Category:",
                "input_description": "Description/Notes:",
                "input_vendor": "Vendor/Recipient:",
                "input_payment_method": "Payment Method:",
                "input_department": "Department:",
                "input_add": "➕ Add Data",
                "input_add_multiple": "➕➕ Add Multiple",
                "input_clear": "🧹 Clear Form",
                "input_save": "💾 Save to CSV",
                "input_load": "📂 Load from CSV",
                "input_total": "Total Input Data:",
                "input_quick_add": "Quick Add:",
                "quick_add_amounts": [
                    "50,000",
                    "100,000",
                    "500,000",
                    "1,000,000",
                    "5,000,000",
                ],
                "quick_add_categories": [
                    "Food",
                    "Transportation",
                    "Internet",
                    "Electricity",
                    "Rent",
                ],
                "quick_add_vendors": [
                    "Store A",
                    "Store B",
                    "Online Shop",
                    "Bank",
                    "Government",
                ],
                "validation_date": "Date format: DD/MM/YYYY or YYYY-MM-DD",
                "validation_amount": "Enter amount (example: 1500000 or 1,500,000)",
                "validation_required": "This field is required",
                "date_format": "DD/MM/YYYY",
                "today": "Today",
                "yesterday": "Yesterday",
                "last_week": "7 days ago",
                "category_options": [
                    "Sales",
                    "Purchase",
                    "Salary & Wages",
                    "Operational",
                    "Transportation",
                    "Communication",
                    "Utilities",
                    "Tax",
                    "Supplies",
                    "Maintenance",
                    "Miscellaneous",
                ],
                "payment_methods": [
                    "Cash",
                    "Bank Transfer",
                    "Credit Card",
                    "Debit Card",
                    "E-Wallet",
                    "Check",
                    "Giro",
                ],
                "departments": [
                    "Finance",
                    "Sales",
                    "Marketing",
                    "Operations",
                    "HR",
                    "IT",
                    "Production",
                    "Warehouse",
                ],
                "history_title": "INPUT HISTORY",
                "no_history": "No input data yet",
                "stats_title": "INPUT STATISTICS",
                "stats_total": "Total Transactions",
                "stats_sum": "Total Amount",
                "stats_avg": "Average",
                "stats_today": "Today",
                "success_add": "Data added successfully!",
                "error_add": "Failed to add data",
                "success_save": "Data saved to CSV successfully!",
                "error_save": "Failed to save data",
                "currency": "$",
                "decimal_separator": ".",
                "thousand_separator": ",",
                "date_separator": "/",
                "template_food": "Office Lunch",
                "template_fuel": "Car Fuel",
                "template_internet": "Monthly Internet",
                "template_electricity": "Electricity",
                "template_salary": "Employee Salary",
                "template_restaurant": "Restaurant",
                "template_gas_station": "Gas Station",
                "template_provider": "Provider",
                "template_pln": "PLN",
                "template_employee": "Employee",
                "template_lunch": "Team lunch",
                "template_monthly_fuel": "Monthly fuel refill",
                "template_internet_bill": "Internet bill",
                "template_electricity_bill": "Electricity bill",
                "template_monthly_salary": "Monthly salary",
                "template_use": "Use",
                "template_label": "Quick Transaction Templates",
                "column_no": "No",
                "column_date": "Date",
                "column_amount": "Amount",
                "column_category": "Category",
                "column_description": "Description",
                "column_vendor": "Vendor",
                "column_payment_method": "Payment Method",
                "column_department": "Department",
                "date_format_desc": "Date format: DD/MM/YYYY or YYYY-MM-DD",
                "amount_format_desc": "Enter amount (example: 1500000 or 1,500,000)",
                "no_data_message": "No input data yet",
                "category_distribution": "Category Distribution:",
                "ready_message": "Ready - Start by adding transactions",
                "form_cleared": "Form cleared",
                "form_cleared_en": "Form cleared",
                "template_applied": "Template applied",
                "template_applied_en": "Template applied",
                "transaction_added": "Transaction added",
                "transaction_added_en": "Transaction added",
                "transaction_deleted": "Transaction deleted",
                "transaction_deleted_en": "Transaction deleted",
                "transaction_duplicated": "Transaction duplicated",
                "transaction_duplicated_en": "Transaction duplicated",
                "transaction_edited": "Transaction edited",
                "transaction_edited_en": "Transaction edited",
                "csv_saved": "Data saved to CSV",
                "csv_saved_en": "Data saved to CSV",
                "csv_load_failed": "Failed to load CSV",
                "csv_load_failed_en": "Failed to load CSV",
                "csv_save_failed": "Failed to save",
                "csv_save_failed_en": "Failed to save",
                "sample_created": "Sample data created",
                "sample_created_en": "Sample data created",
                "sample_failed": "Failed to create sample",
                "sample_failed_en": "Failed to create sample",
                "analysis_completed": "Analysis completed",
                "analysis_completed_en": "Analysis completed",
                "chart_created": "Chart created successfully",
                "chart_created_en": "Chart created successfully",
                "results_saved": "Results saved",
                "results_saved_en": "Results saved",
                "app_reset": "Application reset",
                "app_reset_en": "Application reset",
                # Terjemahan kategori transaksi
                "sales": "Sales",
                "purchase": "Purchase",
                "salary_wages": "Salary & Wages",
                "operational": "Operational",
                "transportation": "Transportation",
                "communication": "Communication",
                "utilities": "Utilities",
                "tax": "Tax",
                "supplies": "Supplies",
                "maintenance": "Maintenance",
                "miscellaneous": "Miscellaneous",
                # Terjemahan metode pembayaran
                "cash": "Cash",
                "bank_transfer": "Bank Transfer",
                "credit_card": "Credit Card",
                "debit": "Debit",
                "e_wallet": "E-Wallet",
                "check": "Check",
                "giro": "Giro",
                # Terjemahan departemen
                "finance": "Finance",
                "sales_dept": "Sales",
                "marketing": "Marketing",
                "operations": "Operations",
                "hr": "HR",
                "it": "IT",
                "production": "Production",
                "warehouse": "Warehouse",
            },
        }

        # Template data that will change with language
        self.templates_data = {
            "id": [
                {
                    "name": "Makan Siang Kantor",
                    "amount": "75,000",
                    "category": "Makanan",
                    "vendor": "Restoran",
                    "desc": "Makan siang tim",
                },
                {
                    "name": "Bensin Mobil",
                    "amount": "500,000",
                    "category": "Transportasi",
                    "vendor": "SPBU",
                    "desc": "Isi bensin bulanan",
                },
                {
                    "name": "Internet Bulanan",
                    "amount": "350,000",
                    "category": "Komunikasi",
                    "vendor": "Provider",
                    "desc": "Tagihan internet",
                },
                {
                    "name": "Listrik",
                    "amount": "1,200,000",
                    "category": "Utilitas",
                    "vendor": "PLN",
                    "desc": "Tagihan listrik",
                },
                {
                    "name": "Gaji Karyawan",
                    "amount": "5,000,000",
                    "category": "Gaji & Upah",
                    "vendor": "Karyawan",
                    "desc": "Gaji bulanan",
                },
            ],
            "en": [
                {
                    "name": "Office Lunch",
                    "amount": "75,000",
                    "category": "Food",
                    "vendor": "Restaurant",
                    "desc": "Team lunch",
                },
                {
                    "name": "Car Fuel",
                    "amount": "500,000",
                    "category": "Transportation",
                    "vendor": "Gas Station",
                    "desc": "Monthly fuel refill",
                },
                {
                    "name": "Monthly Internet",
                    "amount": "350,000",
                    "category": "Communication",
                    "vendor": "Provider",
                    "desc": "Internet bill",
                },
                {
                    "name": "Electricity",
                    "amount": "1,200,000",
                    "category": "Utilities",
                    "vendor": "PLN",
                    "desc": "Electricity bill",
                },
                {
                    "name": "Employee Salary",
                    "amount": "5,000,000",
                    "category": "Salary & Wages",
                    "vendor": "Employee",
                    "desc": "Monthly salary",
                },
            ],
        }

    def get_templates(self):
        """Get templates for current language"""
        return self.templates_data.get(self.language, self.templates_data["id"])

    def t(self, key):
        """Get text in current language"""
        return self.texts[self.language].get(key, key)

    def format_number(self, number):
        """Format number according to language"""
        try:
            num = float(number)
            if self.language == "id":
                # Indonesian format: 1.000.000,50
                return (
                    f"{num:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
                )
            else:
                # English format: 1,000,000.50
                return f"{num:,.2f}"
        except:
            return str(number)

    def parse_number(self, text):
        """Parse number from formatted text"""
        try:
            if self.language == "id":
                # Remove thousand separators and convert decimal separator
                text = text.replace(".", "").replace(",", ".")
            else:
                # Remove thousand separators
                text = text.replace(",", "")
            return float(text)
        except:
            return 0.0

    def format_date(self, date_str):
        """Format date to standard format"""
        try:
            # Try different date formats
            formats = ["%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y", "%m/%d/%Y"]
            for fmt in formats:
                try:
                    dt = datetime.strptime(date_str, fmt)
                    return dt.strftime("%Y-%m-%d")
                except:
                    continue
            return date_str
        except:
            return date_str

    def add_transaction(self, transaction_data: Dict) -> tuple:
        """Add a transaction to data"""
        try:
            # Validate required fields
            if not all(k in transaction_data for k in ["date", "amount", "category"]):
                return False, "Missing required fields"

            # Parse amount
            amount = self.parse_number(str(transaction_data["amount"]))
            if amount == 0:
                return False, "Invalid amount"

            # Format date
            date = self.format_date(transaction_data["date"])

            # Create transaction dict
            transaction = {
                "Tanggal": date,
                "Jumlah": amount,
                "Kategori": transaction_data["category"],
                "Deskripsi": transaction_data.get("description", ""),
                "Vendor": transaction_data.get("vendor", ""),
                "Metode_Bayar": transaction_data.get("payment_method", ""),
                "Departemen": transaction_data.get("department", ""),
            }

            # Add to input history
            self.input_history.append(transaction)

            # Create or update DataFrame
            if self.data is None:
                self.data = pd.DataFrame([transaction])
            else:
                self.data = pd.concat(
                    [self.data, pd.DataFrame([transaction])], ignore_index=True
                )

            return True, self.t("success_add")

        except Exception as e:
            return False, f"{self.t('error_add')}: {str(e)}"

    def add_multiple_transactions(self, transactions: List[Dict]) -> tuple:
        """Add multiple transactions at once"""
        try:
            success_count = 0
            error_messages = []

            for trans in transactions:
                success, message = self.add_transaction(trans)
                if success:
                    success_count += 1
                else:
                    error_messages.append(message)

            if success_count > 0:
                return True, f"Added {success_count} transactions successfully"
            else:
                return False, "No transactions were added"

        except Exception as e:
            return False, f"Error adding multiple transactions: {str(e)}"

    def get_input_stats(self) -> Dict:
        """Get statistics of input data"""
        if not self.input_history:
            return {}

        total = len(self.input_history)
        total_amount = sum(t["Jumlah"] for t in self.input_history)
        avg_amount = total_amount / total if total > 0 else 0

        # Count by category
        categories = {}
        for trans in self.input_history:
            cat = trans["Kategori"]
            categories[cat] = categories.get(cat, 0) + 1

        # Today's transactions
        today = datetime.now().date()
        today_count = sum(
            1
            for t in self.input_history
            if datetime.strptime(t["Tanggal"], "%Y-%m-%d").date() == today
        )

        return {
            "total_transactions": total,
            "total_amount": total_amount,
            "average_amount": avg_amount,
            "today_count": today_count,
            "categories": categories,
        }

    def save_input_to_csv(self, filepath: str) -> tuple:
        """Save input data to CSV file"""
        try:
            if self.data is not None and len(self.data) > 0:
                self.data.to_csv(filepath, index=False, encoding="utf-8")
                return True, self.t("success_save")
            else:
                return False, self.t("no_history")
        except Exception as e:
            return False, f"{self.t('error_save')}: {str(e)}"

    def load_from_csv(self, filepath: str) -> tuple:
        """Load data from CSV file"""
        try:
            self.data = pd.read_csv(filepath, encoding="utf-8")

            # Convert input history
            self.input_history = self.data.to_dict("records")

            return True, f"Loaded {len(self.data)} transactions from CSV"
        except Exception as e:
            return False, f"Error loading CSV: {str(e)}"

    def create_sample_data(self, count: int = 20) -> tuple:
        """Create sample transaction data"""
        try:
            transactions = []

            for i in range(count):
                # Generate random date within last 30 days
                days_ago = np.random.randint(0, 30)
                date = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")

                # Generate random amount (lognormal distribution)
                amount = np.random.lognormal(10, 1.5)

                # Random category
                categories = self.t("category_options")
                category = np.random.choice(categories)

                # Random description
                descriptions = [
                    f"Transaction {i + 1}",
                    f"Payment for services",
                    f"Purchase order",
                    f"Monthly bill",
                    f"Expense report",
                ]
                description = np.random.choice(descriptions)

                # Random vendor
                vendors = self.t("quick_add_vendors")
                vendor = np.random.choice(vendors)

                # Random payment method
                methods = self.t("payment_methods")
                method = np.random.choice(methods)

                # Random department
                depts = self.t("departments")
                dept = np.random.choice(depts)

                transaction = {
                    "date": date,
                    "amount": round(amount, 2),
                    "category": category,
                    "description": description,
                    "vendor": vendor,
                    "payment_method": method,
                    "department": dept,
                }

                transactions.append(transaction)

            # Add all transactions
            success, message = self.add_multiple_transactions(transactions)
            return success, message

        except Exception as e:
            return False, f"Error creating sample data: {str(e)}"


# ==========================================================================
# GUI DENGAN INPUT MANUAL YANG BISA DIKETIK
# ==========================================================================
class ManualInputAuditGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Financial Audit System - Manual Input")

        # Set window size
        self.root.geometry("1200x800")
        self.root.minsize(1000, 600)

        # Initialize system
        self.system = AuditSystemWithManualInput(language="id")
        self.current_lang = "id"

        # Variables for input
        self.input_vars = {}
        self.quick_add_buttons = []
        self.template_widgets = []  # Untuk menyimpan widget template
        self.form_buttons = []  # Untuk menyimpan tombol form
        self.control_buttons = {}  # Untuk menyimpan tombol kontrol
        self.hint_labels = {}  # Untuk menyimpan label hint
        self.combo_widgets = {}  # Untuk menyimpan combo boxes

        # Setup UI
        self.setup_styles()
        self.create_widgets()

        # Initial status
        self.update_status("Ready - Start by adding transactions")

        # Handle window close
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

        # Center window
        self.center_window()

        # Bind Enter key to add data
        self.root.bind("<Return>", lambda e: self.add_transaction())

    def center_window(self):
        """Center the window"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def setup_styles(self):
        """Setup custom styles"""
        self.style = ttk.Style()

        # Configure colors
        self.colors = {
            "bg": "#f8f9fa",
            "fg": "#212529",
            "primary": "#007bff",
            "secondary": "#6c757d",
            "success": "#28a745",
            "danger": "#dc3545",
            "warning": "#ffc107",
            "info": "#17a2b8",
            "light": "#f8f9fa",
            "dark": "#343a40",
        }

        # Configure root
        self.root.configure(bg=self.colors["bg"])

    def create_widgets(self):
        """Create all widgets"""
        # Main container
        main_container = ttk.Frame(self.root, padding="10")
        main_container.pack(fill=tk.BOTH, expand=True)

        # Header
        self.create_header(main_container)

        # Main content area
        content_frame = ttk.Frame(main_container)
        content_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))

        # Left panel - Input form
        self.create_input_panel(content_frame)

        # Right panel - History and stats
        self.create_history_panel(content_frame)

        # Bottom panel - Controls
        self.create_control_panel(main_container)

        # Status bar
        self.create_status_bar(main_container)

    def create_header(self, parent):
        """Create header with title and language selector"""
        header_frame = ttk.Frame(parent)
        header_frame.pack(fill=tk.X)

        # Title
        self.title_label = ttk.Label(
            header_frame,
            text=self.system.t("app_title"),
            font=("Arial", 18, "bold"),
            foreground=self.colors["primary"],
        )
        self.title_label.pack(side=tk.LEFT)

        # Language selector
        lang_frame = ttk.Frame(header_frame)
        lang_frame.pack(side=tk.RIGHT)

        ttk.Label(lang_frame, text="🌐", font=("Arial", 14)).pack(
            side=tk.LEFT, padx=(0, 5)
        )

        self.lang_var = tk.StringVar(value="id")
        lang_combo = ttk.Combobox(
            lang_frame,
            textvariable=self.lang_var,
            values=["id", "en"],
            state="readonly",
            width=8,
        )
        lang_combo.pack(side=tk.LEFT)
        lang_combo.bind("<<ComboboxSelected>>", self.change_language)

    def create_input_panel(self, parent):
        """Create input form panel"""
        input_panel = ttk.Frame(parent)
        input_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        # Input form frame
        self.form_frame = ttk.LabelFrame(
            input_panel, text=self.system.t("input_title"), padding=15
        )
        self.form_frame.pack(fill=tk.BOTH, expand=True)

        # Create form rows
        rows = [
            ("date", self.system.t("input_date"), "entry", 0),
            ("amount", self.system.t("input_amount"), "entry", 1),
            ("category", self.system.t("input_category"), "combo", 2),
            ("description", self.system.t("input_description"), "entry", 3),
            ("vendor", self.system.t("input_vendor"), "entry", 4),
            ("payment_method", self.system.t("input_payment_method"), "combo", 5),
            ("department", self.system.t("input_department"), "combo", 6),
        ]

        for field_id, label_text, field_type, row in rows:
            # Label
            label = ttk.Label(self.form_frame, text=label_text, font=("Arial", 10))
            label.grid(row=row, column=0, sticky=tk.W, pady=5, padx=(0, 10))

            # Field
            if field_type == "entry":
                var = tk.StringVar()
                if field_id == "date":
                    var.set(datetime.now().strftime("%d/%m/%Y"))
                    entry = ttk.Entry(self.form_frame, textvariable=var, width=25)
                    # Add date helper buttons
                    date_frame = ttk.Frame(self.form_frame)
                    date_frame.grid(row=row, column=2, sticky=tk.W, padx=(5, 0))

                    ttk.Button(
                        date_frame,
                        text=self.system.t("today"),
                        command=lambda: self.set_today(),
                    ).pack(side=tk.LEFT, padx=2)
                    ttk.Button(
                        date_frame,
                        text=self.system.t("yesterday"),
                        command=lambda: self.set_yesterday(),
                    ).pack(side=tk.LEFT, padx=2)

                elif field_id == "amount":
                    entry = ttk.Entry(self.form_frame, textvariable=var, width=25)
                    # Add quick amount buttons
                    amount_frame = ttk.Frame(self.form_frame)
                    amount_frame.grid(row=row, column=2, sticky=tk.W, padx=(5, 0))

                    amounts = self.system.t("quick_add_amounts")
                    for amt in amounts:
                        btn = ttk.Button(
                            amount_frame,
                            text=amt,
                            command=lambda a=amt: self.set_amount(a),
                        )
                        btn.pack(side=tk.LEFT, padx=2)
                        self.quick_add_buttons.append(btn)

                else:
                    entry = ttk.Entry(self.form_frame, textvariable=var, width=30)

            elif field_type == "combo":
                var = tk.StringVar()
                if field_id == "category":
                    options = self.system.t("category_options")
                    entry = ttk.Combobox(
                        self.form_frame,
                        textvariable=var,
                        values=options,
                        state="normal",
                        width=28,
                    )
                    entry.set(options[0] if options else "")
                    self.combo_widgets["category"] = entry

                    # Add quick category buttons
                    cat_frame = ttk.Frame(self.form_frame)
                    cat_frame.grid(row=row, column=2, sticky=tk.W, padx=(5, 0))

                    categories = self.system.t("quick_add_categories")
                    for cat in categories[:3]:  # Show first 3
                        btn = ttk.Button(
                            cat_frame,
                            text=cat,
                            command=lambda c=cat: self.set_category(c),
                        )
                        btn.pack(side=tk.LEFT, padx=2)
                        self.quick_add_buttons.append(btn)

                elif field_id == "payment_method":
                    options = self.system.t("payment_methods")
                    entry = ttk.Combobox(
                        self.form_frame,
                        textvariable=var,
                        values=options,
                        state="readonly",
                        width=28,
                    )
                    entry.set(options[0] if options else "")
                    self.combo_widgets["payment_method"] = entry

                elif field_id == "department":
                    options = self.system.t("departments")
                    entry = ttk.Combobox(
                        self.form_frame,
                        textvariable=var,
                        values=options,
                        state="readonly",
                        width=28,
                    )
                    entry.set(options[0] if options else "")
                    self.combo_widgets["department"] = entry

            entry.grid(row=row, column=1, sticky=tk.W, pady=5)
            self.input_vars[field_id] = var

            # Add validation hint for some fields
            if field_id == "date":
                hint = ttk.Label(
                    self.form_frame,
                    text=self.system.t("date_format_desc"),
                    font=("Arial", 8),
                    foreground="gray",
                )
                hint.grid(row=row, column=3, sticky=tk.W, padx=(10, 0), pady=5)
                self.hint_labels["date"] = hint

            elif field_id == "amount":
                hint = ttk.Label(
                    self.form_frame,
                    text=self.system.t("amount_format_desc"),
                    font=("Arial", 8),
                    foreground="gray",
                )
                hint.grid(row=row, column=3, sticky=tk.W, padx=(10, 0), pady=5)
                self.hint_labels["amount"] = hint

        # Form buttons
        self.button_frame = ttk.Frame(self.form_frame)
        self.button_frame.grid(row=7, column=0, columnspan=4, pady=20)

        # Clear existing form buttons
        self.form_buttons.clear()

        # Create form buttons
        buttons = [
            (self.system.t("input_add"), self.add_transaction, "success"),
            (
                self.system.t("input_add_multiple"),
                self.add_multiple_transactions,
                "primary",
            ),
            (self.system.t("input_clear"), self.clear_form, "warning"),
        ]

        for text, command, style in buttons:
            btn = ttk.Button(self.button_frame, text=text, command=command)
            btn.pack(side=tk.LEFT, padx=5)
            self.form_buttons.append(btn)

    def create_history_panel(self, parent):
        """Create history and statistics panel"""
        history_panel = ttk.Frame(parent)
        history_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Notebook for tabs
        self.history_notebook = ttk.Notebook(history_panel)
        self.history_notebook.pack(fill=tk.BOTH, expand=True)

        # Tab 1: Input History
        self.create_history_tab()

        # Tab 2: Statistics
        self.create_stats_tab()

        # Tab 3: Quick Templates
        self.create_templates_tab()

    def create_history_tab(self):
        """Create history tab"""
        history_tab = ttk.Frame(self.history_notebook)
        self.history_notebook.add(history_tab, text=self.system.t("history_title"))

        # Treeview for history
        columns = (
            self.system.t("column_no"),
            self.system.t("column_date"),
            self.system.t("column_amount"),
            self.system.t("column_category"),
            self.system.t("column_description"),
            self.system.t("column_vendor"),
        )
        self.history_tree = ttk.Treeview(
            history_tab, columns=columns, show="headings", height=15
        )

        # Configure columns
        col_widths = [40, 80, 100, 100, 150, 100]
        for col, width in zip(columns, col_widths):
            self.history_tree.heading(col, text=col)
            self.history_tree.column(col, width=width)

        # Scrollbars
        scroll_y = ttk.Scrollbar(
            history_tab, orient=tk.VERTICAL, command=self.history_tree.yview
        )
        self.history_tree.configure(yscrollcommand=scroll_y.set)

        scroll_x = ttk.Scrollbar(
            history_tab, orient=tk.HORIZONTAL, command=self.history_tree.xview
        )
        self.history_tree.configure(xscrollcommand=scroll_x.set)

        # Layout
        self.history_tree.grid(row=0, column=0, sticky="nsew")
        scroll_y.grid(row=0, column=1, sticky="ns")
        scroll_x.grid(row=1, column=0, sticky="ew")

        # Configure grid
        history_tab.grid_rowconfigure(0, weight=1)
        history_tab.grid_columnconfigure(0, weight=1)

        # Double click to edit
        self.history_tree.bind("<Double-1>", self.edit_selected_transaction)

        # Right-click menu
        self.history_tree.bind("<Button-3>", self.show_history_context_menu)

    def create_stats_tab(self):
        """Create statistics tab"""
        stats_tab = ttk.Frame(self.history_notebook)
        self.history_notebook.add(stats_tab, text=self.system.t("stats_title"))

        # Stats display
        self.stats_text = scrolledtext.ScrolledText(
            stats_tab, wrap=tk.WORD, font=("Consolas", 10), height=20
        )
        self.stats_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.stats_text.insert("1.0", self.system.t("no_data_message"))
        self.stats_text.configure(state="disabled")

    def create_templates_tab(self):
        """Create quick templates tab"""
        self.templates_tab = ttk.Frame(self.history_notebook)
        self.history_notebook.add(self.templates_tab, text="Templates")

        # This will be populated by update_templates()
        self.templates_frame = None
        self.update_templates()

    def update_templates(self):
        """Update templates display based on current language"""
        # Clear existing widgets
        if self.templates_frame:
            self.templates_frame.destroy()
            self.template_widgets.clear()

        # Create new templates frame
        templates_label = self.system.t("template_label")
        self.templates_frame = ttk.LabelFrame(
            self.templates_tab, text=templates_label, padding=15
        )
        self.templates_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Get templates for current language
        templates = self.system.get_templates()

        # Create template widgets
        for i, template in enumerate(templates):
            frame = ttk.Frame(self.templates_frame)
            frame.pack(fill=tk.X, pady=5)
            self.template_widgets.append(frame)

            # Template info
            info = (
                f"{template['name']}: {self.system.t('currency')} {template['amount']}"
            )
            label = ttk.Label(frame, text=info, font=("Arial", 10))
            label.pack(side=tk.LEFT, padx=(0, 10))

            # Use button
            button_text = self.system.t("template_use")
            button = ttk.Button(
                frame,
                text=button_text,
                command=lambda t=template: self.apply_template(t),
            )
            button.pack(side=tk.RIGHT)

    def create_control_panel(self, parent):
        """Create control panel with action buttons"""
        self.control_frame = ttk.Frame(parent)
        self.control_frame.pack(fill=tk.X, pady=(10, 0))

        # Clear existing control buttons
        self.control_buttons.clear()

        # Action buttons - store in list for easy updating
        self.action_configs = [
            ("load_data", self.load_csv),
            ("create_sample", self.create_sample),
            ("analyze", self.analyze_data),
            ("create_chart", self.create_chart),
            ("input_save", self.save_input_csv),
            ("input_load", self.load_input_csv),
            ("save_results", self.save_results),
            ("reset", self.reset_app),
        ]

        for key, command in self.action_configs:
            text = self.system.t(key)
            btn = ttk.Button(self.control_frame, text=text, command=command)
            btn.pack(side=tk.LEFT, padx=5)
            self.control_buttons[key] = btn

            # Store reference to analyze button
            if key == "analyze":
                self.analyze_btn = btn
            elif key == "create_chart":
                self.chart_btn = btn

    def create_status_bar(self, parent):
        """Create status bar"""
        self.status_bar = ttk.Frame(parent, relief=tk.SUNKEN)
        self.status_bar.pack(fill=tk.X, pady=(10, 0))

        # Status label
        self.status_label = ttk.Label(self.status_bar, text="")
        self.status_label.pack(side=tk.LEFT, padx=10, pady=3)

        # Counter label
        self.counter_label = ttk.Label(
            self.status_bar, text=f"{self.system.t('input_total')} 0"
        )
        self.counter_label.pack(side=tk.RIGHT, padx=10, pady=3)

    def change_language(self, event=None):
        """Change application language"""
        lang = self.lang_var.get()
        if lang != self.current_lang:
            self.current_lang = lang
            self.system.language = lang

            # Update UI texts
            self.update_ui_texts()
            self.update_history_display()
            self.update_stats()
            self.update_templates()  # Update templates
            self.update_status(
                f"Language changed to {'Indonesian' if lang == 'id' else 'English'}"
            )

    def update_ui_texts(self):
        """Update all UI texts"""
        # Update title
        self.title_label.config(text=self.system.t("app_title"))

        # Update form frame title
        self.form_frame.config(text=self.system.t("input_title"))

        # Update form labels
        for row in range(7):
            for col in range(4):
                widget = self.form_frame.grid_slaves(row=row, column=col)
                if widget:
                    widget = widget[0]
                    if isinstance(widget, ttk.Label):
                        # Update label texts based on position
                        if col == 0:
                            labels = [
                                self.system.t("input_date"),
                                self.system.t("input_amount"),
                                self.system.t("input_category"),
                                self.system.t("input_description"),
                                self.system.t("input_vendor"),
                                self.system.t("input_payment_method"),
                                self.system.t("input_department"),
                            ]
                            if row < len(labels):
                                widget.config(text=labels[row])

        # Update form buttons
        for i, btn in enumerate(self.form_buttons):
            if i == 0:
                btn.config(text=self.system.t("input_add"))
            elif i == 1:
                btn.config(text=self.system.t("input_add_multiple"))
            elif i == 2:
                btn.config(text=self.system.t("input_clear"))

        # Update control buttons
        for key, btn in self.control_buttons.items():
            btn.config(text=self.system.t(key))

        # Update history notebook tabs
        self.history_notebook.tab(0, text=self.system.t("history_title"))
        self.history_notebook.tab(1, text=self.system.t("stats_title"))
        self.history_notebook.tab(2, text="Templates")

        # Update counter
        self.update_counter()

        # Update quick add buttons text
        self.update_quick_add_buttons()

        # Update hint labels
        self.update_hint_labels()

        # Update history tree columns
        self.update_history_columns()

        # Update combo boxes
        self.update_combo_boxes()

    def update_combo_boxes(self):
        """Update combo boxes values"""
        # Update category combo
        if "category" in self.combo_widgets:
            category_combo = self.combo_widgets["category"]
            current_value = category_combo.get()
            new_options = self.system.t("category_options")
            category_combo["values"] = new_options

            # Try to maintain current selection or set to first option
            if current_value in new_options:
                category_combo.set(current_value)
            elif new_options:
                category_combo.set(new_options[0])

        # Update payment method combo
        if "payment_method" in self.combo_widgets:
            payment_combo = self.combo_widgets["payment_method"]
            current_value = payment_combo.get()
            new_options = self.system.t("payment_methods")
            payment_combo["values"] = new_options

            if current_value in new_options:
                payment_combo.set(current_value)
            elif new_options:
                payment_combo.set(new_options[0])

        # Update department combo
        if "department" in self.combo_widgets:
            dept_combo = self.combo_widgets["department"]
            current_value = dept_combo.get()
            new_options = self.system.t("departments")
            dept_combo["values"] = new_options

            if current_value in new_options:
                dept_combo.set(current_value)
            elif new_options:
                dept_combo.set(new_options[0])

    def update_hint_labels(self):
        """Update hint labels text"""
        if "date" in self.hint_labels:
            self.hint_labels["date"].config(text=self.system.t("date_format_desc"))
        if "amount" in self.hint_labels:
            self.hint_labels["amount"].config(text=self.system.t("amount_format_desc"))

    def update_history_columns(self):
        """Update history tree column headers"""
        columns = [
            self.system.t("column_no"),
            self.system.t("column_date"),
            self.system.t("column_amount"),
            self.system.t("column_category"),
            self.system.t("column_description"),
            self.system.t("column_vendor"),
        ]

        for i, col in enumerate(columns):
            self.history_tree.heading(f"#{i + 1}", text=col)

    def update_quick_add_buttons(self):
        """Update quick add buttons text"""
        # Update category quick add buttons
        categories = self.system.t("quick_add_categories")
        cat_frame = self.form_frame.grid_slaves(row=2, column=2)
        if cat_frame:
            cat_frame = cat_frame[0]
            for i, btn in enumerate(cat_frame.winfo_children()):
                if i < len(categories[:3]):  # Only first 3 categories
                    btn.config(text=categories[i])

        # Update amount quick add buttons
        amounts = self.system.t("quick_add_amounts")
        amount_frame = self.form_frame.grid_slaves(row=1, column=2)
        if amount_frame:
            amount_frame = amount_frame[0]
            for i, btn in enumerate(amount_frame.winfo_children()):
                if i < len(amounts):
                    btn.config(text=amounts[i])

        # Update date buttons
        date_frame = self.form_frame.grid_slaves(row=0, column=2)
        if date_frame:
            date_frame = date_frame[0]
            buttons = date_frame.winfo_children()
            if len(buttons) >= 2:
                buttons[0].config(text=self.system.t("today"))
                buttons[1].config(text=self.system.t("yesterday"))

    def update_status(self, message):
        """Update status bar"""
        self.status_label.config(text=f"📌 {message}")
        self.root.update_idletasks()

    def update_counter(self):
        """Update counter label"""
        count = len(self.system.input_history) if self.system.input_history else 0
        self.counter_label.config(text=f"{self.system.t('input_total')} {count}")

    def update_history_display(self):
        """Update history treeview"""
        # Clear tree
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)

        # Add history items
        for i, trans in enumerate(self.system.input_history, 1):
            values = (
                i,
                trans["Tanggal"],
                f"{self.system.t('currency')} {self.system.format_number(trans['Jumlah'])}",
                trans["Kategori"],
                trans["Deskripsi"],
                trans["Vendor"],
            )
            self.history_tree.insert("", "end", values=values)

    def update_stats(self):
        """Update statistics display"""
        stats = self.system.get_input_stats()

        self.stats_text.configure(state="normal")
        self.stats_text.delete("1.0", tk.END)

        if not stats:
            self.stats_text.insert("1.0", self.system.t("no_data_message"))
        else:
            stats_text = f"{'=' * 50}\n"
            stats_text += f"{self.system.t('stats_title').upper()}\n"
            stats_text += f"{'=' * 50}\n\n"

            stats_text += (
                f"{self.system.t('stats_total')}: {stats['total_transactions']}\n"
            )
            stats_text += f"{self.system.t('stats_sum')}: {self.system.t('currency')} {self.system.format_number(stats['total_amount'])}\n"
            stats_text += f"{self.system.t('stats_avg')}: {self.system.t('currency')} {self.system.format_number(stats['average_amount'])}\n"
            stats_text += f"{self.system.t('stats_today')}: {stats['today_count']}\n\n"

            if stats["categories"]:
                category_label = self.system.t("category_distribution")
                stats_text += f"{category_label}\n"
                stats_text += "-" * 30 + "\n"
                for cat, count in stats["categories"].items():
                    percentage = (count / stats["total_transactions"]) * 100
                    stats_text += f"{cat}: {count} ({percentage:.1f}%)\n"

            self.stats_text.insert("1.0", stats_text)

        self.stats_text.configure(state="disabled")

    # ==========================================================================
    # FORM HELPER FUNCTIONS
    # ==========================================================================

    def set_today(self):
        """Set date to today"""
        self.input_vars["date"].set(datetime.now().strftime("%d/%m/%Y"))

    def set_yesterday(self):
        """Set date to yesterday"""
        yesterday = datetime.now() - timedelta(days=1)
        self.input_vars["date"].set(yesterday.strftime("%d/%m/%Y"))

    def set_amount(self, amount):
        """Set amount from quick add button"""
        self.input_vars["amount"].set(amount)

    def set_category(self, category):
        """Set category from quick add button"""
        self.input_vars["category"].set(category)

    def clear_form(self):
        """Clear all form fields"""
        for var in self.input_vars.values():
            var.set("")

        # Reset to defaults
        self.input_vars["date"].set(datetime.now().strftime("%d/%m/%Y"))
        self.input_vars["category"].set(self.system.t("category_options")[0])
        self.input_vars["payment_method"].set(self.system.t("payment_methods")[0])
        self.input_vars["department"].set(self.system.t("departments")[0])

        status_key = "form_cleared_en" if self.current_lang == "en" else "form_cleared"
        self.update_status(self.system.t(status_key))

    def apply_template(self, template):
        """Apply template to form"""
        self.input_vars["amount"].set(template["amount"])
        self.input_vars["category"].set(template["category"])
        self.input_vars["vendor"].set(template["vendor"])
        self.input_vars["description"].set(template["desc"])
        status_key = (
            "template_applied_en" if self.current_lang == "en" else "template_applied"
        )
        self.update_status(f"{self.system.t(status_key)} '{template['name']}'")

    # ==========================================================================
    # TRANSACTION FUNCTIONS
    # ==========================================================================

    def validate_input(self):
        """Validate form input"""
        errors = []

        error_messages = {
            "id": {
                "date_required": "Tanggal harus diisi",
                "amount_required": "Jumlah harus diisi",
                "amount_positive": "Jumlah harus lebih dari 0",
                "amount_invalid": "Format jumlah tidak valid",
                "category_required": "Kategori harus diisi",
            },
            "en": {
                "date_required": "Date is required",
                "amount_required": "Amount is required",
                "amount_positive": "Amount must be greater than 0",
                "amount_invalid": "Invalid amount format",
                "category_required": "Category is required",
            },
        }

        msgs = error_messages[self.current_lang]

        # Check required fields
        if not self.input_vars["date"].get().strip():
            errors.append(msgs["date_required"])

        if not self.input_vars["amount"].get().strip():
            errors.append(msgs["amount_required"])
        else:
            # Validate amount format
            try:
                amount = self.system.parse_number(self.input_vars["amount"].get())
                if amount <= 0:
                    errors.append(msgs["amount_positive"])
            except:
                errors.append(msgs["amount_invalid"])

        if not self.input_vars["category"].get().strip():
            errors.append(msgs["category_required"])

        return errors

    def add_transaction(self):
        """Add a single transaction from form"""
        # Validate input
        errors = self.validate_input()
        if errors:
            title = (
                "Validasi Error" if self.current_lang == "id" else "Validation Error"
            )
            messagebox.showerror(title, "\n".join(errors))
            return

        # Create transaction data
        transaction = {
            "date": self.input_vars["date"].get(),
            "amount": self.input_vars["amount"].get(),
            "category": self.input_vars["category"].get(),
            "description": self.input_vars["description"].get(),
            "vendor": self.input_vars["vendor"].get(),
            "payment_method": self.input_vars["payment_method"].get(),
            "department": self.input_vars["department"].get(),
        }

        # Add to system
        success, message = self.system.add_transaction(transaction)

        if success:
            # Update UI
            self.update_history_display()
            self.update_stats()
            self.update_counter()

            # Enable analysis buttons
            if len(self.system.input_history) > 0:
                self.analyze_btn.config(state="normal")
                self.chart_btn.config(state="normal")

            # Clear form (optional)
            # self.clear_form()

            self.update_status(message)
            messagebox.showinfo("Success", message)
        else:
            status_key = (
                "transaction_added_en"
                if self.current_lang == "en"
                else "transaction_added"
            )
            self.update_status(self.system.t(status_key))
            messagebox.showerror("Error", message)

    def add_multiple_transactions(self):
        """Open dialog to add multiple transactions"""
        dialog = tk.Toplevel(self.root)
        dialog.title(
            "Add Multiple Transactions"
            if self.current_lang == "en"
            else "Tambah Banyak Transaksi"
        )
        dialog.geometry("600x400")
        dialog.transient(self.root)
        dialog.grab_set()

        # Text area for bulk input
        label_text = (
            "Enter transactions (one per line):"
            if self.current_lang == "en"
            else "Masukkan transaksi (satu per baris):"
        )
        ttk.Label(dialog, text=label_text).pack(pady=10)

        text_area = scrolledtext.ScrolledText(dialog, height=15)
        text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # Example format based on language
        if self.current_lang == "id":
            example = """Format: Tanggal|Jumlah|Kategori|Deskripsi|Vendor
Contoh: 15/01/2024|1500000|Penjualan|Invoice #123|PT ABC
        20/01/2024|750000|Operasional|Pembelian alat|Toko XYZ"""
        else:
            example = """Format: Date|Amount|Category|Description|Vendor
Example: 15/01/2024|1500000|Sales|Invoice #123|PT ABC
        20/01/2024|750000|Operational|Tool purchase|Store XYZ"""

        text_area.insert("1.0", example)

        # Buttons
        button_frame = ttk.Frame(dialog)
        button_frame.pack(pady=10)

        ttk.Button(
            button_frame,
            text="Add Transactions"
            if self.current_lang == "en"
            else "Tambah Transaksi",
            command=lambda: self.process_bulk_input(
                text_area.get("1.0", tk.END), dialog
            ),
        ).pack(side=tk.LEFT, padx=5)
        ttk.Button(
            button_frame,
            text="Cancel" if self.current_lang == "en" else "Batal",
            command=dialog.destroy,
        ).pack(side=tk.LEFT, padx=5)

    def process_bulk_input(self, text, dialog):
        """Process bulk transaction input"""
        lines = text.strip().split("\n")
        transactions = []

        for i, line in enumerate(lines[1:], 1):  # Skip example line
            line = line.strip()
            if line:
                parts = line.split("|")
                if len(parts) >= 3:
                    transaction = {
                        "date": parts[0].strip(),
                        "amount": parts[1].strip(),
                        "category": parts[2].strip(),
                        "description": parts[3].strip() if len(parts) > 3 else "",
                        "vendor": parts[4].strip() if len(parts) > 4 else "",
                    }
                    transactions.append(transaction)

        if transactions:
            success, message = self.system.add_multiple_transactions(transactions)
            if success:
                self.update_history_display()
                self.update_stats()
                self.update_counter()

                # Enable analysis buttons
                if len(self.system.input_history) > 0:
                    self.analyze_btn.config(state="normal")
                    self.chart_btn.config(state="normal")

                dialog.destroy()
                self.update_status(message)
                messagebox.showinfo("Success", message)
            else:
                messagebox.showerror("Error", message)
        else:
            messagebox.showwarning(
                "Warning",
                "No valid transactions found"
                if self.current_lang == "en"
                else "Tidak ada transaksi valid ditemukan",
            )

    def edit_selected_transaction(self, event):
        """Edit selected transaction"""
        selection = self.history_tree.selection()
        if selection:
            item = self.history_tree.item(selection[0])
            index = int(item["values"][0]) - 1

            if 0 <= index < len(self.system.input_history):
                transaction = self.system.input_history[index]

                # Fill form with transaction data
                self.input_vars["date"].set(transaction["Tanggal"])
                self.input_vars["amount"].set(
                    self.system.format_number(transaction["Jumlah"])
                )
                self.input_vars["category"].set(transaction["Kategori"])
                self.input_vars["description"].set(transaction["Deskripsi"])
                self.input_vars["vendor"].set(transaction["Vendor"])
                self.input_vars["payment_method"].set(
                    transaction.get("Metode_Bayar", "")
                )
                self.input_vars["department"].set(transaction.get("Departemen", ""))

                status_key = (
                    "transaction_edited_en"
                    if self.current_lang == "en"
                    else "transaction_edited"
                )
                self.update_status(f"{self.system.t(status_key)} #{index + 1}")

    def show_history_context_menu(self, event):
        """Show context menu for history items"""
        menu = tk.Menu(self.root, tearoff=0)

        # Set menu items based on language
        if self.current_lang == "id":
            menu.add_command(label="Edit", command=self.edit_selected_transaction)
            menu.add_command(label="Hapus", command=self.delete_selected_transaction)
            menu.add_separator()
            menu.add_command(
                label="Duplikat", command=self.duplicate_selected_transaction
            )
        else:
            menu.add_command(label="Edit", command=self.edit_selected_transaction)
            menu.add_command(label="Delete", command=self.delete_selected_transaction)
            menu.add_separator()
            menu.add_command(
                label="Duplicate", command=self.duplicate_selected_transaction
            )

        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def delete_selected_transaction(self):
        """Delete selected transaction"""
        selection = self.history_tree.selection()
        if selection:
            confirm_msg = (
                "Delete selected transaction?"
                if self.current_lang == "en"
                else "Hapus transaksi terpilih?"
            )
            if messagebox.askyesno("Confirm", confirm_msg):
                item = self.history_tree.item(selection[0])
                index = int(item["values"][0]) - 1

                if 0 <= index < len(self.system.input_history):
                    # Remove from history
                    del self.system.input_history[index]

                    # Recreate DataFrame
                    if self.system.input_history:
                        self.system.data = pd.DataFrame(self.system.input_history)
                    else:
                        self.system.data = None

                    # Update UI
                    self.update_history_display()
                    self.update_stats()
                    self.update_counter()

                    status_key = (
                        "transaction_deleted_en"
                        if self.current_lang == "en"
                        else "transaction_deleted"
                    )
                    self.update_status(self.system.t(status_key))

    def duplicate_selected_transaction(self):
        """Duplicate selected transaction"""
        selection = self.history_tree.selection()
        if selection:
            item = self.history_tree.item(selection[0])
            index = int(item["values"][0]) - 1

            if 0 <= index < len(self.system.input_history):
                transaction = self.system.input_history[index].copy()

                # Add to system
                success, message = self.system.add_transaction(transaction)

                if success:
                    self.update_history_display()
                    self.update_stats()
                    self.update_counter()
                    status_key = (
                        "transaction_duplicated_en"
                        if self.current_lang == "en"
                        else "transaction_duplicated"
                    )
                    self.update_status(self.system.t(status_key))

    # ==========================================================================
    # FILE OPERATIONS
    # ==========================================================================

    def load_csv(self):
        """Load data from CSV file"""
        title = "Load CSV File" if self.current_lang == "en" else "Muat File CSV"
        filepath = filedialog.askopenfilename(
            title=title,
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
        )

        if filepath:
            success, message = self.system.load_from_csv(filepath)
            if success:
                self.update_history_display()
                self.update_stats()
                self.update_counter()

                # Enable analysis buttons
                if len(self.system.input_history) > 0:
                    self.analyze_btn.config(state="normal")
                    self.chart_btn.config(state="normal")

                self.update_status(message)
                messagebox.showinfo("Success", message)
            else:
                status_key = (
                    "csv_load_failed_en"
                    if self.current_lang == "en"
                    else "csv_load_failed"
                )
                self.update_status(self.system.t(status_key))
                messagebox.showerror("Error", message)

    def save_input_csv(self):
        """Save input data to CSV"""
        if not self.system.input_history:
            warning_msg = (
                "No data to save!"
                if self.current_lang == "en"
                else "Tidak ada data untuk disimpan!"
            )
            messagebox.showwarning("Warning", warning_msg)
            return

        filepath = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            initialfile=f"transactions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        )

        if filepath:
            success, message = self.system.save_input_to_csv(filepath)
            if success:
                status_key = (
                    "csv_saved_en" if self.current_lang == "en" else "csv_saved"
                )
                self.update_status(self.system.t(status_key))
                messagebox.showinfo("Success", message)
            else:
                status_key = (
                    "csv_save_failed_en"
                    if self.current_lang == "en"
                    else "csv_save_failed"
                )
                self.update_status(self.system.t(status_key))
                messagebox.showerror("Error", message)

    def load_input_csv(self):
        """Load input from CSV (merge with existing)"""
        title = (
            "Load Transactions CSV"
            if self.current_lang == "en"
            else "Muat Transaksi CSV"
        )
        filepath = filedialog.askopenfilename(
            title=title, filetypes=[("CSV files", "*.csv")]
        )

        if filepath:
            # Load into temporary system
            temp_system = AuditSystemWithManualInput(language=self.current_lang)
            success, message = temp_system.load_from_csv(filepath)

            if success and temp_system.input_history:
                # Ask for merge method
                if self.current_lang == "id":
                    response = messagebox.askyesnocancel(
                        "Opsi Penggabungan",
                        "Ganti data yang ada?\n\nYa = Ganti semua\nTidak = Tambah ke data yang ada",
                    )
                else:
                    response = messagebox.askyesnocancel(
                        "Merge Options",
                        "Replace existing data?\n\nYes = Replace all\nNo = Add to existing",
                    )

                if response is not None:
                    if response:  # Replace
                        self.system.input_history = temp_system.input_history
                        self.system.data = temp_system.data
                    else:  # Add
                        for trans in temp_system.input_history:
                            self.system.add_transaction(trans)

                    self.update_history_display()
                    self.update_stats()
                    self.update_counter()

                    # Enable analysis buttons
                    if len(self.system.input_history) > 0:
                        self.analyze_btn.config(state="normal")
                        self.chart_btn.config(state="normal")

                    status_msg = (
                        "Data loaded successfully"
                        if self.current_lang == "en"
                        else "Data berhasil dimuat"
                    )
                    self.update_status(status_msg)
            else:
                messagebox.showerror("Error", message)

    # ==========================================================================
    # OTHER FUNCTIONS
    # ==========================================================================

    def create_sample(self):
        """Create sample data"""
        confirm_msg = (
            "Create sample data (20 transactions)?"
            if self.current_lang == "en"
            else "Buat data sampel (20 transaksi)?"
        )
        if messagebox.askyesno("Confirm", confirm_msg):
            success, message = self.system.create_sample_data(20)
            if success:
                self.update_history_display()
                self.update_stats()
                self.update_counter()

                # Enable analysis buttons
                if len(self.system.input_history) > 0:
                    self.analyze_btn.config(state="normal")
                    self.chart_btn.config(state="normal")

                status_key = (
                    "sample_created_en"
                    if self.current_lang == "en"
                    else "sample_created"
                )
                self.update_status(self.system.t(status_key))
                messagebox.showinfo("Success", message)
            else:
                status_key = (
                    "sample_failed_en" if self.current_lang == "en" else "sample_failed"
                )
                self.update_status(self.system.t(status_key))
                messagebox.showerror("Error", message)

    def analyze_data(self):
        """Analyze data (placeholder - you can expand this)"""
        if not self.system.input_history:
            warning_msg = (
                "No data to analyze!"
                if self.current_lang == "en"
                else "Tidak ada data untuk dianalisis!"
            )
            messagebox.showwarning("Warning", warning_msg)
            return

        # Simple analysis
        stats = self.system.get_input_stats()

        if self.current_lang == "id":
            analysis = f"""
LAPORAN ANALISIS
{"=" * 50}
Total Transaksi: {stats["total_transactions"]}
Total Nilai: {self.system.t("currency")} {self.system.format_number(stats["total_amount"])}
Rata-rata Transaksi: {self.system.t("currency")} {self.system.format_number(stats["average_amount"])}

Distribusi Kategori:
{"=" * 50}
"""
        else:
            analysis = f"""
ANALYSIS REPORT
{"=" * 50}
Total Transactions: {stats["total_transactions"]}
Total Amount: {self.system.t("currency")} {self.system.format_number(stats["total_amount"])}
Average Transaction: {self.system.t("currency")} {self.system.format_number(stats["average_amount"])}

Category Distribution:
{"=" * 50}
"""

        for cat, count in stats["categories"].items():
            percentage = (count / stats["total_transactions"]) * 100
            analysis += f"{cat}: {count} transactions ({percentage:.1f}%)\n"

        # Show in messagebox
        title = "Analysis Results" if self.current_lang == "en" else "Hasil Analisis"
        messagebox.showinfo(title, analysis)
        status_key = (
            "analysis_completed_en"
            if self.current_lang == "en"
            else "analysis_completed"
        )
        self.update_status(self.system.t(status_key))

    def create_chart(self):
        """Create chart from data and embed in Tkinter"""
        if not self.system.input_history or self.system.data is None:
            warning_msg = (
                "No data for chart!"
                if self.current_lang == "en"
                else "Tidak ada data untuk grafik!"
            )
            messagebox.showwarning("Warning", warning_msg)
            return

        chart_window = tk.Toplevel(self.root)
        chart_window.title(
            "Transaction Charts" if self.current_lang == "en" else "Grafik Transaksi"
        )
        chart_window.geometry("900x700")

        fig, axes = plt.subplots(2, 2, figsize=(10, 8))
        df = self.system.data.copy()

        # Ensure correct types
        df["Jumlah"] = pd.to_numeric(df["Jumlah"], errors="coerce")
        df["Tanggal"] = pd.to_datetime(df["Tanggal"], errors="coerce")

        # 1. Amount distribution
        axes[0, 0].hist(df["Jumlah"].dropna(), bins=20)
        axes[0, 0].set_title(
            "Transaction Amount Distribution"
            if self.current_lang == "en"
            else "Distribusi Jumlah Transaksi"
        )

        # 2. Category total
        df.groupby("Kategori")["Jumlah"].sum().plot(kind="bar", ax=axes[0, 1])
        axes[0, 1].set_title(
            "Total Amount by Category"
            if self.current_lang == "en"
            else "Total per Kategori"
        )
        axes[0, 1].tick_params(axis="x", rotation=45)

        # 3. Daily trend
        daily = df.groupby(df["Tanggal"].dt.date)["Jumlah"].sum()
        axes[1, 0].plot(daily.index, daily.values, marker="o")
        axes[1, 0].set_title(
            "Daily Transaction Trend"
            if self.current_lang == "en"
            else "Tren Transaksi Harian"
        )
        axes[1, 0].tick_params(axis="x", rotation=45)

        # 4. Payment Method Distribution
        if "Metode_Bayar" in df.columns:
            df["Metode_Bayar"].value_counts().plot(
                kind="pie", autopct="%1.1f%%", ax=axes[1, 1]
            )
            axes[1, 1].set_ylabel("")
            axes[1, 1].set_title(
                "Payment Method Distribution"
                if self.current_lang == "en"
                else "Distribusi Metode Pembayaran"
            )
        else:
            axes[1, 1].text(
                0.5,
                0.5,
                "No payment data"
                if self.current_lang == "en"
                else "Tidak ada data pembayaran",
                ha="center",
            )

        plt.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=chart_window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        status_key = (
            "chart_created_en" if self.current_lang == "en" else "chart_created"
        )
        self.update_status(self.system.t(status_key))

    def audit_flags(self, transaction):
        flags = []

        if transaction["Jumlah"] > 10_000_000:
            flags.append("HIGH_VALUE")

        if transaction["Kategori"] == "Lain-lain":
            flags.append("UNCLEAR_CATEGORY")

        if transaction["Metode_Bayar"] == "Tunai" and transaction["Jumlah"] > 1_000_000:
            flags.append("CASH_RISK")

        return flags

    def save_chart(self, fig):
        """Save chart to file"""
        filepath = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("PDF files", "*.pdf"),
                ("JPEG files", "*.jpg"),
            ],
            initialfile=f"chart_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png",
        )

        if filepath:
            fig.savefig(filepath, dpi=300, bbox_inches="tight")
            messagebox.showinfo("Success", f"Chart saved to:\n{filepath}")

    def save_results(self):
        """Save results to file"""
        if not self.system.input_history:
            warning_msg = (
                "No data to save!"
                if self.current_lang == "en"
                else "Tidak ada data untuk disimpan!"
            )
            messagebox.showwarning("Warning", warning_msg)
            return

        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("Text files", "*.txt"),
                ("CSV files", "*.csv"),
                ("JSON files", "*.json"),
            ],
            initialfile=f"audit_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
        )

        if filepath:
            try:
                if filepath.endswith(".csv"):
                    self.system.save_input_to_csv(filepath)
                elif filepath.endswith(".json"):
                    with open(filepath, "w", encoding="utf-8") as f:
                        json.dump(
                            self.system.input_history, f, indent=2, ensure_ascii=False
                        )
                else:
                    # Save as text report
                    stats = self.system.get_input_stats()
                    with open(filepath, "w", encoding="utf-8") as f:
                        if self.current_lang == "id":
                            f.write("LAPORAN AUDIT\n")
                            f.write("=" * 50 + "\n\n")
                            f.write(
                                f"Dibuat: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
                            )
                            f.write(f"Total Transaksi: {stats['total_transactions']}\n")
                            f.write(
                                f"Total Nilai: {self.system.t('currency')} {self.system.format_number(stats['total_amount'])}\n\n"
                            )
                            f.write("Daftar Transaksi:\n")
                        else:
                            f.write("AUDIT REPORT\n")
                            f.write("=" * 50 + "\n\n")
                            f.write(
                                f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
                            )
                            f.write(
                                f"Total Transactions: {stats['total_transactions']}\n"
                            )
                            f.write(
                                f"Total Amount: {self.system.t('currency')} {self.system.format_number(stats['total_amount'])}\n\n"
                            )
                            f.write("Transaction List:\n")

                        f.write("-" * 50 + "\n")
                        for i, trans in enumerate(self.system.input_history, 1):
                            f.write(
                                f"{i}. {trans['Tanggal']} | {self.system.t('currency')} {self.system.format_number(trans['Jumlah'])} | {trans['Kategori']} | {trans['Deskripsi']}\n"
                            )

                status_key = (
                    "results_saved_en" if self.current_lang == "en" else "results_saved"
                )
                self.update_status(self.system.t(status_key))
                messagebox.showinfo("Success", f"Saved to:\n{filepath}")

            except Exception as e:
                messagebox.showerror("Error", f"Failed to save: {str(e)}")

    def reset_app(self):
        """Reset application"""
        confirm_msg = (
            "Reset all data?" if self.current_lang == "en" else "Reset semua data?"
        )
        if messagebox.askyesno("Confirm", confirm_msg):
            self.system = AuditSystemWithManualInput(language=self.current_lang)
            self.clear_form()
            self.update_history_display()
            self.update_stats()
            self.update_counter()
            self.analyze_btn.config(state="disabled")
            self.chart_btn.config(state="disabled")
            status_key = "app_reset_en" if self.current_lang == "en" else "app_reset"
            self.update_status(self.system.t(status_key))

    def on_closing(self):
        """Handle window closing"""
        confirm_msg = (
            "Exit application?"
            if self.current_lang == "en"
            else "Keluar dari aplikasi?"
        )
        if messagebox.askyesno("Confirm", confirm_msg):
            self.root.destroy()


# ==========================================================================
# MAIN FUNCTION
# ==========================================================================
def main():
    """Main entry point"""
    try:
        # Check dependencies
        try:
            import matplotlib.pyplot as plt
            import numpy as np
            import pandas as pd
        except ImportError as e:
            print(f"Missing dependency: {e}")
            print("\nInstall with: pip install pandas numpy matplotlib")
            return

        # Create root window
        root = tk.Tk()

        # Create application
        app = ManualInputAuditGUI(root)

        # Start main loop
        root.mainloop()

    except Exception as e:
        print(f"Application error: {e}")
        import traceback

        traceback.print_exc()


# ==========================================================================
# RUN APPLICATION
# ==========================================================================
if __name__ == "__main__":
    main()
