from element import BasePageElement
from locator import MainPageLocators

class SearchTextElement(BasePageElement):
    locator="q"

class BasePage(object):

    def __init__(self,driver):
        self.driver=driver

class MainPage(BasePage):

    def is_title_matches(self)->bool:
        return "Python" in self.driver.title
    
    def click_go_button(self):
        go_button=self.driver.find_element(*MainPageLocators.GO_BUTTON)
        go_button.click()

class SearchResultsPage(BasePage):

    def is_results_found(self):
        return "No results found."not in self.driver.page_source