
import tkinter as tk
from tkinter import messagebox, ttk

# ==========================================
# MAHVENPI
# Retro Calculator Interface
# ==========================================

BG = "#C0C0C0"
NAVY = "#000080"
WHITE = "#FFFFFF"
BLACK = "#000000"
GREEN = "#070907"
GREY = "#808080"
DISPLAY = "#E5E5D5"


class MahvenPi:

    def __init__(self, root):
        self.root = root
        self.root.title("MahvenPi")
        self.root.geometry("760x540")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        self.current_module = "Binary Translator"
        self.output_text = ""

        self.create_interface()
        self.show_module("Binary Translator")

    # ======================================
    # INTERFACE
    # ======================================

    def create_interface(self):

        menu = tk.Menu(self.root)

        file_menu = tk.Menu(menu, tearoff=0)
        file_menu.add_command(label="Clear", command=self.clear_module)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.destroy)
        menu.add_cascade(label="File", menu=file_menu)

        help_menu = tk.Menu(menu, tearoff=0)
        help_menu.add_command(label="About", command=self.about)
        menu.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menu)

        # Header
        header = tk.Frame(self.root, bg=NAVY, height=58)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="MahvenPi",
            bg=NAVY,
            fg=WHITE,
            font=("Tahoma", 19, "bold")
        ).pack(side="left", padx=18, pady=10)

        # Main body
        body = tk.Frame(self.root, bg=BG)
        body.pack(fill="both", expand=True, padx=10, pady=10)

        # Sidebar
        self.sidebar = tk.Frame(
            body,
            bg=BG,
            width=165,
            relief="ridge",
            bd=2
        )
        self.sidebar.pack(side="left", fill="y", padx=(0, 10))
        self.sidebar.pack_propagate(False)

        self.nav_buttons = {}

        modules = [
            "Binary Translator",
            "Number Systems",
            "Binary Arithmetic",
            "Logic Gates",
            "Data Storage"
        ]

        for module in modules:
            button = tk.Button(
                self.sidebar,
                text=module,
                font=("Tahoma", 9),
                anchor="w",
                bg=BG,
                relief="raised",
                bd=2,
                command=lambda m=module: self.show_module(m)
            )
            button.pack(fill="x", padx=7, pady=4)
            self.nav_buttons[module] = button

        # Workspace
        self.workspace = tk.Frame(
            body,
            bg=BG,
            relief="sunken",
            bd=2
        )
        self.workspace.pack(side="left", fill="both", expand=True)

        # Bottom version label
        footer = tk.Frame(self.root, bg=BG)
        footer.pack(fill="x", padx=7, pady=(0, 5))

        tk.Label(
            footer,
            text="v1.0",
            bg=BG,
            fg=BLACK,
            font=("Tahoma", 8)
        ).pack(side="right", padx=5)

    # ======================================
    # MODULE MANAGEMENT
    # ======================================

    def show_module(self, module):

        self.current_module = module
        self.output_text = ""

        for widget in self.workspace.winfo_children():
            widget.destroy()

        for name, button in self.nav_buttons.items():
            button.configure(
                relief="sunken" if name == module else "raised",
                bg="#A0A0A0" if name == module else BG
            )

        tk.Label(
            self.workspace,
            text=module.upper(),
            bg=BG,
            fg=BLACK,
            font=("Tahoma", 15, "bold")
        ).pack(pady=(18, 10))

        tk.Frame(
            self.workspace,
            bg=GREY,
            height=2
        ).pack(fill="x", padx=20, pady=(0, 12))

        if module == "Binary Translator":
            self.build_translator()

        elif module == "Number Systems":
            self.build_number_systems()

        elif module == "Binary Arithmetic":
            self.build_binary_arithmetic()

        elif module == "Logic Gates":
            self.build_logic_gates()

        elif module == "Data Storage":
            self.build_data_storage()

    # ======================================
    # COMMON COMPONENTS
    # ======================================

    def make_label(self, parent, text):
        tk.Label(
            parent,
            text=text,
            bg=BG,
            fg=BLACK,
            font=("Tahoma", 9, "bold")
        ).pack(anchor="w", padx=25, pady=(7, 2))

    def make_entry(self, parent, width=55):
        entry = tk.Entry(
            parent,
            width=width,
            font=("Courier New", 12),
            bg=WHITE,
            fg=BLACK,
            relief="sunken",
            bd=3
        )
        entry.pack(padx=25, pady=4, fill="x")
        return entry

    def make_button(self, parent, text, command, width=15):
        return tk.Button(
            parent,
            text=text,
            command=command,
            width=width,
            font=("Tahoma", 9),
            bg=BG,
            relief="raised",
            bd=3,
            activebackground="#D5D5D5"
        )

    def make_output(self, parent, height=5):
        box = tk.Text(
            parent,
            height=height,
            font=("Courier New", 11),
            bg=DISPLAY,
            fg=GREEN,
            relief="sunken",
            bd=3,
            wrap="word"
        )
        box.pack(padx=25, pady=8, fill="x")
        box.configure(state="disabled")
        return box

    def show_result(self, result):

        self.output_text = str(result)

        if hasattr(self, "output_box"):
            self.output_box.configure(state="normal")
            self.output_box.delete("1.0", tk.END)
            self.output_box.insert(tk.END, self.output_text)
            self.output_box.configure(state="disabled")

    def show_error(self, error):
        messagebox.showerror("MahvenPi", str(error))

    def clear_module(self):
        self.show_module(self.current_module)

    def copy_output(self):

        if self.output_text:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.output_text)
            self.root.update()
            messagebox.showinfo("MahvenPi", "Copied.")

    # ======================================
    # 1. BINARY TRANSLATOR
    # ======================================

    def build_translator(self):

        self.make_label(self.workspace, "INPUT")

        self.input_box = tk.Text(
            self.workspace,
            height=5,
            font=("Courier New", 11),
            bg=WHITE,
            fg=BLACK,
            relief="sunken",
            bd=3,
            wrap="word"
        )
        self.input_box.pack(padx=25, pady=5, fill="x")

        buttons = tk.Frame(self.workspace, bg=BG)
        buttons.pack(pady=10)

        self.make_button(
            buttons, "Binary → Text", self.binary_to_text, 17
        ).pack(side="left", padx=5)

        self.make_button(
            buttons, "Text → Binary", self.text_to_binary, 17
        ).pack(side="left", padx=5)

        self.make_label(self.workspace, "OUTPUT")
        self.output_box = self.make_output(self.workspace, 5)

        controls = tk.Frame(self.workspace, bg=BG)
        controls.pack(pady=5)

        self.make_button(
            controls, "Clear", self.clear_module, 12
        ).pack(side="left", padx=5)

        self.make_button(
            controls, "Copy Output", self.copy_output, 12
        ).pack(side="left", padx=5)

    def binary_to_text(self):

        binary = self.input_box.get("1.0", tk.END).strip()

        try:
            clean = "".join(binary.split())

            if not clean:
                raise ValueError("Enter binary data.")

            if any(bit not in "01" for bit in clean):
                raise ValueError("Only 0s and 1s are allowed.")

            if len(clean) % 8 != 0:
                raise ValueError("Binary must contain complete 8-bit bytes.")

            data = bytes(
                int(clean[i:i + 8], 2)
                for i in range(0, len(clean), 8)
            )

            self.show_result(data.decode("utf-8"))

        except (ValueError, UnicodeDecodeError) as error:
            self.show_error(error)

    def text_to_binary(self):

        text = self.input_box.get("1.0", tk.END).rstrip("\n")

        if not text:
            self.show_error("Enter some text.")
            return

        try:
            result = " ".join(
                format(byte, "08b")
                for byte in text.encode("utf-8")
            )
            self.show_result(result)

        except UnicodeEncodeError:
            self.show_error("Unable to encode this text.")

    # ======================================
    # 2. NUMBER SYSTEMS
    # ======================================

    def build_number_systems(self):

        self.make_label(self.workspace, "INPUT")
        self.number_input = self.make_entry(self.workspace)

        self.make_label(self.workspace, "BASE")

        self.number_base = ttk.Combobox(
            self.workspace,
            values=["Binary", "Decimal", "Hexadecimal", "Octal"],
            state="readonly",
            font=("Tahoma", 10),
            width=25
        )
        self.number_base.set("Decimal")
        self.number_base.pack(anchor="w", padx=25, pady=5)

        self.make_button(
            self.workspace, "CONVERT", self.convert_number, 20
        ).pack(pady=15)

        self.make_label(self.workspace, "RESULT")
        self.output_box = self.make_output(self.workspace, 7)

        self.make_button(
            self.workspace, "Copy Output", self.copy_output
        ).pack(pady=5)

    def convert_number(self):

        value = self.number_input.get().strip()

        bases = {
            "Binary": 2,
            "Decimal": 10,
            "Hexadecimal": 16,
            "Octal": 8
        }

        try:
            if not value:
                raise ValueError("Enter a number.")

            number = int(value, bases[self.number_base.get()])

            result = (
                f"Binary:       {self.format_base(number, 2)}\n"
                f"Decimal:      {number}\n"
                f"Hexadecimal:  {self.format_base(number, 16)}\n"
                f"Octal:        {self.format_base(number, 8)}"
            )

            self.show_result(result)

        except ValueError:
            self.show_error("Invalid number for the selected base.")

    def format_base(self, number, base):

        if number < 0:
            return "-" + self.format_base(abs(number), base)

        if number == 0:
            return "0"

        digits = "0123456789ABCDEF"
        result = ""

        while number:
            result = digits[number % base] + result
            number //= base

        return result

    # ======================================
    # 3. BINARY ARITHMETIC
    # ======================================

    def build_binary_arithmetic(self):

        self.make_label(self.workspace, "FIRST BINARY NUMBER")
        self.binary_a = self.make_entry(self.workspace)

        self.make_label(self.workspace, "OPERATION")

        self.binary_operation = ttk.Combobox(
            self.workspace,
            values=["+", "-", "×", "÷"],
            state="readonly",
            font=("Tahoma", 11),
            width=10
        )
        self.binary_operation.set("+")
        self.binary_operation.pack(anchor="w", padx=25, pady=5)

        self.make_label(self.workspace, "SECOND BINARY NUMBER")
        self.binary_b = self.make_entry(self.workspace)

        self.make_button(
            self.workspace, "CALCULATE", self.calculate_binary, 20
        ).pack(pady=15)

        self.make_label(self.workspace, "RESULT")
        self.output_box = self.make_output(self.workspace, 5)

        self.make_button(
            self.workspace, "Copy Output", self.copy_output
        ).pack(pady=5)

    def calculate_binary(self):

        try:
            a_text = self.binary_a.get().strip()
            b_text = self.binary_b.get().strip()

            if not a_text or not b_text:
                raise ValueError("Enter both binary numbers.")

            if any(c not in "01" for c in a_text + b_text):
                raise ValueError("Only binary digits are allowed.")

            a = int(a_text, 2)
            b = int(b_text, 2)
            operation = self.binary_operation.get()

            if operation == "+":
                answer = a + b
                extra = ""

            elif operation == "-":
                answer = a - b
                extra = ""

            elif operation == "×":
                answer = a * b
                extra = ""

            else:
                if b == 0:
                    raise ValueError("Cannot divide by zero.")

                answer, remainder = divmod(a, b)
                extra = (
                    f"\nRemainder (binary): "
                    f"{self.format_base(remainder, 2)}"
                )

            result = (
                f"Binary:  {self.format_base(answer, 2)}\n"
                f"Decimal: {answer}"
                f"{extra}"
            )

            self.show_result(result)

        except ValueError as error:
            self.show_error(error)

    # ======================================
    # 4. LOGIC GATES
    # ======================================

    def build_logic_gates(self):

        self.make_label(self.workspace, "LOGIC GATE")

        self.gate_type = ttk.Combobox(
            self.workspace,
            values=["AND", "OR", "NOT", "XOR"],
            state="readonly",
            font=("Tahoma", 11),
            width=15
        )
        self.gate_type.set("AND")
        self.gate_type.pack(anchor="w", padx=25, pady=5)

        self.make_label(self.workspace, "INPUT A")
        self.gate_a = self.make_entry(self.workspace, 15)

        self.make_label(self.workspace, "INPUT B")
        self.gate_b = self.make_entry(self.workspace, 15)

        self.make_button(
            self.workspace, "CALCULATE", self.calculate_gate, 20
        ).pack(pady=12)

        self.make_label(self.workspace, "RESULT")
        self.output_box = self.make_output(self.workspace, 5)

        self.make_button(
            self.workspace, "Copy Output", self.copy_output
        ).pack(pady=5)

    def calculate_gate(self):

        gate = self.gate_type.get()
        a = self.gate_a.get().strip()
        b = self.gate_b.get().strip()

        if a not in ("0", "1"):
            self.show_error("Input A must be 0 or 1.")
            return

        if gate != "NOT" and b not in ("0", "1"):
            self.show_error("Input B must be 0 or 1.")
            return

        a = int(a)
        b = int(b) if b else 0

        if gate == "AND":
            result = a & b
        elif gate == "OR":
            result = a | b
        elif gate == "NOT":
            result = 1 - a
        else:
            result = a ^ b

        output = f"Gate: {gate}\nInput A: {a}\n"

        if gate != "NOT":
            output += f"Input B: {b}\n"

        output += f"Output: {result}"

        self.show_result(output)

    # ======================================
    # 5. DATA STORAGE
    # ======================================

    def build_data_storage(self):

        self.make_label(self.workspace, "VALUE")
        self.storage_input = self.make_entry(self.workspace)

        units = ["bits", "bytes", "KB", "MB", "GB", "TB"]

        self.make_label(self.workspace, "FROM")

        self.storage_from = ttk.Combobox(
            self.workspace,
            values=units,
            state="readonly",
            font=("Tahoma", 10),
            width=15
        )
        self.storage_from.set("MB")
        self.storage_from.pack(anchor="w", padx=25, pady=4)

        self.make_label(self.workspace, "TO")

        self.storage_to = ttk.Combobox(
            self.workspace,
            values=units,
            state="readonly",
            font=("Tahoma", 10),
            width=15
        )
        self.storage_to.set("GB")
        self.storage_to.pack(anchor="w", padx=25, pady=4)

        self.make_button(
            self.workspace, "CONVERT", self.convert_storage, 20
        ).pack(pady=15)

        self.make_label(self.workspace, "RESULT")
        self.output_box = self.make_output(self.workspace, 4)

        self.make_button(
            self.workspace, "Copy Output", self.copy_output
        ).pack(pady=5)

    def convert_storage(self):

        try:
            value = float(self.storage_input.get())

            if value < 0:
                raise ValueError("Enter a non-negative value.")

            factors = {
                "bits": 1 / 8,
                "bytes": 1,
                "KB": 1024,
                "MB": 1024 ** 2,
                "GB": 1024 ** 3,
                "TB": 1024 ** 4
            }

            source = self.storage_from.get()
            target = self.storage_to.get()

            bytes_value = value * factors[source]
            result = bytes_value / factors[target]

            self.show_result(
                f"{value:g} {source}\n=\n{result:.10g} {target}"
            )

        except ValueError:
            self.show_error("Enter a valid non-negative number.")

    # ======================================
    # ABOUT
    # ======================================

    def about(self):

        messagebox.showinfo(
            "MahvenPi",
            "MahvenPi"
        )


# ==========================================
# LAUNCH
# ==========================================

if __name__ == "__main__":
    root = tk.Tk()
    app = MahvenPi(root)
    root.mainloop()
