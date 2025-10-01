import streamlit as st
import random
import string

# ====== Dice Roller ======
def roll_dice(n=3):
    dice = [random.randint(1, 6) for _ in range(n)]
    result = "{" + "-".join(map(str, dice)) + "}"
    return dice, result

# ====== Random String Generator (optional, giống phiên bản trước) ======
def random_string(length, rng):
    chars = string.ascii_letters + string.digits
    return ''.join(rng.choice(chars) for _ in range(length))

# ====== Streamlit App ======
st.title("Dice & MD5 Simulator")

st.write("App này có 2 chức năng: Tung xúc xắc và Sinh chuỗi MD5 mô phỏng.")

# Tab selection
tabs = st.tabs(["Tung xúc xắc", "MD5 Keygen"])

with tabs[0]:
    st.subheader("Tung 3 con xúc xắc")
    if st.button("Roll Dice"):
        dice, result = roll_dice()
        st.success(f"Kết quả: {result}")
        st.write(f"Tổng = {sum(dice)}")

with tabs[1]:
    st.subheader("MD5 Keygen Simulator")
    st.write("Nhập MD5 và Counter để sinh chuỗi kết quả mô phỏng.")

    md5_input = st.text_input("MD5 Hash", "61c16207700d50a38313e9c1e6745b5e")
    counter_input = st.number_input("Counter", value=221259, step=1)

    if st.button("Generate MD5 Result"):
        # basic validation
        try:
            int(md5_input, 16)
        except Exception:
            st.error("MD5 phải là 32 ký tự hex hợp lệ.")
        else:
            rng = random.Random(int(md5_input, 16) % (2**32))
            prefix = random_string(rng.randint(5, 12), rng)
            middle = random_string(rng.randint(5, 15), rng)
            suffix = random_string(rng.randint(5, 15), rng)
            dice, dice_result = roll_dice()
            result = f"#{counter_input}_{prefix}{dice_result}{middle}{suffix}"
            st.success(f"Kết quả: {result}")

