from abc import ABC, abstractmethod


class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_code, full_name):
        self._emp_code = emp_code
        self._full_name = full_name.strip().upper()
        self.__working_hours = 0

    @property
    def working_hours(self):
        return self.__working_hours

    def _add_working_hours(self, hours):
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours

    @staticmethod
    def validate_employee_code(emp_code):
        if len(emp_code) != 10:
            return False
        if not emp_code.startswith("RKE"):
            return False
        return True

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        cls.base_salary_rate = new_rate




class Lecturer(BaseEmployee):
    def __init__(self, emp_code, full_name, teaching_slots=0):
        super().__init__(emp_code, full_name)
        self.teaching_slots = teaching_slots

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500000)

    def update_kpi(self, progress):
        if progress <= 0:
            print("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
            return
        print(f"Đạt {progress}% KPI giảng dạy.")

    def conduct_class(self):
        self.teaching_slots += 1
        self._add_working_hours(2)
        print("Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy.")
        print(f"Số ca dạy hiện tại: {self.teaching_slots} ca.")
        print("Số giờ làm việc tích lũy: +2 giờ.")




class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code, full_name, revenue_generated=0, kpi_target=100000000):
        super().__init__(emp_code, full_name)
        self.revenue_generated = revenue_generated
        self.kpi_target = kpi_target

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.revenue_generated * 0.05)

    def update_kpi(self, progress):
        if progress <= 0:
            print("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
            return
        self.revenue_generated += progress
        print("Cập nhật KPI thành công!")
        print(f"Doanh số tích lũy mới: {self.revenue_generated:,.0f} VND.")




class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_code, full_name, teaching_slots=0, revenue_generated=0, kpi_target=100000000):
        Lecturer.__init__(self, emp_code, full_name, teaching_slots)
        AdmissionStaff.__init__(self, emp_code, full_name, revenue_generated, kpi_target)

    def calculate_salary(self):
        salary_lecturer = (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500000)
        bonus_admission = self.revenue_generated * 0.05
        return salary_lecturer + bonus_admission

    def update_kpi(self, progress):
        if progress <= 0:
            print("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
            return
        self.revenue_generated += progress
        print("Cập nhật KPI thành công!")
        print(f"Doanh số tích lũy mới: {self.revenue_generated:,.0f} VND.")




class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee._emp_code}.")


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống TCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee._emp_code}.")


def execute_payroll(payment_service, employee, amount):
    try:
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        print("Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật")




def input_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
                continue
            return value
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")


def get_employee_type_label(emp):
    return type(emp).__name__




def hire_employee(employees):
    print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
    print("1. Lecturer (Giảng viên chuyên trách)")
    print("2. Admission Staff (Nhân viên Tuyển sinh)")
    print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")

    loai = input("Chọn loại nhân sự (1-3): ").strip()
    if loai not in ("1", "2", "3"):
        print("Lựa chọn không hợp lệ!")
        return None

    emp_code = input("Nhập mã nhân sự 10 ký tự: ").strip()
    if not BaseEmployee.validate_employee_code(emp_code):
        print("Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")
        return None

    full_name = input("Nhập họ và tên: ").strip()

    match loai:
        case "1":
            emp = Lecturer(emp_code, full_name)
            print("Tuyển dụng Giảng viên thành công!")
        case "2":
            emp = AdmissionStaff(emp_code, full_name)
            print("Tuyển dụng Nhân viên Tuyển sinh thành công!")
        case "3":
            emp = HybridManager(emp_code, full_name)
            print("Tuyển dụng Hybrid Manager thành công!")

    print(f"Tên nhân sự: {emp._full_name}")
    employees.append(emp)
    return emp


def view_employee_info(current_employee):
    print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
    if not current_employee:
        print("Chưa có nhân sự nào đang được chọn!")
        return

    emp = current_employee
    label = get_employee_type_label(emp)

    print(f"Loại nhân sự: {label}")
    print(f"Tổ chức: {emp.company_name}")
    print(f"Mã nhân sự: {emp._emp_code}")
    print(f"Họ và tên: {emp._full_name}")
    print(f"Số giờ làm việc: {emp.working_hours} giờ")

    if isinstance(emp, Lecturer):
        print(f"Số ca đã dạy: {emp.teaching_slots} ca")
    if isinstance(emp, AdmissionStaff):
        print(f"Doanh số mang về: {emp.revenue_generated:,.0f} VND")

    print(f"\nMRO (Thứ tự kế thừa): {[c.__name__ for c in type(emp).__mro__]}")


