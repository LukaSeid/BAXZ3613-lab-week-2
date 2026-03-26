def brute_force_caesar(ciphertext):
    # looping through all 26 possible shifts
    for shift in range(26):
        result = ""
        for char in ciphertext:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                # Shift backwards and wrap around the alphabet
                shifted = (ord(char) - base - shift) % 26 + base
                result += chr(shifted)
            else:
                # Keep punctuation and newlines intact
                result += char
        
        # clean up the output so it doesn't shit all over the terminal
        preview = result.replace('\n', ' ')[:90]
        print(f"[+] Shift {shift:02d}: {preview}...")

# cyphertext
target_cipher = """SQFKAGDYAEFOXAEQXKWQBFBQDEAZMXFTAGSTF:BGFUFUZFTQIADP.PAOIUFTMBMEEIADPXAOW.EFAOWUFPQQBUZFTQ.DMDIUFTQJFDMOFUAZBDQOXGPQPNKFTQXGPUODAGEXQZSFTMZPFTQEFDQZSFTARMDQBGFQPXKPUOFUAZMDKMFFMOW-BDAAREFDUZSAROTMDMOFQDE"""

brute_force_caesar(target_cipher)

print("\n" + "="*50 + "\n")

# print the full decrypted text properly.
print("[*] FULL DECRYPTED MESSAGE (SHIFT 12):")
final_result = ""
for char in target_cipher:
    if char.isalpha():
        base = ord('A') if char.isupper() else ord('a')
        shifted = (ord(char) - base - 12) % 26 + base
        final_result += chr(shifted)
    else:
        final_result += char
print(final_result)