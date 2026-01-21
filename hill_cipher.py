import math

def get_key_matrix(key: str):
    key = key.upper().replace(" ", "")  # Hapus spasi
    if len(key) < 4 or not key.isalpha():
        raise ValueError("Key harus minimal 4 huruf A-Z untuk matriks 2x2")

    # Tentukan ukuran matriks berdasarkan panjang key
    key_len = len(key)
    matrix_size = int(math.sqrt(key_len))
    
    # Pastikan key length adalah perfect square
    if matrix_size * matrix_size != key_len:
        raise ValueError(f"Panjang key ({key_len}) harus perfect square (4, 9, 16, 25, ...)")
    
    # Buat matriks berdasarkan ukuran yang ditentukan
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
    message = message.upper().replace(" ", "")  # Hapus spasi
    if not message.isalpha():
        raise ValueError("Message harus berisi huruf A-Z saja")

    key_matrix, matrix_size = get_key_matrix(key)
    
    # Padding message agar panjangnya kelipatan matrix_size
    while len(message) % matrix_size != 0:
        message += "X"

    ciphertext = ""
    
    # Proses setiap blok sesuai ukuran matriks
    for i in range(0, len(message), matrix_size):
        block = message[i:i+matrix_size]
        encrypted_block = encrypt_block(block, key_matrix, matrix_size)
        ciphertext += encrypted_block
    
    return ciphertext


def main():
    while True:
        print("=== Hill Cipher Encryption ===")
        
        # Input plaintext
        while True:
            message = input("Masukkan plaintext: ").strip()
            if message.replace(" ", "").isalpha() and len(message.replace(" ", "")) > 0:
                break
            print("Error: Plaintext harus berisi huruf A-Z saja!")
        
        # Input key
        while True:
            key = input("Masukkan key (panjang harus: 4, 9, 16, 25, ...): ").strip()
            key_clean = key.replace(" ", "")
            if len(key_clean) >= 4 and key_clean.isalpha():
                key_len = len(key_clean)
                matrix_size = int(math.sqrt(key_len))
                if matrix_size * matrix_size == key_len:
                    break
                else:
                    print(f"Error: Panjang key ({key_len}) harus (4, 9, 16, 25, ...)!")
            else:
                print("Error: Key harus minimal 4 huruf A-Z!")
        
        try:
            cipher = hill_cipher(message, key)
            clean_message = message.upper().replace(" ", "")
            clean_key = key.upper().replace(" ", "")
            
            # Tambahkan padding info jika diperlukan
            key_matrix, matrix_size = get_key_matrix(key)
            padding_info = ""
            if len(clean_message) % matrix_size != 0:
                padded_length = len(clean_message) + (matrix_size - len(clean_message) % matrix_size)
                padding_info = f" (ditambah padding 'X' menjadi {padded_length} huruf)"
            
            print(f"\nPlaintext: {clean_message}{padding_info}")
            print(f"Key: {clean_key} (matriks {matrix_size}x{matrix_size})")
            print(f"Ciphertext: {cipher}")
            
        except ValueError as e:
            print(f"Error: {e}")
        
        # Menu pilihan setelah enkripsi
        print("\n" + "="*50)
        print("Pilihan:")
        print("1. Encrypt pesan lain")
        print("2. Keluar")
        
        while True:
            choice = input("Pilih opsi (1/2): ").strip()
            if choice in ['1', '2']:
                break
            print("Error: Pilih 1 atau 2!")
        
        if choice == '2':
            print("Terima kasih! Program selesai.")
            break
        else:
            print()


if __name__ == "__main__":
    main()  
