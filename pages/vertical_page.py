from conftest import page


class Vertical:
    def __init__(self,page):
        self.page=page
        self.vertical = page.locator('(//a[text()="Verticals"])[1]')
        self.trade = page.locator('//strong[text()="Trading"]')
        self.rae = page.locator('//strong[text()="Retail and Ecommerce"]')
        self.health = page.locator('//strong[text()="Healthcare"]')
        self.fintech = page.locator('//strong[text()="Fintech"]')
        self.custom_app = page.locator('//strong[text()="Custom App"]')

        #trading 

        self.stock_trading = page.locator('(//a[text()="Stock Trading"])[1]')
        self.pt = page.locator('(//a[text()="Paper Trading"])[1]')
        self.cfd = page.locator('(//a[text()="CFD Trading"])[1]')
        self.tap = page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
        self.at = page.locator('//a[text()="Algo Trading"]')
        self.ct = page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
        self.wt = page.locator('(//a[text()="Web Portal Trading"])[1]')

        # #retail and ecommerce

        self.ecom_web_dev = page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[2]')
        self.ecom_app_dev = page.locator('//a[text()="eCommerce App Development"]')

        #healthcare 
        self.dan = page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
        self.hta = page.locator('(//a[text()="Health tracking App"])[1]')

        # #fintech 
        self.psd = page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
        self.crypto = page.locator('(//a[text()="Crypto"])[1]')

        # #custome app 
        self.dap = page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
        self.crm = page.locator('(//a[text()="CRM Development"])[1]')
        self.hrm = page.locator('(//a[text()="HRM Development"])[1]')
        self.erp = page.locator('(//a[text()="ERP App Development"])[1]')
        self.travel = page.locator('(//a[text()="Travel"])[1]')
        self.e_learn = page.locator('(//a[text()="E-Learning"])[1]')
        self.dating_app = page.locator('(//a[text()="Dating App Development"])[1]')
        self.real_estate = page.locator('(//a[text()="Real Estate"])[1]')
        self.crm_d = page.locator('(//a[text()="CRM Development USA"])[1]')
    

    
    
    def mouse_hover_options(self):
        list = [self.trade, self.rae, self.health, self.fintech, self.custom_app]
        for i in list:
            self.vertical.hover()
            self.page.wait_for_timeout(1000)
            i.hover()
            self.page.wait_for_timeout(2000)

    def trading_option(self):
        list = [self.stock_trading, self.pt, self.cfd, self.tap, self.at, self.ct, self.wt]
        for i in list:
            self.vertical.hover()
            self.page.wait_for_timeout(1000)
            self.trade.hover()
            self.page.wait_for_timeout(1000)
            i.click()
            self.page.wait_for_timeout(2000)
            self.page.go_back()
            self.page.wait_for_timeout(2000)

    def ecommerce_option(self):
        ecom_list = [self.ecom_web_dev, self.ecom_app_dev]
        for i in ecom_list:
            self.vertical.hover()
            self.page.wait_for_timeout(1000)
            self.rae.hover()
            self.page.wait_for_timeout(1000)
            i.click()
            self.page.wait_for_load_state("domcontentloaded")
            self.page.go_back()
            self.page.wait_for_load_state("domcontentloaded")

    def healthcare_options(self):
        healthcare_list = [self.dan, self.hta]
        for i in healthcare_list:
            self.vertical.hover()
            self.page.wait_for_timeout(1000)
            self.health.hover()
            self.page.wait_for_timeout(1000)
            i.click()
            self.page.wait_for_timeout(1000)
            self.page.go_back()
            self.page.wait_for_timeout(2000)
    
    def fintech_ops(self):
        fintech_list = [self.psd, self.crypto]
        for i in fintech_list:
            self.vertical.hover()
            self.page.wait_for_timeout(1000)
            self.fintech.hover()
            self.page.wait_for_timeout(1000)
            i.click()
            self.page.wait_for_timeout(1000)
            self.page.go_back()
            self.page.wait_for_timeout(2000)

    def customer_ops(self):
        custom_app_list = [self.dap, self.crm, self.hrm, self.erp, self.travel, self.e_learn, self.dating_app, self.real_estate, self.crm_d]
        for i in custom_app_list:
            self.vertical.hover()
            self.page.wait_for_timeout(1000)
            self.custom_app.hover()
            self.page.wait_for_timeout(1000)
            i.click()
            self.page.wait_for_timeout(1000)
            self.page.go_back()
            self.page.wait_for_timeout(1000)