def update_performance(current_employee):
    print("\n--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
    if not current_employee:
        print("Chưa có nhân sự nào đang được chọn!")
        return

    emp = current_employee
    print("1. Ghi nhận tham gia đứng lớp (Chỉ dành cho Giảng viên/Hybrid)")
    print("2. Cập nhật tiến độ KPI / Doanh số")

    task = input("Chọn tác vụ (1-2): ").strip()

    match task:
        case "1":
            if isinstance(emp, Lecturer):
                emp.conduct_class()
            else:
                print("Chức năng này chỉ dành cho Giảng viên/Hybrid!")
        case "2":
            progress = input_positive_float("Nhập giá trị doanh số/KPI mới: ")
            emp.update_kpi(progress)
        case _:
            print("Lựa chọn không hợp lệ!")


def calculate_total_salary(current_employee):
    print("\n--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
    if not current_employee:
        print("Chưa có nhân sự nào đang được chọn!")
        return

    emp = current_employee
    label = get_employee_type_label(emp)
    total = emp.calculate_salary()

    print(f"Nhân sự: {emp._full_name} (Loại: {label})")
    print(f"Mức lương cơ sở hệ thống: {emp.base_salary_rate:,.0f} VND")
    print(f"Số giờ làm việc tích lũy: {emp.working_hours} giờ")
    print(f"Tổng lương thực nhận tháng này: {total:,.0f} VND")


def compare_and_merge_hours(current_employee, employees):
    print("\n--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
    if not current_employee:
        print("Chưa có nhân sự nào đang được chọn!")
        return

    others = [e for e in employees if e is not current_employee]
    if not others:
        print("Không có nhân sự nào khác để so sánh!")
        return

    print(f"Nhân sự hiện tại (A): {current_employee._full_name} (Giờ công: {current_employee.working_hours} giờ)")
    for i, e in enumerate(others, 1):
        print(f"{i}. {e._emp_code} ({e._full_name} - Giờ công: {e.working_hours} giờ)")

    try:
        idx = int(input("Chọn nhân sự đối ứng (B) từ danh sách: ")) - 1
    except ValueError:
        print("Vui lòng nhập số hợp lệ!")
        return

    if idx < 0 or idx >= len(others):
        print("Lựa chọn không hợp lệ!")
        return

    emp_b = others[idx]

    result_lt = current_employee < emp_b
    result_add = current_employee + emp_b

    if result_lt is NotImplemented:
        print("Không thể so sánh với đối tượng không hợp lệ!")
        return

    if result_lt:
        print(f"[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A ÍT HƠN nhân sự B.")
    else:
        print(f"[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A NHIỀU HƠN HOẶC BẰNG nhân sự B.")

    print(f"[Kết quả Tổng hợp (__add__)]: Tổng số giờ làm việc của cả 2 nhân sự là: {result_add} giờ.")


def disburse_payroll(current_employee):
    print("\n--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
    if not current_employee:
        print("Chưa có nhân sự nào đang được chọn!")
        return

    print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
    print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")

    choice = input("Chọn cổng ngân hàng (1-2): ").strip()

    try:
        amount = float(input("Nhập số tiền giải ngân: "))
    except ValueError:
        print("Số tiền không hợp lệ!")
        return

    match choice:
        case "1":
            service = VietcombankCorporateService()
        case "2":
            service = TechcombankCorporateService()
        case _:
            print("Lựa chọn không hợp lệ!")
            return

    execute_payroll(service, current_employee, amount)



def show_menu():
    print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
    print("1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng nhân sự)")
    print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
    print("3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)")
    print("4. Tổng hợp quỹ lương và ngân sách chi trả")
    print("5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)")
    print("6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)")
    print("7. Thoát chương trình")
    print("==============================================")


def main():
    employees = []
    current_employee = None

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-7): ").strip()

        match choice:
            case "1":
                new_emp = hire_employee(employees)
                if new_emp:
                    current_employee = new_emp
            case "2":
                view_employee_info(current_employee)
            case "3":
                update_performance(current_employee)
            case "4":
                calculate_total_salary(current_employee)
            case "5":
                compare_and_merge_hours(current_employee, employees)
            case "6":
                disburse_payroll(current_employee)
            case "7":
                print("Cảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

main()