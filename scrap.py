# This app scrap data from a website and saves it to a CSV file.


import requests
from bs4 import BeautifulSoup
import lxml
import csv
import time
import random


#url_text = 'https://www.booking.com/searchresults.html?ss=New+York&ssne=New+York&ssne_untouched=New+York&efdco=1&label=en-us-booking-desktop-m79qxY7kWn8ucO*IPPApGAS652734911659%3Apl%3Ata%3Ap1%3Ap2%3Aac%3Aap%3Aneg%3Afi%3Atikwd-51481728%3Alp9003792%3Ali%3Adec%3Adm&aid=2311236&lang=en-us&sb=1&src_elem=sb&src=searchresults&dest_id=20088325&dest_type=city&checkin=2025-08-29&checkout=2025-08-30&group_adults=2&no_rooms=1&group_children=0'

def web_scrap(web_url, file_name):

    print("Thank you for the sharing the url and file name!\n⏳\nProcessing the content!")
    
    num = random.randint(3, 7)

    time.sleep(num)

    header = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'}

    response = requests.get(web_url, headers=header)

    print(response.status_code)


    if response.status_code == 200:
        print ("Connected to the website")
        html_content = response.text

        # creating soup

        soup = BeautifulSoup(html_content, 'lxml')
        #print(soup.prettify())
        hotel_divs = soup.find_all('div', role='listitem')

        with open(f'{file_name}.csv', 'w', newline='', encoding='utf-8') as file_csv:

            writer = csv.writer(file_csv, quoting=csv.QUOTE_MINIMAL)

            writer.writerow(['hotel_name', 'locality', 'price', 'review', 'rating', 'total_guest_reviews', 'link'])


            for hotel in hotel_divs:
                hotel_name = hotel.find('div', class_='b87c397a13 a3e0b4ffd1').text.strip()
                hotel_name if hotel_name else 'N/A'
                
                location = hotel.find('span', class_='d823fbbeed f9b3563dd4').text.strip()
                location if location else 'N/A'
                
                price = hotel.find('span', class_='b87c397a13 ab607752a2').text.strip().replace('$','')
                price if price else 'N/A'
                
                review = hotel.find('div', class_='f63b14ab7a f546354b44 becbee2f63').text.strip()
                review if review else 'N/A'
                
                rating = hotel.find('div', class_='f63b14ab7a dff2e52086').text.strip()
                rating if rating else 'N/A'            
                
                total_guest_reviews = hotel.find('div', class_='fff1944c52 fb14de7f14 eaa8455879').text.strip().split()[0]
                total_guest_reviews if total_guest_reviews else 'N/A'
                
                link = hotel.find('a', href=True).get('href')
                link if link else 'N/A'


                # saving to csv file
                writer.writerow([hotel_name, location, price, review, rating, total_guest_reviews, link])

            '''
                
            print(hotel_name)
            print(location)
            print(price)
            print(review)
            print(rating)
            print(total_guest_reviews)
            print(link)
            
            '''
        print("Web scraping completed and data saved to CSV file.")
        
    else:
        print(f"Connection Failed! {response.status_code}")

if __name__ == "__main__":

    url = input("Please enter the url! : ")
    file_name = input("Please provide the file name! : ")

    web_scrap(url, file_name)