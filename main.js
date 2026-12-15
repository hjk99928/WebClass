/* =========================================================
   상명대학교 소프트웨어학과 홈페이지 — 공통 스크립트
   1. 왼쪽 메뉴 열고 닫기     2. 모바일 메뉴
   3. 메인: 자모 조합          4. 마감일 계산 (메인, 공지)
   5. 교육과정 학년 탭         6. 공지 분류 거르기
   7. 교수 찾기
   내용은 모두 HTML에 들어 있고, 스크립트는 보기 좋게 다듬기만 합니다.
   ========================================================= */
(function () {
  'use strict';
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  // 기능 하나에서 오류가 나도 다른 기능은 계속 동작하도록 따로 실행한다
  const run = (name, fn) => { try { fn(); } catch (err) { console.warn('[' + name + ']', err); } };

  /* ---------- 1. 왼쪽 메뉴: 묶음 열고 닫기 ---------- */
  run('메뉴', () => {
    const groupBtns = $$('.gnb > li > button[aria-controls]');
    function setOpen(btn, open) {
      btn.setAttribute('aria-expanded', String(open));
      document.getElementById(btn.getAttribute('aria-controls')).classList.toggle('open', open);
    }
    groupBtns.forEach(btn => btn.addEventListener('click', () => {
      const open = btn.getAttribute('aria-expanded') === 'true';
      groupBtns.forEach(b => setOpen(b, false));
      if (!open) setOpen(btn, true);
    }));
  });

  /* ---------- 2. 모바일 메뉴 ---------- */
  run('모바일 메뉴', () => {
    const menuBtn = $('.menu-btn'), sidebar = $('#sidebar'), scrim = $('.scrim');
    function setMobileMenu(open) {
      sidebar.classList.toggle('open', open);
      scrim.classList.toggle('show', open);
      menuBtn.setAttribute('aria-expanded', String(open));
      menuBtn.setAttribute('aria-label', open ? '메뉴 닫기' : '메뉴 열기');
    }
    menuBtn.addEventListener('click', () => setMobileMenu(!sidebar.classList.contains('open')));
    scrim.addEventListener('click', () => setMobileMenu(false));
    document.addEventListener('keydown', e => { if (e.key === 'Escape') setMobileMenu(false); });
    $$('a[href*="#"]', sidebar).forEach(a => a.addEventListener('click', () => setMobileMenu(false)));
  });

  /* ---------- 3. 메인: 자모가 모여 '소프트웨어학과'가 된다 ---------- */
  run('자모 조합', () => {
    const compose = $('.compose');
    if (compose) {
      // 처음에는 자모로 흩어져 있다가 한 글자씩 조합된다
      setTimeout(() => compose.classList.add('done'), reduceMotion ? 0 : 1100);
      // 마우스를 올리면 다시 자모로 풀리고, 떼면 조합된다. 터치는 누를 때마다 바뀐다
      compose.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') compose.classList.add('split'); });
      compose.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') compose.classList.remove('split'); });
      compose.addEventListener('click', e => { if (e.pointerType !== 'mouse') compose.classList.toggle('split'); });
    }
  });

  /* ---------- 4. 마감일: 오늘 기준 D-day ---------- */
  run('마감일', () => {
    const today = new Date(); today.setHours(0, 0, 0, 0);
    const daysLeft = due => Math.round((new Date(due + 'T00:00:00') - today) / 86400000);
    const md = due => { const [, m, d] = due.split('-').map(Number); return [m, d]; };

    // 메인: 지난 마감은 숨기고 남은 것만
    const dueList = $('#dueList');
    if (dueList) {
      let left = 0;
      $$('li', dueList).forEach(li => {
        const n = daysLeft(li.dataset.due);
        const tag = $('.d-day', li);
        if (n < 0) { li.hidden = true; return; }
        left++;
        tag.textContent = n === 0 ? '오늘' : `D-${n}`;
        if (n <= 3) tag.classList.add('urgent');
      });
      if (!left) { dueList.hidden = true; $('#dueEmpty').hidden = false; }
    }

    // 공지: 오른쪽 마감 표시
    $$('.n-due[data-due]').forEach(el => {
      const n = daysLeft(el.dataset.due);
      const [m, d] = md(el.dataset.due);
      const big = $('strong', el), small = $('span', el);
      if (n < 0) { big.textContent = '마감'; small.textContent = `${m}월 ${d}일`; el.classList.add('over'); }
      else if (n === 0) { big.textContent = '오늘 마감'; small.textContent = `${m}월 ${d}일`; el.classList.add('urgent'); }
      else { big.textContent = `D-${n}`; small.textContent = `${m}월 ${d}일까지`; if (n <= 3) el.classList.add('urgent'); }
    });
  });

  /* ---------- 5. 교육과정 학년 탭 ---------- */
  run('학년 탭', () => {
    const tabs = $$('.year[role="tab"]');
    if (tabs.length) {
      const panels = tabs.map(t => document.getElementById(t.getAttribute('aria-controls')));
      function select(i, focus) {
        tabs.forEach((t, j) => {
          const on = i === j;
          t.setAttribute('aria-selected', String(on));
          t.tabIndex = on ? 0 : -1;
          panels[j].hidden = !on;
        });
        panels[i].classList.remove('year-panel'); void panels[i].offsetWidth; panels[i].classList.add('year-panel');
        if (focus) tabs[i].focus();
        // 주소 뒤에 #2학년처럼 남겨 두면 새로고침해도 그 학년이 열린다.
        // 미리보기 화면처럼 주소를 바꿀 수 없는 곳에서는 조용히 건너뛴다.
        try { history.replaceState(null, '', '#' + tabs[i].dataset.year + '학년'); } catch (err) { /* 무시 */ }
      }
      tabs.forEach((t, i) => {
        t.addEventListener('click', () => select(i));
        t.addEventListener('keydown', e => {
          const k = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
          if (k) select((i + k + tabs.length) % tabs.length, true);
        });
      });
      $('.years').hidden = false;
      let fromHash = -1;
      try { fromHash = tabs.findIndex(t => decodeURIComponent(location.hash) === '#' + t.dataset.year + '학년'); } catch (err) { /* 무시 */ }
      select(fromHash > -1 ? fromHash : 0);
    }
  });

  /* ---------- 6. 공지 분류 거르기 ---------- */
  run('공지 거르기', () => {
    const list = $('#noticeList');
    if (list) {
      const filters = $$('.filter'), items = [...list.children], count = $('#noticeCount');
      filters.forEach(f => f.addEventListener('click', () => {
        filters.forEach(x => x.setAttribute('aria-pressed', String(x === f)));
        let shown = 0;
        items.forEach(li => {
          const on = f.dataset.tag === '전체' || li.dataset.tag === f.dataset.tag;
          li.hidden = !on; if (on) shown++;
        });
        count.textContent = `${f.dataset.tag === '전체' ? '최근 공지' : f.dataset.tag} ${shown}건`;
        list.classList.remove('year-panel'); void list.offsetWidth; list.classList.add('year-panel');
      }));
      $('.filters').hidden = false;
    }
  });

  /* ---------- 7. 교수 찾기: 이름이나 연구분야 ---------- */
  run('교수 찾기', () => {
    const q = $('#q');
    if (q) {
      const rows = $$('#roster tr');
      const cells = rows.map(r => [$('.name', r), $('.field-cell', r)]);
      const plain = cells.map(cs => cs.map(c => c.textContent));
      const esc = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
      const mark = (text, word) => {
        if (!word) return esc(text);
        const i = text.toLowerCase().indexOf(word.toLowerCase());
        return i < 0 ? esc(text) : esc(text.slice(0, i)) + '<mark>' + esc(text.slice(i, i + word.length)) + '</mark>' + esc(text.slice(i + word.length));
      };
      q.addEventListener('input', () => {
        const word = q.value.trim();
        let shown = 0;
        rows.forEach((r, i) => {
          const on = !word || r.dataset.search.toLowerCase().includes(word.toLowerCase());
          r.hidden = !on; if (on) shown++;
          cells[i].forEach((c, k) => { if (plain[i][k] !== '-') c.innerHTML = mark(plain[i][k], word); });
        });
        $('#qCount').textContent = `${shown}명`;
        $('#qEmpty').hidden = shown > 0;
      });
      $('.finder').hidden = false;
    }
  });

})();
