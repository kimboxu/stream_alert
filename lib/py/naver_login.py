import json
from playwright.sync_api import sync_playwright

def save_naver_session():
    with sync_playwright() as p:
        # 1GB 램 최적화 및 원격 디버깅 포트(9222) 오픈
        browser = p.chromium.launch(
            headless=True,
            args=[
                "--remote-debugging-port=9222",
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--disable-gpu",
                "--js-flags=--max-old-space-size=256"
            ]
        )
        context = browser.new_context(
            locale="ko-KR",
            timezone_id="Asia/Seoul",
            viewport={"width": 1280, "height": 800}
        )
        page = context.new_page()
        page.goto("https://naver.com")

        print("내 PC에서 SSH 터널 연결 후 chrome://inspect 에서 로그인을 완료하세요.")
        input("치지직(https://naver.com) 접속까지 마쳤다면 Enter를 누르세요...")

        # 브라우저 User-Agent와 쿠키 저장
        user_agent = page.evaluate("navigator.userAgent")
        cookies = context.cookies("https://naver.com")
        cookie_dict = {c["name"]: c["value"] for c in cookies if c["name"] in ["NID_AUT", "NID_SES"]}

        with open("chzzk_session.json", "w", encoding="utf-8") as f:
            json.dump({"user_agent": user_agent, "cookies": cookie_dict}, f, ensure_ascii=False, indent=2)

        print("저장 완료:", list(cookie_dict.keys()))
        browser.close()  # 메모리 반환을 위해 즉시 종료

if __name__ == "__main__":
    save_naver_session()