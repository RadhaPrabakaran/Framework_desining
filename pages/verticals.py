class verticals:
    def __init__(self,page):
        self.page=page
        self.ver=page.locator('(//a[text()="Verticals"])[1]')
        #Trading Locators
        self.tr1=page.locator('(//a[text()="Stock Trading"])[1]')
        self.tr2=page.locator('(//a[@href="https://www.tranktechnologies.com/paper-trading-app-development-company"])[1]')
        self.tr3=page.locator('(//a[@href="https://www.tranktechnologies.com/cfd-trading-app-development-company"])[1]')
        self.tr4=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
        self.tr5=page.locator('(//a[@href="https://www.tranktechnologies.com/algo-trading-app-development-company"])[1]')
        self.tr6=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
        self.tr7=page.locator('(//a[@href="https://www.tranktechnologies.com/webportal-trading-development"])[1]')
        self.trading_options=[self.tr1,self.tr2,self.tr3,self.tr4,self.tr5,self.tr6,self.tr7]
        #Retail and Ecomerce
        self.re=page.locator('//strong[text()="Retail and Ecommerce"]')
        self.re1=page.locator('(//a[contains(text(),"eCommerce")])[1]')
        self.re2=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-app-development"])[1]')
        self.re_options=[self.re1,self.re2]

        self.hc=page.locator('(//strong[text()="Healthcare"])[1]')
        self.hc1= page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
        self.hc2= page.locator('(//a[@href="https://www.tranktechnologies.com/health-tracking-app"])[1]')
        self.hc_list=[self.hc1,self.hc2]
        self.ft=page.locator('//strong[text()="Fintech"]')
        self.ft1= page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
        self.ft2= page.locator('(//a[text()="Crypto"])[1]')
        self.ft_list=[self.ft1,self.ft2]
        self.ca=page.locator('//strong[text()="Custom App"]')
        self.ca1 = page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]')
        self.ca2 = page.locator('(//a[@href="https://www.tranktechnologies.com/erp-app-development-company"])[1]')
        self.ca3 = page.locator('(//a[text()="Travel"])[1]')
        self.ca4 = page.locator('(//a[text()="E-Learning"])[1]')
        self.ca5 = page.locator('(//a[@href="https://www.tranktechnologies.com/dating-app-development-company"])[1]')
        self.ca6 = page.locator('(//a[text()="Real Estate"])[1]')
        self.ca7 = page.locator('(//a[@href="https://www.tranktechnologies.com/custom-crm-development-company"])[1]')
        self.ca8 = page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
        self.ca_list=[self.ca1,self.ca2,self.ca3,self.ca4,self.ca5,self.ca6,self.ca7,self.ca8]
    def trading_options_clicking(self):
        for i in self.trading_options:
               self.ver.hover()
               i.click()
               self.page.wait_for_load_state("load")
               self.page.go_back()
               
    def re_option_clicking(self):
         for x in self.re_options:
              self.ver.hover()
              self.re.hover()
              x.click()
              self.page.wait_for_load_state("load")
              self.page.go_back()
              
    def hc_option_clicking(self):
          for y in self.hc_list:
               self.ver.hover() 
               self.hc.hover()
               y.click()
               self.page.wait_for_load_state("load")
               self.page.go_back()
               
    def ft_options_clicking(self):
          for l in self.ft_list: 
               self.ver.hover() 
               self.ft.hover()
               l.click()
               self.page.wait_for_load_state("load")
               self.page.go_back()
               
    def ca_options_clicking(self):
          for m in self.ca_list: 
               self.ver.hover() 
               self.ca.hover()
               m.click()
               self.page.wait_for_load_state("load")
               self.page.go_back()
               self.page.wait_for_load_state("load")      
