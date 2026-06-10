from itertools import combinations
def check_space(prompt):
    while True:
        value = input (prompt)
        if len(value) == 0:
            print ("Không được để trống!")
        else:
            return value


def add_team (teams):
    print ("--- NHẬP DANH SÁCH ---")
    input_new_teams = check_space("Nhập các đội (cách nhau bởi dấu phẩy): ")
    new_teams = input_new_teams.split(",")
    new_teams = [team.strip().upper() for team in new_teams]    
    print (f"Đã ghi nhận {len(new_teams)} đội: {new_teams}")
    teams.extend(new_teams)


def matches_calendar(teams):
    if len(teams) == 0:
        print ("Rỗng!")
    else:
        print ("--- LỊCH THI ĐẤU VÒNG BẢNG ---")
        calendar = list(combinations(teams, 2))
        for i, m in enumerate (calendar, start=1):
            print (f"{i}. {m[0]} VS {m[1]}")
        print (f"Tổng số trận: {len(calendar)} trận.")


def main ():
    teams_list = []
    while True:
        print ("""
        ============= ESPORTS MATCHMAKER =============
        1. Nhập danh sách Đội tuyển
        2. Tạo lịch thi đấu (Combinations)
        3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)
        4. Đóng hệ thống
        ==============================================""")

        choice = input ("Nhập lựa chọn: ")
        match choice:
            case "1":
                add_team(teams_list)
            case "2":
                matches_calendar(teams_list)

            case "4":
                print ("Thoát chương trình!")
                break
            case _:
                print ("Lựa chọn không hợp lệ!")
main()