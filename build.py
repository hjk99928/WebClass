# 학과 홈페이지 정적 페이지 생성기 (2안: 자모 조합)
# 내용(데이터)을 한곳에 두고 site/*.html 5쪽을 만든다. 결과물은 순수 HTML이다.
# 모든 내용은 software.smu.ac.kr(2026년 12월 12일 확인)에 있는 것만 쓰고,
# 전화번호와 이메일은 과제 규칙에 따라 예시 값으로 바꿨다.
from html import escape as e
from pathlib import Path

OLD = 'https://www.smu.ac.kr/software/'
OFFICE_TEL = '041-000-0000'  # 예시 값

# ---------------- 한글 자모 나누기 ----------------
CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'
JUNG = 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'
JONG = ['', 'ㄱ', 'ㄲ', 'ㄳ', 'ㄴ', 'ㄵ', 'ㄶ', 'ㄷ', 'ㄹ', 'ㄺ', 'ㄻ', 'ㄼ', 'ㄽ', 'ㄾ', 'ㄿ', 'ㅀ',
        'ㅁ', 'ㅂ', 'ㅄ', 'ㅅ', 'ㅆ', 'ㅇ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ']


def jamo(syllable):
    """'학' -> ('ㅎ', 'ㅏ', 'ㄱ'). 한글 음절이 아니면 (글자, '', '')."""
    c = ord(syllable) - 0xAC00
    if not 0 <= c < 11172:
        return syllable, '', ''
    return CHO[c // 588], JUNG[c % 588 // 28], JONG[c % 28]


def jamo_line(word):
    return ''.join(''.join(jamo(ch)) for ch in word if ch != ' ')

FACULTY = [  # 이름, 연구분야, 연구실 (연락처는 예시 값)
    ('백선욱', '컴퓨터공학(PhD) / 국제개발학(MSc)', '한누리관 I612'),
    ('김현철', '인터넷 시스템 엔지니어링', '한누리관 I616'),
    ('배동성', '', '한누리관 I613'),
    ('성광제', '상태추정 및 자료동화', '한누리관 I614'),
    ('이성주', '기계학습 및 지식처리', '한누리관 I615'),
    ('양희경', '컴퓨터그래픽스 및 생성형 인공지능', '한누리관 I617'),
    ('박한샘', '인공지능 및 데이터마이닝', '식물과학관 N305'),
]
LABS = [  # 이름, 연구분야, 지도교수, 기존 사이트 글 번호
    ('LOG:Lab', '기계학습 및 지식처리', '이성주', '715998'),
    ('DSPlab', '', '배동성', '761982'),
]
NOTICES = [  # 제목, 분류, 작성자, 작성일, 첨부, 마감일, 필독   (2026-12-12 확인)
    ('2023학년도 교육과정 및 졸업요건 개편 안내', '학사', '소프트웨어학과', '2023-01-20', True, None, True),
    ('학과명 변경 관련 학생 의견 수렴', '설문·모집', '배동성', '2026-12-10', False, '2026-12-17', False),
    ('2027학년도 1학기 진입 미래설계학기(학점)제 신청 안내', '학사', '배동성', '2026-11-24', True, '2026-12-11', False),
    ('학과 전공교육과정 의견 수렴 설문조사 [필수]', '설문·모집', '배동성', '2026-11-20', False, '2026-11-24', False),
    ('2026학년도 제2학기 캡스톤디자인 경진대회 참가신청 및 결과보고서 제출 안내', '캡스톤', '담당직원', '2026-11-13', True, None, False),
    ('SM-CDR+ 나비오름 신청 안내', '비교과', '학과담당', '2026-11-03', True, None, False),
    ('상명대학교 인공지능 연구실(SMAI Lab) 학생 연구원 모집', '설문·모집', '학과담당', '2026-10-22', False, None, False),
    ('편입생 학점인정 및 졸업요건 안내 (2026-2)', '졸업', '배동성', '2026-09-21', True, None, False),
    ('이수구분 정정 신청 안내', '학사', '배동성', '2026-09-21', True, None, False),
    ('2026학년도 2학기 캡스톤디자인 과제계획서 제출 및 일정 안내', '캡스톤', '학과담당', '2026-09-16', True, None, False),
    ('2026학년도 제2학기 포트폴리오 졸업인증제 온라인 신청 및 졸업논문 제출 안내', '졸업', '학과담당', '2026-09-15', True, None, False),
    ('2026학년도 전체 재학생 대상 SM-IN 핵심역량 진단', '비교과', '배동성', '2026-06-08', True, None, False),
]
COURSES = [  # 학년, 학기, 구분(선택/심화), 과목, 학점
    (1,1,'선택','컴퓨터프로그래밍Ⅰ(PBL)',3),(1,1,'선택','컴퓨터프로그래밍실습Ⅰ(PBL)',3),(1,1,'선택','소프트웨어개론(SW)',3),(1,1,'선택','확률통계(Flip)',3),(1,1,'선택','전공체험(소프트웨어학과)',2),
    (1,2,'선택','컴퓨터프로그래밍Ⅱ(PBL)',3),(1,2,'선택','컴퓨터프로그래밍실습Ⅱ(PBL)',3),(1,2,'선택','이산수학',3),(1,2,'선택','웹프로그래밍 및 AI에이전트 활용',3),(1,2,'선택','전공체험(소프트웨어학과)',2),
    (2,1,'선택','컴퓨터구조',3),(2,1,'선택','객체지향프로그래밍',3),(2,1,'선택','데이터구조(PBL)',3),(2,1,'선택','데이터구조실습(PBL)',3),(2,1,'선택','리눅스프로그래밍(PBL)',3),
    (2,2,'선택','알고리즘(PBL)',3),(2,2,'선택','알고리즘실습(PBL)',3),(2,2,'선택','데이터베이스',3),(2,2,'선택','모바일프로그래밍',3),(2,2,'심화','선형대수학',3),
    (3,1,'선택','운영체제(PBL)',3),(3,1,'선택','네트워크(PBL)',3),(3,1,'선택','프로그래밍트레이닝(PBL)',3),(3,1,'선택','소프트웨어공학(PBL)',3),(3,1,'선택','인공지능(PBL)',3),(3,1,'선택','인간-컴퓨터 상호작용(PBL)',3),(3,1,'심화','컴퓨터그래픽스(PBL)',3),
    (3,2,'선택','소프트웨어프로젝트(PBL)',3),(3,2,'선택','영상처리(PBL)',3),(3,2,'선택','취업과창업(공과대학)',1),(3,2,'심화','웹서버프로그래밍(PBL)',3),(3,2,'심화','임베디드IoT프로그래밍(PBL)',3),(3,2,'심화','데이터과학개론(PBL)',3),(3,2,'심화','심층학습(PBL)',3),(3,2,'심화','정보보호(PBL)',3),
    (4,1,'선택','소프트웨어캡스톤디자인Ⅰ',3),(4,1,'심화','병렬프로그래밍(PBL)',3),(4,1,'심화','컴퓨터비전(PBL)',3),(4,1,'심화','시계열 데이터 분석 및 예측',3),
    (4,2,'선택','소프트웨어캡스톤디자인Ⅱ',3),(4,2,'심화','지능형소프트웨어(PBL)',3),(4,2,'심화','고성능컴퓨팅(PBL)',3),(4,2,'심화','소프트웨어특강(PBL)',3),
]
HISTORY = [
    ('2010 ~ 2017', [('2017.09','이다니엘 교수 부임'),('2017.03','컴퓨터공학과에서 소프트웨어학과와 전자공학과로 분리'),('2015.03','컴퓨터시스템공학과와 컴퓨터소프트웨어공학과를 컴퓨터공학과로 통합'),('2013.09','이종혁 교수 부임'),('2013.03','박희민, 이유진 교수 부임'),('2012.03','김현철 교수 부임')]),
    ('2000 ~ 2009', [('2009.03','공학교육인증 기준 적용 교과과정 개편'),('2006.09','성민영 교수 부임'),('2004.10','대학원 박사과정 컴퓨터·정보·통신공학과 공학계열로 개편'),('2004.06','컴퓨터·정보·통신공학부를 컴퓨터시스템공학과, 컴퓨터소프트웨어공학과, 정보통신공학과, 산업정보시스템공학과로 분리'),('2003.03','컴퓨터소프트웨어공학과로 명칭 변경, 이준하 교수 부임'),('2002.09','정민철 교수 부임'),('2001.06','대학원 박사과정 컴퓨터·정보·통신학과 신설'),('2000.08','컴퓨터·정보·통신공학부로 명칭 변경'),('2000.07','대학원 석사과정 컴퓨터·정보·통신학과 신설')]),
    ('1989 ~ 1999', [('1999.03','이흥주 교수 부임'),('1998.03','컴퓨터시스템공학전공 신설'),('1997.11','산업대학 컴퓨터·정보·통신학부 신설'),('1995.03','박병수, 백선욱 교수 부임'),('1994.03','장혜진, 윤성희 교수 부임'),('1993.03','김윤홍 교수 부임'),('1992.04','김수홍 교수 부임'),('1989.10','산업대학 전자계산학과 신설')]),
]


# ---------------- 공통 틀 ----------------
CHEV = '<svg class="chev" viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
ABOUT_SUB = [('objective', '교육목표'), ('career', '졸업 후 진로'), ('history', '학과연혁'), ('office', '학과사무실')]
CREDIT = ('로고 출처: 상명대학교 공식 상징. 내용 출처: 소프트웨어학과 홈페이지(software.smu.ac.kr, 2026년 12월 12일 확인). '
          '전화번호와 이메일은 예시 값입니다.')


def nav(current):
    sub = ''.join(f'<li><a href="about.html#{i}">{t}</a></li>' for i, t in ABOUT_SUB)

    def item(page, label):
        cur = ' aria-current="page"' if current == page else ''
        return f'<li><a href="{page}.html"{cur}>{label}</a></li>'
    about = current == 'about'
    return f'''<nav class="sidebar" id="sidebar" aria-label="주 메뉴">
  <a class="brand" href="index.html"><small>상명대학교</small><strong>소프트웨어학과</strong></a>
  <ul class="gnb">
    <li{' class="has-current"' if about else ''}>
      <button aria-expanded="{'true' if about else 'false'}" aria-controls="sub-about">학과 안내{CHEV}</button>
      <div class="sub{' open' if about else ''}" id="sub-about"><ul>{sub}</ul></div>
    </li>
    {item('faculty', '교수와 연구실')}
    {item('curriculum', '교육과정')}
    {item('notice', '공지사항')}
  </ul>
  <div class="util">
    <a href="https://www.smu.ac.kr" target="_blank" rel="noopener">상명대학교 ↗</a>
    <a href="https://portal.smu.ac.kr" target="_blank" rel="noopener">샘물포털시스템 ↗</a>
  </div>
</nav>'''


def footer():
    return f'''<footer class="site-footer">
      <span>상명대학교 소프트웨어학과</span>
      <span>충남 천안시 동남구 상명대길 31 한누리관 309호</span>
      <span>{OFFICE_TEL}</span>
      <p class="credit">{CREDIT}</p>
    </footer>'''


def page(slug, title, body, *, crumb='소프트웨어학과', lead='', reading=False):
    home = slug == 'index'
    full_title = '상명대학교 소프트웨어학과' if home else f'{title} | 상명대학교 소프트웨어학과'
    if home:
        main = body
    else:
        # 제목을 자모로 풀어 로고처럼 세로로 쌓은 작은 무늬 (장식)
        mark = ''.join(
            '<span class="gap"></span>' if ch == ' ' else
            '<span class="mcol">' + ''.join(f'<i>{j}</i>' for j in jamo(ch)) + '</span>'
            for ch in title)
        main = f'''<div class="page">
    <header class="page-head">
      <p class="crumb">{crumb}</p>
      <h1>{title}</h1>
      {f'<p class="lead">{lead}</p>' if lead else ''}
      <span class="page-mark" aria-hidden="true">{mark}</span>
    </header>
    <div class="page-body{' reading' if reading else ''}">
{body}
    </div>
    {footer()}
  </div>'''
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#273775">
<meta name="description" content="상명대학교 소프트웨어학과 — 공지와 마감, 교육과정, 교수와 연구실, 학과 안내">
<title>{full_title}</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="https://hangeul.pstatic.net/hangeul_static/css/nanum-square.css">
<link rel="stylesheet" href="css/style.css">
<script>document.documentElement.classList.add('js')</script>
<script src="js/main.js" defer></script>
</head>
<body{' class="is-home"' if home else ''}>
<a class="skip" href="#content">본문 바로가기</a>

<header class="topbar">
  <button class="menu-btn" aria-label="메뉴 열기" aria-expanded="false" aria-controls="sidebar"><span></span></button>
  <a class="topbar-title" href="index.html">소프트웨어학과</a>
</header>
<div class="scrim"></div>

{nav(slug)}

<main class="main" id="content">
{main}
</main>
</body>
</html>
'''


def due_label(due):
    m, d = int(due[5:7]), int(due[8:10])
    return f'{m}월 {d}일까지'


# ---------------- 1. 메인 ----------------
WORD = '소프트웨어학과'
cols = []
for i, ch in enumerate(WORD):
    cho, jung, jong = jamo(ch)
    cols.append(f'''<span class="col" style="--i:{i}">
          <span class="j j1">{cho}</span><span class="j j2">{jung}</span><span class="j j3">{jong}</span>
          <span class="syl">{ch}</span>
        </span>''')
upcoming = sorted([n for n in NOTICES if n[5]], key=lambda n: n[5])
due_items = ''.join(f'''
          <li data-due="{n[5]}"><a href="notice.html">
            <span class="d-day num" data-due="{n[5]}">~{int(n[5][5:7])}.{int(n[5][8:10])}</span>
            <span class="d-title">{e(n[0])}</span>
            <span class="d-date">{due_label(n[5])}</span>
          </a></li>''' for n in upcoming)
n_courses = len(COURSES)
home = f'''  <section class="hero" aria-labelledby="hero-title">
    <div class="hero-inner">
      <img class="logo" src="images/smu-logo.png" alt="상명대학교 SANG MYUNG UNIVERSITY" width="640" height="533">
      <h1 id="hero-title" class="sr-only">{WORD}</h1>
      <div class="compose" aria-hidden="true" title="눌러 보세요">
        {''.join(cols)}
      </div>
    </div>
    <a class="hero-next" href="#due-h">마감이 다가오는 공지 ↓</a>
  </section>

  <div class="home-body">
    <section class="due-board" aria-labelledby="due-h">
      <h2 id="due-h">마감이 다가오는 공지</h2>
      <ol class="due-list" id="dueList">{due_items}
      </ol>
      <p class="due-empty" id="dueEmpty" hidden>지금 마감이 다가오는 공지는 없습니다. <a href="notice.html">공지사항 전체 보기</a></p>
    </section>

    <nav class="doors" aria-label="바로 가기">
      <a class="door" href="notice.html"><strong>공지사항</strong><span>최근 공지 {len(NOTICES)}건, 분류와 마감일</span></a>
      <a class="door" href="curriculum.html"><strong>교육과정</strong><span>1~4학년 전공 {n_courses}과목</span></a>
      <a class="door" href="faculty.html"><strong>교수와 연구실</strong><span>교수 {len(FACULTY)}명, 연구실 {len(LABS)}곳</span></a>
      <a class="door" href="about.html"><strong>학과 안내</strong><span>교육목표, 졸업 후 진로, 연혁, 학과사무실</span></a>
    </nav>

    {footer()}
  </div>'''

# ---------------- 2. 학과 안내 ----------------
history_html = ''.join(
    f'''
        <section class="era">
          <h3>{era}</h3>
          <ol class="timeline">{''.join(f'<li><time>{d}</time><span>{e(t)}</span></li>' for d, t in items)}</ol>
        </section>''' for era, items in HISTORY)
about = f'''      <nav class="toc" aria-label="이 페이지의 내용">
        {''.join(f'<a href="#{i}">{t}</a>' for i, t in ABOUT_SUB)}
      </nav>

      <section class="chapter" id="objective">
        <h2>교육목표</h2>
        <p class="statement">지능정보화 사회의 바탕이 되는 실용적인 소프트웨어를 개발하고, 기획하고, 운영하는 창의적인 전문인력을 기릅니다.</p>
        <h3>세부 교육목표</h3>
        <ul class="goals">
          <li>소프트웨어 분야의 실무적인 문제해결 능력을 갖춘 실무인력</li>
          <li>공학 분야의 설계와 응용에 창의적 능력을 적용할 수 있는 전문인력</li>
          <li>사회 발전에 기여할 전문소양과 책임의식을 갖춘 기술인력</li>
          <li>국제화 사회에서 자신의 능력과 의사를 표현할 수 있는 선도적 리더</li>
        </ul>
        <h3>무엇을 배우나요</h3>
        <ul class="dots">
          <li>사물인터넷, 블록체인, 정보보안, 빅데이터, 인공지능, 자율주행 같은 소프트웨어 분야를 다룹니다.</li>
          <li>이론으로 기초를 다지고, 실험과 실습으로 실무 능력을 기릅니다.</li>
          <li>파이썬·C 프로그래밍, 자료구조, 알고리즘, 운영체제 같은 핵심 과목은 매주 이론 3시간과 실습 3시간으로 운영합니다.</li>
          <li>IT 기업, 학계와 함께 현장실무프로젝트, 국내외 인턴십, 전문가 세미나, CEO 강좌를 운영합니다.</li>
        </ul>
      </section>

      <section class="chapter" id="career">
        <h2>졸업 후 진로</h2>
        <h3>진출 분야</h3>
        <ul class="two-col">
          <li>빅데이터 분석 및 모델링</li>
          <li>머신러닝·인공지능 시스템 설계와 개발</li>
          <li>사물인터넷·네트워크 소프트웨어 개발과 기획</li>
          <li>모바일 앱 개발</li>
          <li>임베디드·인터넷 서비스 소프트웨어 개발과 기획</li>
          <li>정보보호·보안, 데이터베이스</li>
        </ul>
        <h3>주요 진출 기업</h3>
        <ul class="pills">{''.join(f'<li>{e(c)}</li>' for c in ['네이버 라인', '카카오', '넥슨', 'SK C&C', 'KT', 'LG CNS', '삼성전자'])}</ul>
        <h3>그 밖의 진로</h3>
        <ul class="dots">
          <li>기술고시를 거쳐 변리사, 고급공무원</li>
          <li>국내외 대학원에서 석·박사 학위를 받고 교수, 연구원, 창업가</li>
        </ul>
      </section>

      <section class="chapter" id="history">
        <h2>학과연혁</h2>{history_html}
      </section>

      <section class="chapter" id="office">
        <h2>학과사무실</h2>
        <dl class="facts">
          <dt>위치</dt><dd>한누리관 309호<br><span class="muted">충남 천안시 동남구 상명대길 31 (31066)</span></dd>
          <dt>운영시간</dt><dd>평일 9:00 ~ 17:30</dd>
          <dt>전화</dt><dd>{OFFICE_TEL} <span class="muted">(예시)</span></dd>
        </dl>
      </section>'''

# ---------------- 3. 교수와 연구실 ----------------
rows = ''.join(f'''
            <tr data-search="{e(n + ' ' + f + ' ' + r)}">
              <td class="name">{e(n)}</td>
              <td class="field-cell">{e(f) if f else '<span class="none">-</span>'}</td>
              <td class="room-col" data-label="연구실">{e(r)}</td>
              <td data-label="전화"><span class="num">041-000-{1000 + i}</span></td>
              <td data-label="이메일"><a href="mailto:professor{i:02d}@example.com">professor{i:02d}@example.com</a></td>
            </tr>''' for i, (n, f, r) in enumerate(FACULTY, 1))
labs = ''.join(f'''
          <li class="lab">
            <div>
              <h3>{e(n)}</h3>
              <p>{e(f) + ', ' if f else ''}{e(p)} 교수</p>
            </div>
            <a class="btn" href="{OLD}laboratory/laboratory.do?mode=view&amp;articleNo={a}" target="_blank" rel="noopener">연구실 소개 ↗</a>
          </li>''' for n, f, p, a in LABS)
faculty = f'''      <section class="block" aria-labelledby="h-faculty">
        <div class="block-head">
          <h2 id="h-faculty">교수진</h2>
          <div class="finder" hidden>
            <label for="q" class="sr-only">이름이나 연구분야로 교수 찾기</label>
            <input id="q" type="search" placeholder="이름이나 연구분야로 찾기" autocomplete="off">
            <span class="finder-count num" id="qCount" aria-live="polite">{len(FACULTY)}명</span>
          </div>
        </div>
        <table class="roster">
          <thead><tr>
            <th scope="col">이름</th><th scope="col">연구분야</th><th scope="col" class="room-col">연구실</th><th scope="col">전화</th><th scope="col">이메일</th>
          </tr></thead>
          <tbody id="roster">{rows}
          </tbody>
        </table>
        <p class="roster-empty" id="qEmpty" hidden>찾는 교수가 없습니다. 이름이나 다른 연구분야로 찾아 보세요.</p>
      </section>

      <section class="block" aria-labelledby="h-labs">
        <h2 id="h-labs">연구실</h2>
        <ul>{labs}
        </ul>
      </section>'''

# ---------------- 4. 교육과정 ----------------
panels = []
for y in range(1, 5):
    sems = []
    for s in (1, 2):
        cs = [c for c in COURSES if c[0] == y and c[1] == s]
        lis = ''.join(
            f'''<li class="course{' deep' if c[2] == '심화' else ''}"><span class="course-name">{e(c[3])}{'<span class="sr-only"> (전공심화)</span>' if c[2] == '심화' else ''}</span><span class="course-credit num">{c[4]}학점</span></li>'''
            for c in cs)
        sems.append(f'''
            <section>
              <div class="semester-head"><h3>{s}학기</h3><span class="num">{len(cs)}과목, {sum(c[4] for c in cs)}학점</span></div>
              <ul>{lis}</ul>
            </section>''')
    panels.append(f'''
        <div class="panel" id="year-{y}" role="tabpanel" aria-labelledby="tab-{y}">
          <h2 class="year-title">{y}학년</h2>
          <div class="semesters">{''.join(sems)}
          </div>
        </div>''')
year_tot = [sum(c[4] for c in COURSES if c[0] == y) for y in range(1, 5)]
curriculum = f'''      <div class="years" role="tablist" aria-label="학년 선택" hidden>
        {''.join(f'<button class="year" role="tab" id="tab-{y}" aria-controls="year-{y}" aria-selected="false" data-year="{y}">{y}학년<small class="num">{year_tot[y-1]}학점</small></button>' for y in range(1, 5))}
      </div>
{''.join(panels)}
      <p class="legend"><span><i class="o"></i>전공선택</span><span><i class="d"></i>전공심화</span><span>2026학년도 교육과정</span></p>'''

# ---------------- 5. 공지사항 ----------------
tags = ['전체', '학사', '캡스톤', '졸업', '비교과', '설문·모집']
cnt = lambda t: len(NOTICES) if t == '전체' else sum(1 for n in NOTICES if n[1] == t)
ordered = sorted(NOTICES, key=lambda n: n[3], reverse=True)               # 최신순
ordered = [n for n in ordered if n[6]] + [n for n in ordered if not n[6]]  # 필독을 맨 위로
items = []
for title, tag, writer, date, file, due, pin in ordered:
    y, m, d = date.split('-')
    due_html = (f'<span class="n-due" data-due="{due}"><strong class="num">~{int(due[5:7])}.{int(due[8:10])}</strong><span>마감일</span></span>'
                if due else '<span></span>')
    items.append(f'''
        <li data-tag="{tag}"><a class="notice{' pinned' if pin else ''}" href="{OLD}community/notice.do" target="_blank" rel="noopener">
          <span class="n-date num"><span>{y}.{m}</span><strong>{d}</strong><span class="sr-only">일</span></span>
          <span class="n-body">
            <span class="n-title">{e(title)}</span>
            <span class="n-meta">{'<span class="tag tag-solid">필독</span>' if pin else ''}<span class="tag">{tag}</span><span>{e(writer)}</span>{'<span>첨부</span>' if file else ''}</span>
          </span>
          {due_html}
        </a></li>''')
notice = f'''      <div class="filters" role="group" aria-label="분류로 거르기" hidden>
        {''.join(f'<button class="filter" aria-pressed="{str(i == 0).lower()}" data-tag="{t}">{t} <b class="num">{cnt(t)}</b></button>' for i, t in enumerate(tags))}
      </div>
      <ul class="notices" id="noticeList">{''.join(items)}
      </ul>
      <div class="list-foot">
        <span id="noticeCount">최근 공지 {len(NOTICES)}건</span>
        <a class="btn" href="{OLD}community/notice.do" target="_blank" rel="noopener">지난 공지 보기 ↗</a>
      </div>'''

# ---------------- 쓰기 ----------------
out = Path(__file__).parent / 'site'
pages = {
    'index': page('index', '', home),
    'about': page('about', '학과 안내', about, reading=True),
    'faculty': page('faculty', '교수와 연구실', faculty),
    'curriculum': page('curriculum', '교육과정', curriculum, crumb='학사'),
    'notice': page('notice', '공지사항', notice, crumb='커뮤니티'),
}
for name, html in pages.items():
    (out / f'{name}.html').write_text(html, encoding='utf-8')
    print('wrote', name)
