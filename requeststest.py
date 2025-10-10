import requests

#Get 요청 보내기
response = requests.get(
    "https://www.google.com/?hl=ko",
    params={'q' : '검색어', 'page' : 1}
)

#HTTP 요청이 성공했는지 확인
response.raise_for_status()
# 만약 요청이 실패(예 : 404, 500)하면 예외가 발생
# 성공하면 아무 일도 일어나지 않음

#응답 본문 확인
print(response.text)