grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print('--- BẢNG ĐIỂM HỌC SINH ---')
    print(f"{'Mã Sv':<6}|{'Tên Học Sinh':<25}|{'Điểm Toán':<15}|{'Điểm Anh':<15}|{'ĐTB':<10}")
    print('-'*70)

    for stu in book:
        avg_score = (stu['info'][0] + stu['info'][1]) / 2
        print(f"{stu['id']:<6}|{stu['name']:<25}|{stu['info'][0]:<15}|{stu['info'][1]:<15}|{avg_score:<10}")

    print('-'*70)

def add_student(book):
    while True:
        input_id = input('Nhập mã học sinh mới: ').strip().upper()
        exits = False
        for stu in book:
            if stu['id'] == input_id:
                exits = True
                print('Lỗi: Mã học sinh SV01 đã tồn tại! Vui lòng nhập mã khác.')
                break
        if exits == False:
            break
    input_name = input('Nhập tên học sinh: ').strip()
    input_math = input('Nhập điểm Toán: ')
    input_eng = input('Nhập điểm Anh: ')

    new_student = {
        'id': input_id,
        'name': input_name,
        'info': (float(input_math), float(input_eng))
    }

    book.append(new_student)

def update_scores(book):
    while True:
        chek_id = input('Nhập mã học sinh cần cập nhật: ').strip().upper()

        student = None

        for stu in book:
            if stu['id'] == chek_id:
                student = stu
                break

        if student:
            break
        else:
            print('Lỗi: Không tìm thấy mã học sinh!')

    new_math = input('Nhập điểm Toán mới: ')
    new_eng = input('Nhập điểm Anh mới: ')

    student['info'] = (float(new_math), float(new_eng))

    print('Cập nhật thành công')

def delete_student(book):
    delete_id = input("Nhập mã học sinh cần xóa: ").strip()

    for i in range(len(book)):
        if book[i]['id'] == delete_id:
            book.pop(i)
            print(f"Thành công: Đã xóa hồ sơ học sinh {delete_id} khỏi hệ thống!")
            return

    print("Lỗi: Không tìm thấy mã học sinh!")

choice = 0

while choice != 5:
    choice = input('''
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
Chọn chức năng (1-5): ''')
    
    if not choice.isdigit():
        print('Nhap so nguyen!!!')
    else:
        choice = int(choice)
        match choice:
            case 1:
                display_grades(grade_book)

            case 2:
                add_student(grade_book)

            case 3:
                update_scores(grade_book)

            case 4:
                delete_student(grade_book)

            case 5:
                print('Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!')

            case _:
                print('Loi! Nhap 1-5')