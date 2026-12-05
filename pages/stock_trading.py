class stock_trading:
    def __init__(self,page):
        self.page=page
        self.ver=page.locator('(//a[text()="Verticals"])[1]')
        self.tr1=page.locator('(//a[text()="Stock Trading"])[1]')
        self.cm1=page.locator('(//div[@class="cm-industry-choose-item-front"])[1]')
        self.cm2=page.locator('(//div[@class="cm-industry-choose-item-front"])[2]')
        self.cm3=page.locator('(//div[@class="cm-industry-choose-item-front"])[3]')
        self.madf1=page.locator('(//div[@class="cm-industry-services-item cm-bg-prop cm-pos-relative"])[1]')
        self.madf2=page.locator('(//div[@class="cm-industry-services-item cm-bg-prop cm-pos-relative"])[2]')
        self.madf3=page.locator('(//div[@class="cm-industry-services-item cm-bg-prop cm-pos-relative"])[3]')
        self.madf4=page.locator('(//div[@class="cm-industry-services-item cm-bg-prop cm-pos-relative"])[4]')
        self.madf5=page.locator('(//div[@class="cm-industry-services-item cm-bg-prop cm-pos-relative"])[5]')
        self.madf6=page.locator('(//div[@class="cm-industry-services-item cm-bg-prop cm-pos-relative"])[6]')
        self.feature_list=[self.cm1,self.cm2,self.cm3,self.madf1,self.madf2,self.madf3,self.madf4,self.madf5,self.madf6]
    def feature_click(self): 
             self.ver.click()
             self.tr1.click()
             for p in self.feature_list:                      
                p.hover()
                self.page.wait_for_timeout(2000)

