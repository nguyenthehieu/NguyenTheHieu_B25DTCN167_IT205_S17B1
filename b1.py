raw_logs = []
processed_logs = []

def clean_logs():
    global raw_logs

    print("--- NẠP DỮ LIỆU LOG ---")
    log_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")

    cleaned_text = log_input

    for char in "!@#$":
        cleaned_text = cleaned_text.replace(char, "")

    raw_logs = [log.strip() for log in cleaned_text.split(";") if log.strip()]

    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

def filter_danger_logs():
    global processed_logs

    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    processed_logs = [
        log
        for log in raw_logs
        if "error" in log.lower() or "critical" in log.lower()
    ]

    print("--- LỌC CẢNH BÁO ---")

    if not processed_logs:
        print("Không tìm thấy cảnh báo nguy hiểm.")
        return

    print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")

    for log in processed_logs:
        print("-", log)

def mask_ip_logs():
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    if not processed_logs:
        print("Chưa có log cảnh báo để mã hóa.")
        return

    masked_logs = []

    for log in processed_logs:
        words = log.split()

        for i in range(len(words)):
            if "." in words[i]:
                parts = words[i].split(".")

                if len(parts) == 4:
                    words[i] = ".".join(parts[:2] + ["*", "*"])

        masked_logs.append(" ".join(words))

    print("--- MÃ HÓA IP ---")
    print("Báo cáo log an toàn:")

    for i in range(len(masked_logs)):
        print(f"{i + 1}. {masked_logs[i]}")

    return masked_logs

while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            clean_logs()
        elif choice == "2":
            filter_danger_logs()
        elif choice == "3":
            mask_ip_logs()
        elif choice == "4":
            print("Hệ thống phân tích nhật ký bảo mật đã đóng.")
            break
        else:
            print("Lựa chọn không hợp lệ.")
