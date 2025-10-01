import streamlit as st
import hashlib
import random
import string

# ====== Helper functions ======
def md5_to_seed(md5_hex):
    """Convert MD5 hex string to a reproducible integer seed."""
    return int(md5_hex, 16) % (2**32)


def random_string(length, rng):
    chars = string.ascii_letters + string.digits
    return ''.join(rng.choice(chars) for _ in range(length))


def generate_result(md5_hex: str, counter: int):
    # Create reproducible RNG based on md5
    seed = md5_to_seed(md5_hex)
    rng = random.Random(seed)

    # Random prefix
    prefix = random_string(rng.randint(5, 12), rng)
    # Random middle
    middle = random_string(rng.randint(5, 15), rng)
    # Random suffix
    suffix = random_string(rng.randint(5, 15), rng)

    # Pattern: 3 numbers between 1-6
    pattern = f"{rng.randint(1,6)}-{rng.randint(1,6)}-{rng.randint(1,6)}"

    result = f"#{counter}_{prefix}{{{pattern}}}{middle}{suffix}"
    return result

# ====== Streamlit App ======
st.title("MD5 Keygen Simulator 🔑")

st.write("Nhập MD5 và Counter để sinh chuỗi kết quả mô phỏng.")

md5_input = st.text_input("MD5 Hash", "61c16207700d50a38313e9c1e6745b5e")
counter_input = st.number_input("Counter", value=221259, step=1)

if st.button("Generate"):
    if len(md5_input) == 32:
        result = generate_result(md5_input, counter_input)
        st.success(f"Kết quả: {result}")
    else:
        st.error("MD5 phải có 32 ký tự hex.")
