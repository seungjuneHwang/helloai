import requests
from bs4 import BeautifulSoup

def get_realtime_exchange_rate():
    # 네이버 금융 환율 페이지
    url = "https://finance.naver.com/marketindex/"
    response = requests.get(url)
    
    # 한글 깨짐 방지
    soup = BeautifulSoup(response.content.decode('euc-kr', 'replace'), 'html.parser')
    
    # 미국 USD 환율 정보가 있는 위치 찾기
    exchange_rate = soup.select_one(".head_info .value").text
    
    return exchange_rate

print("🔍 네이버 금융에서 실시간 환율을 가져오는 중...")
current_rate = get_realtime_exchange_rate()

print(f"현재 네이버 기준 1달러(USD)는 {current_rate}원입니다.")

# 콤마(,)를 제거하고 숫자로 변환하여 계산하기
rate_num = float(current_rate.replace(",", ""))
usd = float(input("계산할 달러($)를 입력하세요: "))
print(f"💵 결과: {usd * rate_num:,.0f}원입니다.")