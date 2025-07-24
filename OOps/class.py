from selenium import webdriver


class Computer:
    def config(self):
        print('16gb')

com1=Computer()
com2=Computer()

Computer.config(com1)
Computer.config(com2)