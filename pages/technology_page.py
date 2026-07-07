from conftest import page


class Technology:
    def __init__(self,page):
        self.page=page
        self.technology = page.locator('(//a[text()="Technologies"])[1]')
        self.ecom_dev = page.locator('(//strong[text()="eCommerce Development"])[1]')
        self.mobile_app_dev = page.locator('(//strong[text()="Mobile App Development"])[1]')
        self.ai = page.locator('(//strong[text()="Artificial Intelligence"])[1]')

        # ecom dev ops
        self.magento = page.locator('(//a[text()="Magento Development"])[1]')
        self.opencart = page.locator('(//a[text()="Opencart Development"])[1]')
        self.codeig = page.locator('(//a[text()="Codeigniter Development"])[1]')
        self.wordpress = page.locator('(//a[text()="WordPress Development"])[1]')
        self.big_commerce = page.locator('(//a[text()="Big Commerce"])[1]')
        self.shopify = page.locator('(//a[text()="Shopify Development"])[1]')
        self.cs_cart = page.locator('(//a[text()="CS-Cart Development"])[1]')
        self.node_js = page.locator('(//a[text()="Node JS Development"])[1]')
        self.nop_com = page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
        self.woo_com = page.locator('(//a[text()="Woo Commerce"])[1]')
        self.laravel = page.locator('(//a[text()="Laravel Development"])[1]')
        self.prestashop = page.locator('(//a[text()="Prestashop Development"])[1]')
        self.drupal = page.locator('(//a[text()="Drupal Development"])[1]')
        self.wix = page.locator('(//a[text()="Wix Development"])[1]')
        self.joomla = page.locator('(//a[text()="Joomla Development"])[1]')
        self.react_js = page.locator('(//a[text()="React JS Development"])[1]')
        self.express_js = page.locator('(//a[text()="Express JS Development"])[1]')

        

    def ecom_dev_options(self):
        ecom_dev_list = [self.magento, self.opencart, self.codeig, self.wordpress, self.big_commerce, self.shopify, self.cs_cart, self.node_js, self.nop_com, self.woo_com, self.laravel, self.prestashop, self.drupal, self.wix, self.joomla, self.react_js, self.express_js]
        for i in ecom_dev_list:
            self.technology.hover()
            self.page.wait_for_timeout(1000)
            self.ecom_dev.hover()
            self.page.wait_for_timeout(1000)
            i.click()
            self.page.wait_for_timeout(1000)
            self.page.go_back()
            self.page.wait_for_timeout(1000)
