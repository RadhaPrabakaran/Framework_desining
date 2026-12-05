class technoligies:
    def __init__(self,page):
        self.page=page
        self.tec=page.locator('(//a[text()="Technologies"])[1]')
#Ecommerce developement
        self.ed1=page.locator('(//a[@href="https://www.tranktechnologies.com/magento-development"])[1]')
        self.ed2=page.locator('(//a[@href="https://www.tranktechnologies.com/opencart-development"])[1]')
        self.ed3=page.locator('(//a[@href="https://www.tranktechnologies.com/codeigniter-development"])[1]')
        self.ed4=page.locator('(//a[@href="https://www.tranktechnologies.com/wordpress-development"])[1]')
        self.ed5=page.locator('(//a[@href="https://www.tranktechnologies.com/big-commerce"])[1]')
        self.ed6=page.locator('(//a[@href="https://www.tranktechnologies.com/shopify-development"])[1]')
        self.ed7=page.locator('(//a[@href="https://www.tranktechnologies.com/cs-cart-development"])[1]')
        self.ed8=page.locator('(//a[@href="https://www.tranktechnologies.com/node-js-development"])[1]')
        self.ed9=page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
        self.ed10=page.locator('(//a[@href="https://www.tranktechnologies.com/woocommerce-development"])[1]')
        self.ed11=page.locator('(//a[@href="https://www.tranktechnologies.com/laravel-development"])[1]')
        self.ed12=page.locator('(//a[@href="https://www.tranktechnologies.com/prestashop-development"])[1]')
        self.ed13=page.locator('(//a[@href="https://www.tranktechnologies.com/drupal-development"])[1]')
        self.ed14=page.locator('(//a[@href="https://www.tranktechnologies.com/wix-development"])[1]')
        self.ed15=page.locator('(//a[@href="https://www.tranktechnologies.com/joomla-development"])[1]')
        self.ed16=page.locator('(//a[@href="https://www.tranktechnologies.com/react-js-development"])[1]')
        self.ed17=page.locator('(//a[@href="https://www.tranktechnologies.com/express-js-development"])[1]')
        self.ed_list=[self.ed1,self.ed2,self.ed3,self.ed4,self.ed5,self.ed6,self.ed7,self.ed8,self.ed9,self.ed10,self.ed11,self.ed12,self.ed13,self.ed14,self.ed15,self.ed16,self.ed17]
        self.mad=page.locator('//strong[text()="Mobile App Development"]')
        self.mad1=page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
        self.mad2=page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
        self.mad3=page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
        self.mad4=page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
        self.mad5=page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
        self.mad6=page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')
        self.mad7=page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
        self.mad8=page.locator('(//a[@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')
        self.mad_list=[self.mad1,self.mad2,self.mad3,self.mad4,self.mad5,self.mad6,self.mad7,self.mad8]
        self.ai= page.locator('//strong[text()="Artificial Intelligence"]')
    
     
    def ecommerce_options_clicking(self):
        for n in self.ed_list:
                    self.tec.hover()
                    n.click()
                    self.page.wait_for_load_state("load")
                    self.page.go_back()
                    self.page.wait_for_load_state("load")
                    self.page.wait_for_timeout(1000)
    def mad_options_clicking(self):
            for o in self.mad_list:
                        self.tec.hover()
                        self.mad.hover()
                        o.click()
                        self.page.wait_for_load_state("load")
                        self.page.go_back()
                        self.page.wait_for_load_state("load")
                        self.page.wait_for_timeout(1000)
    def ai_options_clicking(self):
                        self.tec.hover()
                        self.ai.hover()
                        self.page.wait_for_timeout(1000)
