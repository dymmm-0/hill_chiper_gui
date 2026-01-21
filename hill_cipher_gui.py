import tkinter as tk
from tkinter import ttk, messagebox
import math

def get_key_matrix(key: str):
    key = key.upper().replace(" ", "")
    if len(key) < 4 or not key.isalpha():
        raise ValueError("Key harus minimal 4 huruf A-Z")

    key_len = len(key)
    matrix_size = int(math.sqrt(key_len))
    
    if matrix_size * matrix_size != key_len:
        raise ValueError(f"Panjang key ({key_len}) harus perfect square (4, 9, 16, 25, ...)")
    
    matrix = []
    for i in range(matrix_size):
        row = []
        for j in range(matrix_size):
            index = i * matrix_size + j
            row.append(ord(key[index]) - 65)
        matrix.append(row)
    
    return matrix, matrix_size


def encrypt_block(message_block: str, key_matrix, matrix_size):
    vector = [[ord(c) - 65] for c in message_block.upper()]
    result = [[0] for _ in range(matrix_size)]

    for i in range(matrix_size):
        for j in range(matrix_size):
            result[i][0] += key_matrix[i][j] * vector[j][0]
        result[i][0] %= 26

    return "".join(chr(result[i][0] + 65) for i in range(matrix_size))


def hill_cipher(message: str, key: str):
    message = message.upper().replace(" ", "")
    if not message.isalpha():
        raise ValueError("Message harus berisi huruf A-Z saja")

    key_matrix, matrix_size = get_key_matrix(key)
    
    original_length = len(message)
    while len(message) % matrix_size != 0:
        message += "X"

    ciphertext = ""
    
    for i in range(0, len(message), matrix_size):
        block = message[i:i+matrix_size]
        encrypted_block = encrypt_block(block, key_matrix, matrix_size)
        ciphertext += encrypted_block
    
    return ciphertext, message, matrix_size


class HillCipherGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Hill Cipher Encryption")
        self.root.geometry("700x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#f5f6fa")
        
        # Main container
        container = tk.Frame(root, bg="#f5f6fa")
        container.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        # Header
        header_frame = tk.Frame(container, bg="#2c3e50", height=70)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="🔐 Hill Cipher Encryption", 
                               font=("Segoe UI", 18, "bold"), fg="white", bg="#2c3e50")
        title_label.pack(expand=True)
        
        # Input section
        input_frame = tk.Frame(container, bg="#ffffff", relief=tk.FLAT, bd=0)
        input_frame.pack(fill=tk.X, pady=(0, 15), ipady=15, ipadx=20)
        
        # Plaintext
        tk.Label(input_frame, text="Plaintext:", font=("Segoe UI", 11, "bold"), 
                bg="#ffffff", fg="#2c3e50").pack(anchor=tk.W, pady=(5, 5))
        
        plaintext_frame = tk.Frame(input_frame, bg="#ffffff")
        plaintext_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.plaintext_entry = tk.Text(plaintext_frame, height=3, font=("Consolas", 11), 
                                       wrap=tk.WORD, relief=tk.SOLID, bd=1,
                                       highlightthickness=2, highlightcolor="#3498db",
                                       highlightbackground="#dfe6e9")
        self.plaintext_entry.pack(fill=tk.X, padx=2, pady=2)
        
        # Key
        tk.Label(input_frame, text="Key (4, 9, 16, 25, ... huruf):", 
                font=("Segoe UI", 11, "bold"), bg="#ffffff", fg="#2c3e50").pack(anchor=tk.W, pady=(5, 5))
        
        key_frame = tk.Frame(input_frame, bg="#ffffff")
        key_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.key_entry = tk.Entry(key_frame, font=("Consolas", 12), relief=tk.SOLID, bd=1,
                                  highlightthickness=2, highlightcolor="#3498db",
                                  highlightbackground="#dfe6e9")
        self.key_entry.pack(fill=tk.X, padx=2, pady=2, ipady=8)
        
        # Encrypt button
        btn_frame = tk.Frame(input_frame, bg="#ffffff")
        btn_frame.pack(pady=(5, 5))
        
        encrypt_btn = tk.Button(btn_frame, text="🔒 ENCRYPT", command=self.encrypt,
                               bg="#3498db", fg="white", font=("Segoe UI", 11, "bold"),
                               padx=35, pady=10, cursor="hand2", relief=tk.FLAT,
                               activebackground="#2980b9", activeforeground="white")
        encrypt_btn.pack()
        
        # Result section
        result_frame = tk.Frame(container, bg="#ffffff", relief=tk.FLAT, bd=0)
        result_frame.pack(fill=tk.BOTH, expand=True, ipady=15, ipadx=20)
        
        tk.Label(result_frame, text="Result", font=("Segoe UI", 12, "bold"), 
                bg="#ffffff", fg="#2c3e50").pack(anchor=tk.W, pady=(5, 8))
        
        # Info label
        self.info_label = tk.Label(result_frame, text="Menunggu input...", 
                                   font=("Segoe UI", 9), bg="#ffffff",
                                   fg="#7f8c8d", justify=tk.LEFT, anchor=tk.W)
        self.info_label.pack(anchor=tk.W, pady=(0, 8))
        
        # Ciphertext label
        tk.Label(result_frame, text="Ciphertext:", font=("Segoe UI", 10, "bold"), 
                bg="#ffffff", fg="#2c3e50").pack(anchor=tk.W, pady=(3, 5))
        
        # Result text
        result_text_frame = tk.Frame(result_frame, bg="#ffffff")
        result_text_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.result_text = tk.Text(result_text_frame, height=6, font=("Consolas", 13, "bold"), 
                                   wrap=tk.WORD, bg="#ecf0f1", fg="#2c3e50",
                                   relief=tk.SOLID, bd=1, state=tk.DISABLED)
        self.result_text.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Copy button
        copy_btn = tk.Button(result_frame, text="📋 Copy to Clipboard", command=self.copy_result,
                            bg="#27ae60", fg="white", font=("Segoe UI", 10, "bold"),
                            padx=20, pady=8, cursor="hand2", relief=tk.FLAT,
                            activebackground="#229954", activeforeground="white")
        copy_btn.pack(pady=(5, 5))
        
    def encrypt(self):
        plaintext = self.plaintext_entry.get("1.0",   tk.END).strip()
        key = self.key_entry.get().strip()
        
        if not plaintext:
            messagebox.showwarning("⚠️ Warning", "Plaintext tidak boleh kosong!")
            return
        
        if not key:
            messagebox.showwarning("⚠️ Warning", "Key tidak boleh kosong!")
            return
        
        try:
            ciphertext, padded_message, matrix_size = hill_cipher(plaintext, key)
            
            # Update info
            clean_plaintext = plaintext.upper().replace(" ", "")
            padding_info = ""
            if len(padded_message) > len(clean_plaintext):
                padding_count = len(padded_message) - len(clean_plaintext)
                padding_info = f" (+ {padding_count} padding 'X' → {len(padded_message)} huruf)"
            
            info_text = f"✓ Plaintext: {clean_plaintext}{padding_info}\n"
            info_text += f"✓ Key: {key.upper().replace(' ', '')} (matriks {matrix_size}×{matrix_size})"
            self.info_label.config(text=info_text, fg="#27ae60")
            
            # Update result
            self.result_text.config(state=tk.NORMAL)
            self.result_text.delete("1.0", tk.END)
            self.result_text.insert("1.0", ciphertext)
            self.result_text.config(state=tk.DISABLED)
            
        except ValueError as e:
            messagebox.showerror("❌ Error", str(e))
            self.info_label.config(text="✗ Encryption gagal!", fg="#e74c3c")
        except Exception as e:
            messagebox.showerror("❌ Error", f"Terjadi kesalahan: {str(e)}")
            self.info_label.config(text="✗ Encryption gagal!", fg="#e74c3c")
    
    def copy_result(self):
        result = self.result_text.get("1.0", tk.END).strip()
        if result:
            self.root.clipboard_clear()
            self.root.clipboard_append(result)
            messagebox.showinfo("✓ Success", "Ciphertext berhasil dicopy ke clipboard!")
        else:
            messagebox.showwarning("⚠️ Warning", "Tidak ada hasil untuk dicopy!")


if __name__ == "__main__":
    root = tk.Tk()
    app = HillCipherGUI(root)
    root.mainloop()
