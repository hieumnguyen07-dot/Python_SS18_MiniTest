players = []

def calculate_performance(matches, goals, assists):
    return (matches * 1) + (goals * 3) + (assists * 2)

def classify_performance(score):
    if score < 15: return "Cần thanh lý / Cho mượn"
    if score < 30: return "Dự bị chiến lược"
    if score < 50: return "Trụ cột đội bóng"
    return "Ngôi sao đẳng cấp"

def display_players(player_list):
    if not player_list:
        print("Danh sách hiện đang trống!!!!")
        return
    
    print(f"{'Mã CT':<10} | {'Họ tên':<20} | {'Trận':<5} | {'Bàn':<5} | {'Kiến tạo':<8} | {'Điểm':<6} | {'Phân loại'}")
    for p in player_list:
        print(f"{p['id']:<10} | {p['name']:<20} | {p['matches']:<5} | {p['goals']:<5} | {p['assists']:<8} | {p['score']:<6} | {p['rank']}")

def add_player():
    p_id = input("Nhập mã cầu thủ: ").strip()
    if not p_id or any(p['id'] == p_id for p in players):
        print("Lỗi: Mã cầu thủ không hợp lệ hoặc đã tồn tại!")
        return

    name = input("Nhập họ tên: ").strip()
    if not name:
        print("Lỗi: Tên không được để trống!")
        return

    try:
        matches = int(input("Số trận (0-50): "))
        if not (0 <= matches <= 50): raise 
        ValueError
        goals = int(input("Số bàn thắng: "))
        assists = int(input("Số kiến tạo: "))

        if goals < 0 or assists < 0: raise 
        ValueError
    except ValueError:
        print("Lỗi: Dữ liệu nhập vào phải là số hợp lệ!")
        return

    score = calculate_performance(matches, goals, assists)
    players.append({
        'id': p_id, 'name': name, 'matches': matches,
        'goals': goals, 'assists': assists, 'score': score,
        'rank': classify_performance(score)
    })
    print("Thêm cầu thủ thành công!")

def update_player():
    p_id = input("Nhập mã CT cần cập nhật: ")
    for p in players:
        if p['id'] == p_id:
            p['matches'] = int(input("Nhập số trận mới: "))
            p['goals'] = int(input("Nhập số bàn thắng mới: "))
            p['assists'] = int(input("Nhập số kiến tạo mới: "))
            p['score'] = calculate_performance(p['matches'], p['goals'], p['assists'])
            p['rank'] = classify_performance(p['score'])
            print("Cập nhật thành công!")
            return
    print("Không tìm thấy mã cầu thủ!")

def delete_player():
    p_id = input("Nhập mã CT cần thanh lý: ")
    for i, p in enumerate(players):
        if p['id'] == p_id:
            confirm = input(f"Bạn có chắc muốn xóa {p['name']} không? (Y/N): ")
            if confirm.lower() == 'y':
                players.pop(i)
                print("Đã xóa cầu thủ.")
            return
    print("Không tìm thấy mã cầu thủ!")

def statistic_players():
    stats = {}
    for p in players:
        stats[p['rank']] = stats.get(p['rank'], 0) + 1
    print("---------------------THỐNG KÊ PHONG ĐỘ-----------------------")
    for rank, count in stats.items():
        print(f"{rank}: {count} cầu thủ")

def menu():
    while True:
        print("-------------------------------------------------------------")
        print("|                LUYỆN TẬP QUẢN LÝ CẦU THỦ                  |")
        print("-------------------------------------------------------------")
        print("|1. Hiển thị danh sách cầu thủ                              |")
        print("|2. Tiếp nhận cầu thủ mới                                   |")
        print("|3. Cập nhật thông tin và chỉ số                            |")
        print("|4. Xóa cầu thủ (Thanh lý hợp đồng)                         |")
        print("|5. Tìm kiếm cầu thủ                                        |")
        print("|6. Thống kê phân loại phong độ                             |")
        print("|7. Đánh giá phong độ tự động                               |")
        print("|8. Thoát chương trình                                      |")
        print("-------------------------------------------------------------")
        
        choice = input("Chọn chức năng: ")
        
        if choice == '1': 
            display_players(players)
        elif choice == '2': 
            add_player()
        elif choice == '3': 
            update_player()
        elif choice == '4': 
            delete_player()
        elif choice == '5': 
            key = input("Tìm kiếm theo mã/tên: ").lower()
            results = [p for p in players if key in p['id'].lower() or key in p['name'].lower()]
            display_players(results)
        elif choice == '6': 
            statistic_players()
        elif choice == '7': 
            print("")
        elif choice == '8':
            print("Kết thúc chương trình. Chào tạm biệt!")
            break

if __name__ == "__main__":
    menu()