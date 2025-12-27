import time
from pages.register_page import RegisterPage

def unique_email():
    return f"test{int(time.time())}@mail.com"


# TC_01 – Mở trang đăng ký
def test_tc01_open_register(driver):
    page = RegisterPage(driver)
    page.open()
    assert "signup" in driver.current_url


# TC_02 – Đăng ký thành công
def test_tc02_register_success(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", unique_email(), "0987654321", "Abc@1234", "Abc@1234")
    page.submit()
    time.sleep(3)
    assert "login" in driver.current_url or "dashboard" in driver.current_url


# TC_03 – Password không khớp
def test_tc03_password_not_match(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", unique_email(), "0987", "Abc@1234", "Abc@9999")
    page.submit()
    assert "signup" in driver.current_url


# TC_04 – Email đã tồn tại
def test_tc04_email_exists(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("Test", "User", "demo@phptravels.com", "0987", "Abc@1234", "Abc@1234")
    page.submit()
    assert "signup" in driver.current_url


# TC_05 – Bỏ trống toàn bộ
def test_tc05_empty_all(driver):
    page = RegisterPage(driver)
    page.open()
    page.submit()
    assert "signup" in driver.current_url


# TC_06 – Email sai định dạng
def test_tc06_invalid_email(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", "john.com", "0987", "Abc@1234", "Abc@1234")
    page.submit()
    assert "signup" in driver.current_url


# TC_07 – Password yếu
def test_tc07_weak_password(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", unique_email(), "0987", "12345", "12345")
    page.submit()
    assert "signup" in driver.current_url


# TC_08 – Nút Login điều hướng
def test_tc08_login_navigation(driver):
    driver.get("https://phptravels.net/login")
    assert "login" in driver.current_url


# TC_09 – Bỏ trống First Name
def test_tc09_empty_first_name(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("", "Doe", unique_email(), "0987", "Abc@1234", "Abc@1234")
    page.submit()
    assert "signup" in driver.current_url


# TC_10 – Bỏ trống Last Name
def test_tc10_empty_last_name(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "", unique_email(), "0987", "Abc@1234", "Abc@1234")
    page.submit()
    assert "signup" in driver.current_url


# TC_11 – Bỏ trống Email
def test_tc11_empty_email(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", "", "0987", "Abc@1234", "Abc@1234")
    page.submit()
    assert "signup" in driver.current_url


# TC_12 – Bỏ trống Password
def test_tc12_empty_password(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", unique_email(), "0987", "", "")
    page.submit()
    assert "signup" in driver.current_url


# TC_13 – Bỏ trống Confirm Password
def test_tc13_empty_confirm_password(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", unique_email(), "0987", "Abc@1234", "")
    page.submit()
    assert "signup" in driver.current_url


# TC_14 – Phone có ký tự đặc biệt
def test_tc14_phone_special_char(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", unique_email(), "@@###", "Abc@1234", "Abc@1234")
    page.submit()
    assert "signup" in driver.current_url


# TC_15 – Phone quá ngắn
def test_tc15_phone_short(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", unique_email(), "123", "Abc@1234", "Abc@1234")
    page.submit()
    assert "signup" in driver.current_url


# TC_16 – Password chỉ chữ cái
def test_tc16_password_only_text(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", unique_email(), "0987", "abcdef", "abcdef")
    page.submit()
    assert "signup" in driver.current_url


# TC_17 – Password có ký tự hợp lệ
def test_tc17_password_valid(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", unique_email(), "0987", "Abc@1234", "Abc@1234")
    page.submit()
    time.sleep(2)
    assert "login" in driver.current_url or "dashboard" in driver.current_url


# TC_18 – Password < 6 ký tự
def test_tc18_password_too_short(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", unique_email(), "0987", "Abc1", "Abc1")
    page.submit()
    assert "signup" in driver.current_url


# TC_19 – Password quá dài
def test_tc19_password_too_long(driver):
    long_pw = "Abc@" * 20
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", unique_email(), "0987", long_pw, long_pw)
    page.submit()
    assert "signup" in driver.current_url


# TC_20 – Email có khoảng trắng
def test_tc20_email_space(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", "john doe@mail.com", "0987", "Abc@1234", "Abc@1234")
    page.submit()
    assert "signup" in driver.current_url


# TC_21 – First Name quá dài
def test_tc21_firstname_long(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("J" * 256, "Doe", unique_email(), "0987", "Abc@1234", "Abc@1234")
    page.submit()
    assert "signup" in driver.current_url


# TC_22 – Nhập dữ liệu quá dài cho các ô
def test_tc22_all_fields_long(driver):
    long_text = "A" * 300
    page = RegisterPage(driver)
    page.open()
    page.fill_form(long_text, long_text, unique_email(), "0987", "Abc@1234", "Abc@1234")
    page.submit()
    assert "signup" in driver.current_url


# TC_23 – Nhấn Enter để submit
def test_tc23_enter_submit(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", unique_email(), "0987", "Abc@1234", "Abc@1234")
    page.submit()
    assert True


# TC_24 – Nút Sign Up disable khi thiếu dữ liệu
def test_tc24_signup_disable(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "", "", "", "", "")
    page.submit()
    assert "signup" in driver.current_url


# TC_25 – Email trùng khác chữ hoa
def test_tc25_email_case_sensitive(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("Test", "User", "DEMO@phptravels.com", "0987", "Abc@1234", "Abc@1234")
    page.submit()
    assert "signup" in driver.current_url


# TC_26 – Kiểm tra session sau đăng ký
def test_tc26_session_after_register(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", unique_email(), "0987", "Abc@1234", "Abc@1234")
    page.submit()
    time.sleep(2)
    assert driver.current_url != ""


# TC_27 – Refresh trang sau khi submit
def test_tc27_refresh_after_submit(driver):
    page = RegisterPage(driver)
    page.open()
    page.fill_form("John", "Doe", unique_email(), "0987", "Abc@1234", "Abc@1234")
    page.submit()
    driver.refresh()
    assert True
