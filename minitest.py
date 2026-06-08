students = [
    {
        'id': 'SV001', 
        'name': 'Nguyen Van A', 
        'math_score': 8.5, 
        'phy_score': 7.0, 
        'chem_score': 9.0
    }
]

def list_students(list_stu):
    if not list_stu:
        print('Danh sách sinh viên trống!')
        return
    print('-'*100)
    print(f'{'DANH SÁCH SINH VIÊN':^100}')
    print('-'*100)
    print(f"{'Mã SV':<5} | {'Tên SV':<20} | {'Điểm Toán':<10} | {'Điểm Lý':<10} | {'Điểm Hóa':<10} | {'Điểm TB':<10} | {'Xếp loại':<10}")
    print('-'*100)
    for student in list_stu:
        avg_score = (student['math_score'] + student['phy_score'] + student['chem_score']) / 3
        round_avg = round(avg_score, 2)
        if round_avg < 5:
            rank = 'Yếu'
        elif round_avg < 7:
            rank = 'Trung bình'
        elif round_avg < 8:
            rank = 'Khá'
        else:
            rank = 'Giỏi'
        print(f"{student['id']:<5} | {student['name']:<20} | {student['math_score']:<10} | {student['phy_score']:<10} | {student['chem_score']:<10} | {round_avg:<10} | {rank:<10}")
    print('-'*100) 
    
def find_student(list_stu, student_id):
    for student in list_stu:
        if student_id.upper().strip() == student['id']:
            return student
    return

def input_score(prompt):
    while True:
        try:
            score = float(input(prompt))
            if score >= 0 and score <= 10:
                return score
            print('Điểm số phải từ 0 dến 10')
        except ValueError:
            print('Điểm phải là số')

def add_student(list_stu):
    new_id = input('Nhập id SV mới: ').strip().upper()
    if not new_id:
        print('ID không được để trống')
        return
    find_stu = find_student(list_stu, new_id)
    if find_stu is not None:
        print(f'SV có ID {new_id} đã tồn tại')
        return
    new_name = input('Nhập tên SV mới: ').strip().lower().title()
    if not new_name:
        print('Tên không được để trống')
        return
    new_math = input_score('Nhập điểm Toán: ')
    new_phy = input_score('Nhập điểm Lý: ')
    new_chem = input_score('Nhập điểm Hóa: ')
    list_stu.append({
        'id': new_id,
        'name': new_name,
        'math_score': new_math,
        'phy_score': new_phy,
        'chem_score': new_chem
    })
    print(f'Thêm SV có id {new_id} thành công')
    
def update_student_score(list_stu):
    update_id = input('Nhập mã SV cần sửa điểm: ').strip().upper()
    find_stu = find_student(list_stu, update_id)
    if find_stu is None:
        print(f'Không tìm thấy SV có ID {update_id}')
        return  
    print(f'Đang cập nhật điểm SV có id {update_id}')
    update_math = input_score('Nhập điểm Toán cần sửa: ')
    update_phy = input_score('Nhập điểm Lý cần sửa: ')
    update_chem = input_score('Nhập điểm Hóa cần sửa: ')
    find_stu['math_score'] = update_math
    find_stu['phy_score'] = update_phy
    find_stu['chem_score'] = update_chem
    print(f'Cập nhật điểm SV có id {update_id} thành công')

def delete_student(list_stu):
    delete_id = input('Nhập mã SV cần xóa: ').strip().upper()
    find_stu = find_student(list_stu, delete_id)
    if find_stu is None:
        print(f'Không tìm thấy SV có ID {delete_id}')
        return      
    confim = input('Bạn có muốn xóa sinh viên này(y/n): ').lower()
    if confim == 'y':
        list_stu.remove(find_stu)
        print(f'Đã xóa SV có id {delete_id} thành công')
    elif confim == 'n':
        print('Đã hủy thao tác xóa')
    else:
        print('Tự động hủy xóa do nhập ngoài y/n')

def filter_by_id_or_name(list_stu):
    print("""--- Tìm kiếm sinh viên ---
1. Tìm chính xác theo mã sinh viên
2. Tìm gần đúng theo tên sinh viên.""")
    choose = input('Nhập phương thúc cần tìm: ').strip()
    if choose == '1':
        find = input('Nhập ID SV cần tìm: ').strip().upper()
        if not choose:
            print('Mã không được trống')
            return    
        find_stu = find_student(list_stu, find)
        if find_stu is None:
            print(f'Không tìm thấy SV có ID {find}')
            return    
        print("--- THÔNG TIN SINH VIÊN ---")
        list_students(find_stu)
        

def main():
    while True:
        print("""
====================================== 
     QUẢN LÝ DANH SÁCH SINH VIÊN
======================================
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xoá sinh viên
5. Tìm kiếm sinh viên
6. Thống kê điểm TB
7. Phân loại học lực
8. Thoát chương trình
======================================""")
        choice = input('Nhập lựa chọn (1-5): ')
        match choice:
            case '1':
                list_students(students)
            case '2':
                add_student(students)
            case '3':
                update_student_score(students)
            case '4':
                delete_student(students)
            case '5':
                filter_by_id_or_name(students)
            case '8':
                print('Tạm biệt!')               
main()                