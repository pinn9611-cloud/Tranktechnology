from conftest import page


class BlogContact:
    def __init__(self,page):
        self.page=page
        self.blog = page.locator('(//a[text()="Blog"])[1]').click()
        self.app_dev = page.locator('(//a[text()="App Development"])[1]')
        self.web_dev = page.locator('(//a[text()="Web Development"])[1]')
        self.soft_dev = page.locator('(//a[text()="Software Development"])[1]')
        self.digital_mar = page.locator('(//a[text()="Digital Marketing"])[1]')
        self.email_mark = page.locator('(//a[text()="Email Marketing"])[1]')
        self.ai_dev = page.locator('(//a[text()="Artificial Intelligence"])[2]')
        self.ui_ux = page.locator('(//a[text()="UI UX Design"])[1]')

    def blog_ops(self):
        blog_list = [self.app_dev, self.web_dev, self.soft_dev, self.digital_mar, self.email_mark, self.ai_dev, self.ui_ux]
        for i in blog_list:
            i.click()
            self.page.wait_for_timeout(1000)
            self.page.go_back()
            self.page.wait_for_timeout(2000)
    
    def contact_us(self):
        #contact
        self.contact_us = self.page.locator('(//a[text()="Contact us"])[1]').click()
        self.page.wait_for_timeout(2000)
        self.name = self.page.locator('(//input[@name="name"])[2]').fill("Santosh")
        self.email = self.page.locator('(//input[@name="email"])[2]').fill("abc@gmail.com")
        self.company = self.page.locator('(//input[@name="company"])[2]').fill("redcloud")
        self.service = self.page.locator('(//select[@name="service"])[2]')
        self.service.select_option('App Development')
        self.phone = self.page.locator('(//input[@name="phone"])[2]').fill('1234567890')
        self.message = self.page.locator('(//textarea[@name="message"])[2]').type("if you have any doubts please contact us")
        self.page.wait_for_timeout(3000)