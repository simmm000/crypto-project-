import tkinter as tk
from tkinter import filedialog, messagebox
from key_manager import generate_keys, get_private_key, get_public_key
from crypto_utils import sign_data, verify_signature

def start_gui():
    root = tk.Tk()
    root.title("PKI Digital Signature System")
    root.geometry("520x380")
    root.configure(bg="#0f172a")

    def handle_generate():
        generate_keys()
        messagebox.showinfo("Success", "RSA Key Pair Generated Successfully 🔐")

    def handle_sign():
        private_key = get_private_key()
        if not private_key:
            messagebox.showerror("Error", "Generate keys first!")
            return

        file_path = filedialog.askopenfilename()
        if not file_path:
            return

        with open(file_path, "rb") as f:
            data = f.read()

        signature = sign_data(private_key, data)

        with open(file_path + ".sig", "wb") as f:
            f.write(signature)

        messagebox.showinfo("Signed", "Document signed successfully!")

    def handle_verify():
        public_key = get_public_key()
        if not public_key:
            messagebox.showerror("Error", "Generate keys first!")
            return

        file_path = filedialog.askopenfilename(title="Select Original File")
        sig_path = filedialog.askopenfilename(title="Select Signature File")

        if not file_path or not sig_path:
            return

        with open(file_path, "rb") as f:
            data = f.read()

        with open(sig_path, "rb") as f:
            signature = f.read()

        if verify_signature(public_key, data, signature):
            messagebox.showinfo("Verified", "Signature is VALID ✅")
        else:
            messagebox.showerror("Invalid", "Signature is INVALID ❌")

    def styled_button(text, command, color):
        return tk.Button(
            root,
            text=text,
            command=command,
            font=("Segoe UI", 11, "bold"),
            bg=color,
            fg="white",
            relief="flat",
            width=30,
            height=2
        )

    tk.Label(
        root,
        text="🔐 PKI Digital Signature System",
        font=("Segoe UI", 16, "bold"),
        fg="white",
        bg="#0f172a"
    ).pack(pady=20)

    styled_button("Generate RSA Keys", handle_generate, "#2563eb").pack(pady=10)
    styled_button("Sign Document", handle_sign, "#16a34a").pack(pady=10)
    styled_button("Verify Signature", handle_verify, "#9333ea").pack(pady=10)

    root.mainloop()
