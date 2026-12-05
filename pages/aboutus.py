class aboutus:
    def __init__(self,page):
        self.page=page
        self.abtus=page.locator('(//a[@href="https://www.tranktechnologies.com/about"])[1]')
        self.cy=page.locator('//select[@id="countrySelector"]')
        self.cy_list=["USA","UAE","India"]
    def cy_click(self): 
         self.abtus.click()
         for p in self.cy_list:                      
            self.page.wait_for_load_state("load")
            self.cy.click()
            self.cy.select_option(p)
            self.page.wait_for_timeout(5000)