from datetime import date, timedelta

from playwright.sync_api import Page


class OrderPage:
    """Действия с формой заказа самоката."""

    URL = "/order"

    def __init__(self, page: Page):
        self.page = page

        # Шаг 1: «Для кого самокат»
        self.first_name = page.get_by_placeholder("* Имя")
        self.last_name = page.get_by_placeholder("* Фамилия")
        self.address = page.get_by_placeholder("* Адрес: куда привезти заказ")
        self.metro = page.get_by_placeholder("* Станция метро")
        self.phone = page.get_by_placeholder("* Телефон: на него позвонит курьер")
        self.next_button = page.get_by_role("button", name="Далее")

        # Шаг 2: «Про аренду»
        self.delivery_date = page.get_by_placeholder("* Когда привезти самокат")
        self.rent_period = page.get_by_text("* Срок аренды")
        self.black_color = page.get_by_label("чёрный жемчуг")
        self.comment = page.get_by_placeholder("Комментарий для курьера")
        # Кнопка «Заказать» есть и в шапке сайта, поэтому ищем ту,
        # что стоит рядом с кнопкой «Назад» внизу формы.
        self.order_button = (
            page.get_by_role("button", name="Назад")
            .locator("xpath=..")
            .get_by_role("button", name="Заказать")
        )
        self.confirm_button = page.get_by_role("button", name="Да")

        self.cookie_button = page.get_by_role("button", name="да все привыкли")

    def open(self):
        # Баннер про куки может перекрыть кнопки внизу страницы:
        # Playwright сам закроет его, как только он появится.
        self.page.add_locator_handler(
            self.cookie_button, lambda: self.cookie_button.click()
        )
        self.page.goto(self.URL)

    def fill_customer_info(
        self,
        first_name="Иван",
        last_name="Иванов",
        address="Москва Ленина 10",
        metro="Черкизовская",
        phone="+79991234567",
    ):
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.address.fill(address)
        if metro:
            self.metro.fill(metro)
            self.page.get_by_role("button", name=metro).click()
        self.phone.fill(phone)

    def go_next(self):
        self.next_button.click()

    def fill_rent_info(self, comment="Позвонить за час"):
        delivery = (date.today() + timedelta(days=3)).strftime("%d.%m.%Y")
        self.delivery_date.fill(delivery)
        self.delivery_date.press("Enter")
        self.rent_period.click()
        self.page.get_by_text("сутки", exact=True).click()
        self.black_color.check()
        self.comment.fill(comment)

    def submit_order(self):
        self.order_button.click()
        self.confirm_button.click()

    def error_message(self, text):
        return self.page.get_by_text(text)