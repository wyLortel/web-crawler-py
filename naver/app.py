#크롤링 라이브러리
import requests
from bs4 import BeautifulSoup

naver_data = requests.get('https://finance.naver.com/item/sise.nhn?code=005930')

# print(naver_data.content)

#http 상태코드 출력
print(naver_data.status_code)

soup = BeautifulSoup(naver_data.content , 'html.parser')
print(soup.find_all("strong" , id="_nowVal")[0].text)
print(soup.find_all("span" , id="_quant")[0].text)
print(soup.find_all("span" , class_="blind")[0].text)

