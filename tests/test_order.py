from playwright.sync_api import expect

from pages.order_page import OrderPage


def test_successful_order_shows_confirmation(page):
    """Заказ с корректными данными оформляется и показывает подтверждение."""
    order_page = OrderPage(page)
    order_page.open()

    order_page.fill_customer_info()
    order_page.go_next()
    order_page.fill_rent_info()
    order_page.submit_order()

    expect(page.get_by_text("Заказ оформлен")).to_be_visible()


def test_empty_first_name_shows_validation_error(page):
    """Пустое имя не даёт перейти дальше и показывает ошибку."""
    order_page = OrderPage(page)
    order_page.open()

    order_page.fill_customer_info(first_name="")
    order_page.go_next()

    expect(order_page.error_message("Введите корректное имя")).to_be_visible()
    expect(order_page.next_button).to_be_visible()


def test_invalid_phone_format_shows_validation_error(page):
    """Телефон в неверном формате не даёт перейти дальше и показывает ошибку."""
    order_page = OrderPage(page)
    order_page.open()

    order_page.fill_customer_info(phone="123")
    order_page.go_next()

    expect(order_page.error_message("Введите корректный номер")).to_be_visible()
    expect(order_page.next_button).to_be_visible()