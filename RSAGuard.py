import random
from tkinter import *
from tkinter import messagebox

# ------------------ Miller-Rabin Primality Test ------------------
def isPrime(n, k=5):
    if n <= 1 or n == 4:
        return False
    if n <= 3:
        return True
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def generatePrime():
    while True:
        number = random.randint(100, 999)
        if isPrime(number):
            return number

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def modinv(a, m):
    m0, x0, x1 = m, 0, 1
    while a > 1:
        q = a // m
        a, m = m, a % m
        x0, x1 = x1 - q * x0, x0
    return x1 + m0 if x1 < 0 else x1

def encrypt(message, e, n):
    return [pow(ord(char), e, n) for char in message]

def decrypt(cipher, d, n):
    return ''.join([chr(pow(char, d, n)) for char in cipher])

def sign(message, d, n):
    hashed = sum(ord(c) for c in message)
    return pow(hashed, d, n)

def verify(message, signature, e, n):
    hashed = sum(ord(c) for c in message)
    return hashed == pow(signature, e, n)

# ------------------ GUI Class ------------------
class ReemaRSAApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Reema's RSA Crypto App - CYS406")
        self.root.geometry("850x770")
        self.root.configure(bg="#d9ecff")

        self.p = generatePrime()
        self.q = generatePrime()
        self.n = self.p * self.q
        self.phi = (self.p - 1) * (self.q - 1)
        self.e = None
        self.d = None
        self.private_key_visible = False

        Label(root, text="Welcome to Reema's RSA Project", font=("Helvetica", 18, "bold"),
              bg="#d9ecff", fg="#003366").pack(pady=10)

        self.prime_label = Label(root, text=f"p = {self.p}     q = {self.q}", font=("Arial", 12),
                                 bg="#d9ecff", fg="black")
        self.prime_label.pack()

        Button(root, text="Generate Primes", command=self.generate_primes,
               bg="#b3e0ff", width=20).pack(pady=3)

        Button(root, text="Check Primes", command=self.check_primes,
               bg="#b3e0ff", width=20).pack(pady=3)

        Label(root, text="Enter public key e:", bg="#d9ecff",
              font=("Arial", 11)).pack(pady=5)
        self.e_entry = Entry(root, width=20)
        self.e_entry.pack()

        Button(root, text="Set Public Key", command=self.set_public_key,
               bg="#cfe2ff", width=20).pack(pady=5)

        self.public_key_label = Label(root, text="Public Key: ", bg="#d9ecff", font=("Courier", 10))
        self.public_key_label.pack()

        self.private_key_label = Label(root, text="Private Key: ", bg="#d9ecff", font=("Courier", 10))
        self.private_key_label.pack()

        self.toggle_btn = Button(root, text="Toggle Private Key", command=self.toggle_private_key,
                                 bg="#ffb3b3", width=20)
        self.toggle_btn.pack(pady=5)

        Label(root, text="Type your message:", bg="#d9ecff", font=("Arial", 12)).pack(pady=5)
        self.message_entry = Entry(root, width=70)
        self.message_entry.pack(pady=6)

        frame = Frame(root, bg="#d9ecff")
        frame.pack(pady=5)

        Button(frame, text="Encrypt", command=self.encrypt_message, width=15, bg="#cce5ff").grid(row=0, column=0, padx=5)
        Button(frame, text="Decrypt", command=self.decrypt_message, width=15, bg="#cce5ff").grid(row=0, column=1, padx=5)
        Button(frame, text="Sign", command=self.sign_message, width=15, bg="#cce5ff").grid(row=1, column=0, padx=5, pady=4)
        Button(frame, text="Verify", command=self.verify_signature, width=15, bg="#cce5ff").grid(row=1, column=1, padx=5, pady=4)

        self.output = Text(root, height=10, width=95, bg="#ffffff", fg="#000000", font=("Courier", 10))
        self.output.pack(pady=10)

        Button(root, text="Clear Output", command=self.clear_output, bg="#eeeeee", width=20).pack(pady=4)

        Label(root, text="Created by Reema | Instructor: Dr. Nazar Abbas Saqib",
              font=("Arial", 10), bg="#d9ecff", fg="#555555").pack(pady=5)

    def generate_primes(self):
        self.p = generatePrime()
        self.q = generatePrime()
        self.n = self.p * self.q
        self.phi = (self.p - 1) * (self.q - 1)
        self.e = None
        self.d = None
        self.e_entry.delete(0, END)
        self.public_key_label.config(text="Public Key: ")
        self.private_key_label.config(text="Private Key: ")
        self.prime_label.config(text=f"p = {self.p}     q = {self.q}")  # Update GUI label
        messagebox.showinfo("Primes Generated", f"p = {self.p}, q = {self.q}")

    def check_primes(self):
        msg = f"p is {'prime' if isPrime(self.p) else 'not prime'}\nq is {'prime' if isPrime(self.q) else 'not prime'}"
        messagebox.showinfo("Primality Check", msg)

    def set_public_key(self):
        try:
            e_val = int(self.e_entry.get())
            if 1 < e_val < self.phi and gcd(e_val, self.phi) == 1:
                self.e = e_val
                self.d = modinv(self.e, self.phi)
                self.public_key_label.config(text=f"Public Key:  (e={self.e}, n={self.n})")
                self.private_key_label.config(text=f"Private Key: (d={'****'}, n={self.n})")
                self.private_key_visible = False
                messagebox.showinfo("Success", "Public key has been set successfully.")
            else:
                raise ValueError
        except:
            messagebox.showerror("Error", "Invalid public key. e must be a number co-prime with φ(n).")

    def toggle_private_key(self):
        if self.e is None or self.d is None:
            messagebox.showinfo("Info", "Set the public key first.")
            return
        if self.private_key_visible:
            self.private_key_label.config(text=f"Private Key: (d={'****'}, n={self.n})")
            self.private_key_visible = False
        else:
            self.private_key_label.config(text=f"Private Key: (d={self.d}, n={self.n})")
            self.private_key_visible = True

    def encrypt_message(self):
        if self.e is None or self.d is None:
            messagebox.showinfo("Info", "Set the public key first.")
            return
        message = self.message_entry.get()
        if message:
            self.cipher = encrypt(message, self.e, self.n)
            self.output.insert(END, f"[Encrypted]: {self.cipher}\n")
        else:
            messagebox.showwarning("Input Missing", "Please enter a message to encrypt.")

    def decrypt_message(self):
        if self.e is None or self.d is None:
            messagebox.showinfo("Info", "Set the public key first.")
            return
        message = self.message_entry.get()
        try:
            if hasattr(self, 'cipher'):
                decrypted = decrypt(self.cipher, self.d, self.n)
            else:
                cipher_list = eval(message)
                decrypted = decrypt(cipher_list, self.d, self.n)
            self.output.insert(END, f"[Decrypted]: {decrypted}\n")
        except:
            messagebox.showerror("Error", "Invalid ciphertext format or decryption failed.")

    def sign_message(self):
        if self.e is None or self.d is None:
            messagebox.showinfo("Info", "Set the public key first.")
            return
        message = self.message_entry.get()
        if message:
            self.signature = sign(message, self.d, self.n)
            self.output.insert(END, f"[Digital Signature]: {self.signature}\n")
        else:
            messagebox.showwarning("Input Missing", "Please enter a message to sign.")

    def verify_signature(self):
        if self.e is None or self.d is None or not hasattr(self, 'signature'):
            messagebox.showinfo("Info", "Sign a message first.")
            return
        message = self.message_entry.get()
        is_valid = verify(message, self.signature, self.e, self.n)
        result = "Valid" if is_valid else "Invalid"
        self.output.insert(END, f"[Verification]: Signature is {result}\n")

    def clear_output(self):
        self.output.delete("1.0", END)

# ------------------ Run the GUI ------------------
if __name__ == "__main__":
    root = Tk()
    app = ReemaRSAApp(root)
    root.mainloop()
