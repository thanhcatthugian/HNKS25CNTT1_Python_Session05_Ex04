while True: 
    is_correct = False
    amount_of_branch = int(input("Nhập số lượng chi nhánh: "))
    if amount_of_branch <=0:
        print("Số lượng chi nhánh không hợp lệ, hủy nhập liệu")
        break
    else:
        amount_of_class = int(input("Nhập só lượng lớp học: "))
    if amount_of_class <= 0:
        print("Số lượng lớp học không hợp lệ, hủy nhập liệu")
        break;
    for i in range(1,amount_of_branch+1):
        print(f"Chi nhánh {i}: ")
        for j in range(1,amount_of_class+1):
            while is_correct == False:
                amount_of_student = int(input(f"Nhập số lượng sinh viên lớp {j}: "))
                if amount_of_student < 0:
                    print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                    continue;
                elif amount_of_student == 0:
                    print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
                    break;
                else:
                    if amount_of_student >=20:
                        comment = "Lớp học ổn định"
                    elif amount_of_student < 20:
                        comment= "Lớp cần được nhắc nhở theo dõi"
                    is_correct = True
                print(f"Chi nhánh {i} - Lớp {j}: {comment}")
            is_correct = False

'''
    Dùng if-else để kiểm tra điều kiện của các dữ liệu được đưa vào 
    Sau khi dữ liệu về số lượng lớp học cũng như chi nhanh đã hợp lệ, sử dụng vòng lặp kép để nhập liệu
    Đặt nhập liệu số lượng học sinh trong vòng lặp while để hỗ trợ việc kiểm tra nhập liệu
    Sau khi nhập liệu hợp lý, thêm đánh giá về lớp học thông qua if-else
    Sau khi in ra nhận xét, thông tin về lớp và chi nhánh được nhập, gán lại giá trị cho biến cờ vòng lặp while cho lần nhập liệu kế tiếp 
'''
