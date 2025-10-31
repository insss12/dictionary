
dictionary={}


def kiem_tra():
    while True:
        find = input("nhap tu can tra trong tu dien").lower()
        if find == 0:
            break
        if find in dictionary:
            print(dictionary.get(find))
        else:
            print("không tìm thấy trong từ điển")

        tiep=input("ban co muon tiep tuc hay thoat (y/n)").lower()
        if tiep == "y":
            continue
        elif tiep == "n":
            break


def them():
    while True:
        add = input("nhap tu muon them vao tu dien").lower()
        adds= input("nghia tieng viet la j").lower()
        if add.isalpha() and adds.isalpha():
            dictionary[add]=adds
            print("them tu thanh cong")
            print(dictionary)
        else:
            print("invalid")

        tiep=input("ban co muon tiep tuc hay thoat (y/n)").lower()
        if tiep == "y":
            continue
        elif tiep == "n":
            break

def xoa():
    while True:
        dele=input("nhap tu ban muon xoa").lower()
        if dele == 0:
            break
        if dele in dictionary:
            del dictionary[dele]
            print("Da xoa thanh cong")
        tiep = input("ban co muon tiep tuc hay thoat (y/n)").lower()
        if tiep == "y":
            continue
        elif tiep == "n":
            break


print("-----------------")
print("TỪ ĐIỂN ANH VIỆT ")
print("-----------------")
print("1-Tra từ điển")
print("2-Thêm từ điển")
print("3-Xóa từ điển")
print("4-Thoát chương trình")
running=True
while running:
    print(f"tu dien hien tai{dictionary}")
    choice=int(input("ban muon lam j"))
    if choice == 1:
        kiem_tra()
    elif choice == 2:
        them()
    elif choice == 3:
        xoa()
    elif choice == 4:
        running=False
print("Cam on ban da su dung tu dien anh viet! Hen gap lai")