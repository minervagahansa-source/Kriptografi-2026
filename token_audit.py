import secrets

def brute_force_years(bits, guesses_per_second=1_000_000_000):
    # Rata-rata brute force perlu menebak separuh ruang kunci
    average_guesses = (2 ** bits) / 2
    seconds = average_guesses / guesses_per_second
    return seconds / (60 * 60 * 24 * 365)

print("Panjang byte | Perkiraan bit | Contoh token | Waktu brute force rata-rata (tahun)")
print("-" * 90)

for nbytes in [4, 6, 8, 16, 32]:
    token = secrets.token_urlsafe(nbytes)
    bits = nbytes * 8
    years = brute_force_years(bits)
    print(f"{nbytes:>12} | {bits:>13} | {token[:30]:<30} | {years:.2e}")
    