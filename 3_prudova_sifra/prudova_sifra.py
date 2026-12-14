import time, hashlib, multiprocessing
MAX_TEXT_SIZE = 10000
input_data = None
start_time = None
# vnútorný stav RC4 generátora
rc4_i = 0
rc4_j = 0
rc4_s = [0] * 256

#--------------------------
# generovanie kľúča z hesla 
#--------------------------
def get_key(passwd):
    key = bytearray()

    passwd_bytes = passwd.encode("utf-8")

    if len(passwd_bytes) == 0:
        raise ValueError("Heslo nesmie byť prázdne!")

    for i in range(256):
        key.append(passwd_bytes[i % len(passwd_bytes)])

    return key
#-------------------------
# inicializácia generátora
#-------------------------
def rc4_init(key):
    global rc4_i, rc4_j, rc4_s
    j = 0
    
    for i in range(256):
        rc4_s[i] = i
        
    for i in range(256):
        j = (j + rc4_s[i] + key[i]) % 256
        rc4_s[i], rc4_s[j] = rc4_s[j], rc4_s[i]

    rc4_i = 0
    rc4_j = 0
#------------------------------
# generuje náhodný byte (0-255)
#------------------------------
def rc4_rand():
    global rc4_i, rc4_j, rc4_s

    rc4_i = (rc4_i + 1) % 256
    rc4_j = (rc4_j + rc4_s[rc4_i]) % 256
    rc4_s[rc4_i], rc4_s[rc4_j] = rc4_s[rc4_j], rc4_s[rc4_i]

    t = (rc4_s[rc4_i] + rc4_s[rc4_j]) % 256

    return rc4_s[t]
#-----------------
# načítanie súboru
#-----------------
def read_file(name, max_size):
    try:
        with open(name, "rb") as file:
            return file.read(max_size)
    except OSError:
        print(f"Nepodarilo sa načítať súbor '{name}'!")
        return b""
#----------------
# zápis do súboru
#----------------
def write_file(name, memory):
    try:
        with open(name, "wb") as file:
            file.write(memory)
    except OSError:
        print(f"Nepodarilo sa zapísať súbor '{name}'!")
#-----------
# šifrovanie
#-----------
def encrypt(passwd, plain_text):
    rc4_init(get_key(passwd))

    cipher_text = bytearray()

    for p in plain_text:
        r = rc4_rand()
        c = p ^ r
        cipher_text.append(c)

    return bytes(cipher_text)
#-------------
# dešifrovanie
#-------------
def decrypt(passwd, cipher_text):
    return encrypt(passwd, cipher_text)
#-------------------------
# Pre pool ako initializer
#-------------------------
def init_worker(data, start):
    global input_data, start_time
    input_data = data
    start_time = start
#-------------------------------------------
# Brute force pre daný rozsah - pre 1 proces
#-------------------------------------------
def brute_force_range(args):
    start, end = args
    results = []
    for number in range(start, end):
        passwd = str(number)
        output_text = decrypt(passwd, input_data)

        try:
            text = output_text.decode("utf-8")
            elapsed = time.perf_counter() - start_time
            results.append((passwd, text, elapsed))
        except UnicodeDecodeError:
            pass

    return start, end, results
#-------------------
# Kontrola odtlačkov
#-------------------
def kontrola():
    files = {
    "3_prudova_sifra/text1_enc.bin": "840605b4c0b5b2995726dd4566ae5af7",
    "3_prudova_sifra/text2_enc.bin": "d8d5d3f3b09ccff4c5be1821b7a76a6c",
    "3_prudova_sifra/text3_enc.bin": "7a6974d86bab45c20d202b3883554ed4",
    "3_prudova_sifra/text4_enc.bin": "d56cbc434909ff7fe1bb5001b629673b"
    }

    for filename, expected_md5 in files.items():
        with open(filename, "rb") as file:
            data = file.read()

        actual_md5 = hashlib.md5(data).hexdigest()

        if actual_md5 == expected_md5:
            print(f"{filename}: OK")
        else:
            print(f"Očakávaný: {expected_md5}")
            print(f"Vypočítaný: {actual_md5}")


def main():
    input_filename = "3_prudova_sifra/text4_enc.bin"
    output_filename = "3_prudova_sifra/vysledky4.txt"

    with open(input_filename, "rb") as file:
        input_text = file.read()

    start_time = time.perf_counter()

    # Rozdelenie intervalu na bloky
    ranges = [
        (start, min(start + 100000, 100000000))
        for start in range(10000000, 100000000, 100000)
    ]
    completed = 0

    with open(output_filename, "w", encoding="utf-8") as log:
        log.write(f"Súbor: {input_filename}\n")
        with multiprocessing.Pool(processes=8, initializer=init_worker, initargs=(input_text, start_time)) as pool:
            for start, end, results in pool.imap_unordered(brute_force_range, ranges):
                completed += 1
                for passwd, text, elapsed in results:
                    log.write(f"Heslo: {passwd}\n")
                    log.write(f"Čas od začiatku útoku: {elapsed:.2f} sekúnd\n")
                    log.write("\nDešifrovaný text:\n")
                    log.write(text + "\n")
                    log.write("-" * 50 + "\n")
                    
                elapsed = time.perf_counter() - start_time
                log.flush()

                print(f"Dokončené bloky: {completed}/{len(ranges)} "f"| Čas: {elapsed:.2f} s")

if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()