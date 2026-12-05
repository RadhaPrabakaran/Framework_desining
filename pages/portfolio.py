class portfolio:
    def __init__(self,page):
        self.page=page
        self.por=page.locator('//a[@href="https://www.tranktechnologies.com/portfolio"]')

        self.vm1=page.locator('//a[@href="https://www.icshomework.in/"]')
        self.vm2=page.locator('//a[@href="https://www.wingspharma.com/"]')
        self.vm3=page.locator('//a[@href="https://arenasonipat.com/"]')
        self.vm4=page.locator('//a[@href="https://home360stores.com/"]')
        self.vm5=page.locator('(//a[text()="View More"])[5]')
        self.vm6=page.locator('//a[@href="https://cordscable.tranktechnologies.com/"]')
        self.vm_list=[self.vm1,self.vm2,self.vm3,self.vm4,self.vm6]

    def page_click(self):
            self.por.click()
            self.page.wait_for_timeout(5000)
            self.vm5.click()
            for a in self.vm_list:
                with self.page.context.expect_page() as new_page_info:
                 a.click()
                new_tab = new_page_info.value
                new_tab.wait_for_load_state("domcontentloaded")
                new_tab.close()
