import unittest
from selenium import webdriver
import page

class PythonOrgSearch(unittest.TestCase):
    """A sample test class to show how page object works"""

    def setUp(self):
        self.driver=webdriver.Chrome()
        self.driver.get("http://www.python.org")

    
    def test_search_in_python_org(self):
        """Tests python.org search feature."""
        mainPage=page.MainPage(self.driver)
        assert (mainPage.is_title_matches(),"python.org title doesn't match.")
        mainPage.search_text_element="pycon"
        mainPage.click_go_button()
        search_results_page=page.SearchResultsPage(self.driver)
        self.assertTrue(search_results_page.is_results_found(), "No results found.")

    def tearDown(self):
        self.driver.close()

if __name__=="__main__":
    unittest.main()