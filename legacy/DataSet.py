from selenium import webdriver 
from selenium.webdriver.common.by import By 
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException 
import time
import csv

class Main:
    
    # Function to initialize the webdriver
    def init_driver(self):
        service = webdriver.ChromeService("chromedriver.exe")
        #self.options = webdriver.ChromeOptions()
        options = webdriver.ChromeOptions()
        options.add_argument("--incognito")

        driver = webdriver.Chrome(service=service, options=options)
        return driver

    # Function to scrape products
    def main(self):
        # Initialize the webdriver
        self.driver = self.init_driver()
        self.url = "https://www.imdb.com/title/tt12037194/reviews?ref_=tt_urv"
        
        self.urls = [
            'https://www.imdb.com/title/tt0816692/reviews?ref_=tt_urv',
            'https://www.imdb.com/title/tt12037194/reviews?ref_=tt_urv',
            'https://www.imdb.com/title/tt0137523/reviews?ref_=tt_urv',
            'https://www.imdb.com/title/tt3480822/reviews?ref_=tt_urv',
            'https://www.imdb.com/title/tt10838180/reviews?ref_=tt_urv'
        ]

        try:
            open("the_file.csv", "w")
            
            js_code = "window.scrollTo(0, document.body.scrollHeight);"
            for link in self.urls:
                self.driver.get(link)
                time.sleep(2)

                while True:
                    try:
                        self.driver.execute_script(js_code)
                        more_button = self.driver.find_element(By.ID, "load-more-trigger")
                        more_button.click()
                        time.sleep(2)
                    except:
                        break

                class_for_user_review = "imdb-user-review"


                review_elements = self.driver.find_elements(By.CLASS_NAME, class_for_user_review)

                writer = csv.writer(open("the_file.csv", "a", encoding="utf-8", newline=""))

                for e in review_elements:
                    point = e.find_element(By.TAG_NAME, "span").text.split("/")[0]
                    text = e.find_element(By.CLASS_NAME, "text").text

                    if text == "" or point == "" or "|" in text:
                        continue

                    writer.writerow([text, point])

 
        except TimeoutException:
            print("Timeout: Main content did not load within expected time")
        except StaleElementReferenceException:
            print("Stale Element Reference: Element no longer exists on the page")
        finally:
            # Close the browser window
            self.driver.quit()

# Run the main program using Main calss
main = Main()
main.main()