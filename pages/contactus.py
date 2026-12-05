class contactus:
    def __init__(self,page):
        self.page=page
        self.cnt=page.locator('(//a[@href="https://www.tranktechnologies.com/contact-us"])[1]')

# Fill the form
        self.name= page.locator('(//input[@placeholder="Your Name"])[2]')   
        self.mail=page.locator('(//input[@placeholder="Your Mail"])[2]')
        self.otp=page.locator('(//input[@placeholder="Enter OTP"])[2]')
        self.company=page.locator('(//input[@placeholder="Your Company"])[2]')
        self.service1=page.locator('(//select[@name="service"])[2]')
        self.service2=page.locator('(//select[@name="service"])[2]')
        self.phone=page.locator('(//input[@placeholder="Your Phone"])[2]')
        self.message=page.locator('(//textarea[@placeholder="Message"])[2]')
# Webdevelopement
        self.wb=page.locator('//a[text()="Web Development"]')
        self.wb1=page.locator('//a[@href="https://www.tranktechnologies.com/cms-website-development-company"]')
        self.wb2=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[7]')
        self.wb3=page.locator('//a[@href="https://www.tranktechnologies.com/custom-web-portal-development-company"]')
#UI UX Design
        self.uud=page.locator('//a[@href="https://www.tranktechnologies.com/ui-ux-design-company"]')
        self.udd1=page.locator('//a[@href="https://www.tranktechnologies.com/mobile-app-design-company"]')
        self.udd2=page.locator('//a[@href="https://www.tranktechnologies.com/responsive-web-design-company"]')
        self.udd3=page.locator('//a[@href="https://www.tranktechnologies.com/brand-identity-design-services-company"]')
#App Developement
        self.apd=page.locator('(//a[@href="https://www.tranktechnologies.com/app-development-company"])[1]')
        self.apd1=page.locator('//a[@href="https://www.tranktechnologies.com/ios-mobile-app-development-company"]')
        self.apd2=page.locator('//a[@href="https://www.tranktechnologies.com/android-mobile-app-development-company"]')
        self.apd3=page.locator('//a[@href="https://www.tranktechnologies.com/hybrid-mobile-app-development-company"]')
        self.apd4=page.locator('//a[@href="https://www.tranktechnologies.com/cross-platform-mobile-app-development-company"]')
        self.apd5=page.locator('//a[@href="https://www.tranktechnologies.com/progressive-web-app-development-company"]')
#Graphic Design
        self.gd=page.locator('//a[@href="https://www.tranktechnologies.com/graphic-design-company"]')
        self.gd1=page.locator('//a[@href="https://www.tranktechnologies.com/logo-design-company"]')
        self.gd2=page.locator('//a[@href="https://www.tranktechnologies.com/banner-design-company"]')
        self.gd3=page.locator('//a[@href="https://www.tranktechnologies.com/packaging-design-company"]')
        self.gd4=page.locator('//a[@href="https://www.tranktechnologies.com/business-cards-design-company"]')
        self.de_list=[self.wb,self.wb1,self.wb2,self.wb3,self.uud,self.udd1,self.udd2,self.udd3,self.apd,self.apd1,self.apd2,self.apd3,self.apd4,self.apd5,self.gd,self.gd1,self.gd2,self.gd3,self.gd4]

        # New Window
        self.ecd=page.locator('(//i[@aria-hidden="true"])[3]')
        self.ecd1=page.locator('//a[@href="https://www.tranktechnologies.com/website-development-company"]')
        self.aad=page.locator('(//i[@aria-hidden="true"])[4]')
        self.aad1=page.locator('//a[@href="https://www.tranktechnologies.com/android-app-development-company"]')
        self.aad2=page.locator('(//a[@href="https://www.tranktechnologies.com/app-development-company"])[2]')
        self.aad_list=[self.aad1,self.aad2]
    def form_filling(self):
        self.cnt.click()
        self.page.wait_for_load_state("load")
        self.name.fill("Radha")
        self.mail.fill("radhu.prabakaran")
        self.otp.fill("123456")
        self.company.fill("ACEN")
        self.service1.click()
        self.service2.select_option("App Development")
        self.phone.fill("9659309955")
        self.message.fill("Intrested in app development contcat in submited mobile number")
        self.page.wait_for_timeout(5000)
    def dev_list_clicking(self):
        for a in self.de_list:
             a.click()
             self.page.wait_for_load_state("load")
             self.page.go_back()
             self.page.wait_for_load_state("load")
    def new_window(self):
             self.ecd.click()
             with self.page.context.expect_page() as new_page_info:
                self.ecd1.click()
                new_tab = new_page_info.value
                new_tab.wait_for_load_state("load")
                new_tab.close()
                new_tab.wait_for_load_state("load")
             self.aad.click()
             for a in self.aad_list:
                         with self.page.context.expect_page() as new_page_info:
                             a.click()
                         new_tab = new_page_info.value
                         new_tab.wait_for_load_state("load")
                         new_tab.close()

    