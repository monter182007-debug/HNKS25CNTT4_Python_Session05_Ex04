# Nhap so luong chi nhanh
num_branches = int(input("Nhap so luong chi nhanh: "))

classrooms_branch = 2

# Duyet qua tung chi nhanh
for i in range(num_branches):
    print(f"Chi nhanh {i+1}: ")
    
    # Duyet qua tung lop hoc
    for j in range(classrooms_branch):
        attendance_count = -1
        # Bay 1 so hoc vien am
        while attendance_count < 0:
            attendance_count = int(input(f"Nhap so hoc vien di hoc cua lop {j+1}: "))
            # Neu am chay lai
            if attendance_count < 0:
                print(f"Số học viên không hợp lệ. Vui lòng nhập lại.")
        # Danh gia trang thai lop
        if attendance_count == 0:
            print(f"Chi nhanh {i+1} - Lop {j+1} : Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái..")
        elif attendance_count >= 20:
            print(f"Chi nhanh {i+1} - Lop {j+1}: Lớp học ổn định")
        else:
            print(f"Chi nhanh {i+1} - Lop {j+1}:lớp cần được nhắc nhở theo dõi")
        
