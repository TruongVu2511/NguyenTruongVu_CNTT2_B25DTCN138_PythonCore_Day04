raw_registers = [
    {"name": "  Nguyen Van An  ", "email": "an.nguyen@gmail.com", "phone": "0987654321"},
    {"name": "Tran Thi Bich", "email": "bich_gmail.com", "phone": "0912345678"},
    {"name": "Le Hoang Cuong", "email": "cuong@rikkei.edu.vn", "phone": "0123456789"},
    {"name": "  Pham Minh Dung ", "email": "dung@gmail.com  ", "phone": "0355667788"}
]


def validate_registration_input(name, email, phone):
    clean_name = name.strip()
    clean_email = email.strip().lower()
    clean_phone = phone.strip()
    
    is_email_valid = "@" in clean_email
    
    valid_prefixes = ("03", "05", "07", "08", "09")
    is_phone_valid = (len(clean_phone) == 10) and clean_phone.isdigit() and clean_phone.startswith(valid_prefixes)
    
    return clean_name, clean_email, is_email_valid, clean_phone, is_phone_valid

print("BÁO CÁO CHUẨN HÓA & VALIDATE THÔNG TIN ĐĂNG KÝ")
for idx, r in enumerate(raw_registers, start=1):
    c_n, c_e, e_ok, c_p, p_ok = validate_registration_input(r["name"], r["email"], r["phone"])
    if e_ok and p_ok:
        status = "HỢP LỆ"
    else:
        if not e_ok:
            status = "KHÔNG HỢP LỆ (Thiếu '@')"
        elif not p_ok:
            status = "KHÔNG HỢP LỆ (Sai đầu số VN)"
    print(f"[{idx}] {c_n} | Email: {c_e} | SĐT: {c_p} -> Trạng thái: {status}")
