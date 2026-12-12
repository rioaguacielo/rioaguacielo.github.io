/* 공통 헤더·푸터 */
(function () {
  const B = window.BRAND;
  const page = document.body.dataset.page || "";
  const nav = [
    ["products", "제품", "index.html#products"],
    ["how", "마시는 법", "index.html#how"],
    ["story", "브랜드 이야기", "index.html#story"]
  ];
  const ICON = {
    sugar: '<path d="M14 18h20v20H14z"/><path d="M14 18l6-6h20l-6 6M34 38l6-6V12"/><path d="M8 44L44 8"/>',
    caffeine: '<ellipse cx="26" cy="26" rx="12" ry="17" transform="rotate(35 26 26)"/><path d="M19 35c6-4 8-14 14-18"/><path d="M8 44L44 8"/>',
    fiber: '<path d="M26 44V18"/><path d="M26 30c-10 0-14-8-14-14 8 0 14 4 14 14zM26 24c0-10 6-14 14-14 0 8-4 14-14 14z"/>',
    kcal: '<path d="M26 8c6 8 12 13 12 22a12 12 0 0 1-24 0c0-6 3-9 6-12 0 5 2 7 4 7 0-6-1-11 2-17z"/>',
    lacto: '<circle cx="18" cy="20" r="6"/><circle cx="33" cy="17" r="4"/><circle cx="31" cy="33" r="7"/><circle cx="16" cy="36" r="3.5"/>'
  };
  window.featureIcon = k => `<svg viewBox="0 0 52 52" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICON[k] || ""}</svg>`;

  const h = document.getElementById("site-header");
  if (h) h.innerHTML = `
    <a class="topbar" href="${B.store}" target="_blank" rel="noopener">여주담은 제품은 네이버 스마트스토어에서 구매하실 수 있어요</a>
    <div class="container hd">
      <a class="logo" href="index.html" aria-label="여주담은 홈"><img src="img/wordmark.svg" alt="여주담은"></a>
      <nav class="gnb" id="gnb" aria-label="주 메뉴">${nav.map(([k, t, u]) => `<a href="${u}" class="${page === k ? "on" : ""}">${t}</a>`).join("")}</nav>
      <a class="btn btn-dark hd-buy" href="${B.store}" target="_blank" rel="noopener">스토어에서 구매</a>
      <button class="menu-btn" aria-label="메뉴 열기" aria-expanded="false" aria-controls="gnb"><span></span><span></span></button>
    </div>`;
  const mb = h && h.querySelector(".menu-btn");
  if (mb) {
    mb.addEventListener("click", () => {
      const open = document.body.classList.toggle("nav-open");
      mb.setAttribute("aria-expanded", open);
    });
    h.querySelectorAll(".gnb a").forEach(a => a.addEventListener("click", () => document.body.classList.remove("nav-open")));
  }

  const f = document.getElementById("site-footer");
  if (f) f.innerHTML = `
    <div class="pattern-band" aria-hidden="true"></div>
    <div class="container ft">
      <div>
        <img class="ft-logo" src="img/wordmark-light.svg" alt="여주담은">
        <p class="ft-co">${B.company}</p>
        <p>대표 ${B.ceo} | 사업자등록번호 ${B.bizNo} | 통신판매업 ${B.mailOrderNo}<br>${B.address} | ${B.tel}</p>
      </div>
      <div class="ft-right">
        <a href="${B.store}" target="_blank" rel="noopener">네이버 스마트스토어</a>
        <small>© 2026 ${B.company}. 옴니캔버스 제작 시안</small>
      </div>
    </div>`;
})();
