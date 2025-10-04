import csv

FILENAME = "students.csv"

# Đọc dữ liệu từ file
def load_students():
    students = []
    try:
        with open(FILENAME, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                students.append({
                    "id": row["id"],
                    "name": row["name"],
                    "age": row["age"],
                    "major": row["major"]
                })
    except FileNotFoundError:
        pass  # nếu chưa có file thì bỏ qua
    return students

# Lưu dữ liệu ra file
def save_students(students):
    with open(FILENAME, mode="w", newline="", encoding="utf-8") as f:
        fieldnames = ["id", "name", "age", "major"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)

# Thêm sinh viên
def add_student(students):
    sid = input("Nhập ID: ")
    # kiểm tra trùng ID
    for s in students:
        if s["id"] == sid:
            print("❌ ID đã tồn tại!")
            return
    name = input("Nhập tên: ")
    age = input("Nhập tuổi: ")
    major = input("Nhập ngành học: ")
    students.append({"id": sid, "name": name, "age": age, "major": major})
    print("✅ Thêm thành công!")

# Cập nhật thông tin sinh viên theo ID
def update_student(students):
    sid = input("Nhập ID cần cập nhật: ")
    for s in students:
        if s["id"] == sid:
            print("Thông tin cũ:", s)
            s["name"] = input("Tên mới: ") or s["name"]
            s["age"] = input("Tuổi mới: ") or s["age"]
            s["major"] = input("Ngành học mới: ") or s["major"]
            print("✅ Cập nhật thành công!")
            return
    print("❌ Không tìm thấy sinh viên với ID này.")

# Xoá sinh viên theo ID
def delete_student(students):
    sid = input("Nhập ID cần xoá: ")
    for s in students:
        if s["id"] == sid:
            students.remove(s)
            print("✅ Xoá thành công!")
            return
    print("❌ Không tìm thấy sinh viên với ID này.")

# Tìm kiếm sinh viên theo tên
def search_student(students):
    keyword = input("Nhập tên cần tìm: ").lower()
    found = [s for s in students if keyword in s["name"].lower()]
    if found:
        print("🔎 Kết quả tìm kiếm:")
        for s in found:
            print(s)
    else:
        print("❌ Không tìm thấy sinh viên nào.")

# Hiển thị toàn bộ danh sách
def show_students(students):
    if not students:
        print("Danh sách trống.")
        return
    print("📋 Danh sách sinh viên:")
    for s in students:
        print(s)

# Menu chính
def main():
    students = load_students()
    while True:
        print("\n====== MENU QUẢN LÝ SINH VIÊN ======")
        print("1. Thêm sinh viên")
        print("2. Cập nhật sinh viên")
        print("3. Xoá sinh viên")
        print("4. Tìm kiếm sinh viên theo tên")
        print("5. Hiển thị danh sách")
        print("6. Lưu và thoát")
        choice = input("Chọn (1-6): ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            update_student(students)
        elif choice == "3":
            delete_student(students)
        elif choice == "4":
            search_student(students)
        elif choice == "5":
            show_students(students)
        elif choice == "6":
            save_students(students)
            print("💾 Đã lưu. Thoát chương trình.")
            break
        else:
            print("❌ Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()