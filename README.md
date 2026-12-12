# 상명대학교 소프트웨어학과 홈페이지 (기말 프로젝트 안 B)

```
site/            배포할 사이트 (smu.ai.kr)
  index.html       메인
  about.html       학과 안내 (교육목표, 졸업 후 진로, 학과연혁, 학과사무실)
  faculty.html     교수와 연구실
  curriculum.html  교육과정
  notice.html      공지사항
  css/style.css    공통 스타일
  js/main.js       공통 스크립트 (메뉴, 학년 탭, 공지 거르기, D-day, 메인 점 격자)
  images/smu-logo.png
docs/기획안.md     기획안
build.py           내용(데이터)을 고친 뒤 실행하면 site/*.html 5쪽을 다시 만든다
```

- 미리 보기: `site/index.html`을 브라우저로 열면 된다.
- 내용 수정: `build.py` 위쪽의 데이터를 고치고 `python3 build.py`를 실행한다. HTML을 직접 고쳐도 된다.
- 전화번호와 이메일은 과제 규칙에 따라 모두 예시 값이다.
