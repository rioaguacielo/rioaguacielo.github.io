"""분야별 안내 페이지(/homepage/, /book/, /print/)와 sitemap.xml을 만든다.
카드 이미지·링크·시안 안내 문구는 index.html에서 가져온다. 실행: python3 scripts/build_services.py"""
import re, json, html, datetime, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
S = (R/'index.html').read_text(encoding='utf-8')
STYLE = re.search(r'<style>.*?</style>', S, re.S)[0]
HEADER = re.search(r'<header>.*?</header>', S, re.S)[0]
GA = re.search(r'<!-- Google tag.*?</script>\s*<script>.*?</script>', S, re.S)[0]
FONTS = '\n  '.join(re.findall(r'<link rel="stylesheet"[^>]*pretendard[^>]*>|<link href="https://fonts[^>]*>', S))
def absu(t):
    t = re.sub(r'(src|href)="images/', r'\1="/images/', t)
    return re.sub(r'href="#(\w*)"', lambda m: 'href="/#%s"' % m[1] if m[1] else 'href="/"', t)
CARDS = {}
for m in re.finditer(r'<article class="project-card".*?</article>', S, re.S):
    CARDS[re.search(r'card-title">(.*?)<', m[0])[1]] = absu(m[0])
CSS = """<style>
  .crumb { max-width: 1200px; margin: 0 auto; padding: 1.4rem 2rem 0; font-size: .88rem; color: var(--text-muted); }
  .crumb a { border-bottom: 1px solid currentColor; }
  .sv { max-width: 1200px; margin: 0 auto; padding: 2.6rem 2rem 4.5rem; }
  .sv h1 { font-size: clamp(1.9rem, 4vw, 3rem); line-height: 1.3; letter-spacing: -.03em; margin-bottom: 1.2rem; }
  .sv .lead { font-size: 1.12rem; max-width: 720px; color: #444; }
  .sv h2 { font-size: 1.5rem; letter-spacing: -.02em; margin: 3.6rem 0 1.2rem; }
  .sv .txt { max-width: 720px; color: #444; } .sv .txt + .txt { margin-top: .9rem; }
  .sv dl { max-width: 820px; border-top: 2px solid #17223f; }
  .sv dl div { display: grid; grid-template-columns: 210px 1fr; gap: 1.2rem; padding: 1.05rem 0; border-bottom: 1px solid var(--border-color); }
  .sv dt { font-weight: 700; } .sv dd { color: #444; }
  .sv .more a { display: inline-block; font-weight: 600; border-bottom: 1px solid currentColor; margin: .3rem 1.6rem .3rem 0; }
  .sv .ask { margin-top: 4rem; background: #17223f; color: #fff; border-radius: 10px; padding: 2.2rem 2.4rem; }
  .sv .ask h2 { margin: 0 0 .6rem; } .sv .ask p { color: #d5d9e4; } .sv .ask a { color: #fff; border-bottom: 1px solid currentColor; }
  .sv .ask .go { display: inline-block; margin-top: 1.2rem; background: #8a9a4b; border: 0; border-radius: 999px; padding: .75rem 1.5rem; font-weight: 700; }
  .project-card { cursor: default; }
  @media (max-width: 768px) { .crumb { padding: 1.1rem 1.25rem 0; } .sv { padding: 1.8rem 1.25rem 3rem; } .sv dl div { grid-template-columns: 1fr; gap: .2rem; } .sv .ask { padding: 1.7rem 1.4rem; } }
</style>"""
B = 'https://therio.tistory.com/'
P = {
'homepage': dict(name='홈페이지 제작', title='여주·이천 홈페이지 제작, 33만 원부터 | 옴니캔버스',
  desc='여주·이천·양평·원주 기관과 소상공인 홈페이지를 만듭니다. 33만 원부터(부가세 포함). 기존 글과 제품 옮기기, 직접 고치는 관리 화면, 휴대폰 화면까지. 031-886-1915',
  h1='여주·이천·양평·원주 홈페이지 제작',
  lead='기관, 단체, 회사, 공방의 홈페이지를 새로 만들거나 오래된 홈페이지를 다시 만듭니다. 33만 원부터 시작하고, 페이지 수와 필요한 기능에 따라 협의해 정합니다.',
  rows_h='이런 일을 합니다', rows=[
   ('오래된 홈페이지 다시 만들기','기존 글과 첨부파일을 옮기고 요즘 화면에 맞게 다시 디자인합니다. 여주시 지속가능발전협의회 시안에서는 글 102개를, 여주예총 시안에서는 글 159개를 옮겼습니다.'),
   ('제품 카탈로그','제품을 분류별로 정리하고 검색과 견적 문의를 붙입니다. 파인가든 시안에는 138종, 조은PCA 시안에는 107종을 담았습니다.'),
   ('직접 고치는 관리 화면','담당자가 글과 사진을 직접 올릴 수 있게 만듭니다.'),
   ('작가·공방 전시 홈페이지','작품 사진을 크게 보여 주는 온라인 전시관을 만듭니다. 여주도자기 화인회 제19회 정기전이 그 예입니다.'),
   ('휴대폰 화면','휴대폰에서도 글자와 사진이 잘 보이게 맞춥니다.')],
  extra='<h2>제작 비용</h2><p class="txt"><strong>33만 원부터, 부가세 포함입니다.</strong> 페이지 수와 기능에 따라 달라지며, 정확한 금액은 상담 후 알려 드립니다.</p><p class="txt">도메인과 호스팅 비용은 별도입니다. 실비로 보통 1년에 5만~8만 원 정도 들고, 고르는 상품에 따라 달라질 수 있습니다.</p>',
  cards_h='홈페이지 작업', cards=['여주시 지속가능발전협의회','(주)파인가든','여주예총','조은PCA','여주도자기 화인회','더로드요양원'],
  more=[('홈페이지 맡기기 전에 준비할 7가지',B+'1'),('제작 비용은 무엇에 따라 달라질까',B+'2'),('요양원 홈페이지, 가족이 궁금한 것부터',B+'3')]),
'book': dict(name='책·소식지 편집', title='책·소식지·잡지 편집 디자인, 기념 책자 제작 | 옴니캔버스',
  desc='기자·편집자 출신이 소식지, 신문, 잡지, 기념사, 자료집, 동문회지를 편집합니다. 원고 정리부터 표지, 본문 조판까지. 여주·이천·원주 중심, 031-886-1915',
  h1='책·소식지·잡지 편집 디자인',
  lead='기자와 편집자로 일한 경험을 바탕으로 신문, 소식지, 잡지부터 기념 책자, 자료집, 단행본까지 편집합니다. 쪽수와 일정에 따라 견적을 드립니다.',
  rows_h='이런 책을 만듭니다', rows=[
   ('기념 책자·기념사','사진과 연혁을 모아 한 권으로 묶습니다. 북여주성당 20년사는 161쪽입니다.'),
   ('소식지·신문','창간호의 지면 구성부터 정기 발행까지 맡습니다. GM TIMES 창간호, 부천FC1995 유스 소식지 등을 만들었습니다.'),
   ('잡지·회지','호마다 변화를 주면서 같은 틀을 지킵니다. 단국대학교 스포츠 매거진 「웅담」은 2017년 창간호부터 10호까지 편집했습니다.'),
   ('자료집·동문회지','여러 사람의 원고를 읽기 쉽게 정리합니다. 한일포럼 자료집은 한국어와 일본어를 함께 담은 148쪽입니다.'),
   ('단행본 본문 조판','여백과 행간, 각주까지 다듬어 오래 읽어도 편한 본문을 만듭니다.')],
  extra='<h2>견적에 필요한 것</h2><p class="txt">대략의 쪽수, 책 크기, 찍을 부수, 필요한 날짜를 알려 주시면 견적을 더 정확히 드릴 수 있습니다. 원고가 다 모이지 않았어도 상담할 수 있습니다.</p>',
  cards_h='편집 작업', cards=['단국대학교 스포츠 매거진 「웅담」','북여주성당 20년사 (2004–2024)','제33차 한일포럼 자료집','한국산업약사회지','GM TIMES 창간호','김해삼성초등학교 동문회지'],
  more=[('기념 책자 만들기, 20년을 161쪽에 담은 방법',B+'4'),('대학 매거진 만들기, 단국대 「웅담」',B+'6')]),
'print': dict(name='인쇄물·로고 디자인', title='리플릿·현수막·명함·로고 디자인 | 옴니캔버스 여주',
  desc='여주·이천·양평·원주의 가게와 학원, 공방, 단체를 위해 리플릿, 현수막, 명함, 엽서, 카드뉴스와 로고를 디자인합니다. 문의 031-886-1915',
  h1='리플릿·현수막·명함·로고 디자인',
  lead='가게와 학원, 공방, 단체에 필요한 인쇄물과 로고를 디자인합니다. 종류와 분량, 일정에 따라 견적을 드립니다.',
  rows_h='이런 것을 만듭니다', rows=[
   ('리플릿','알릴 내용이 많아도 한 장 안에서 읽기 쉽게 나눕니다. 송인정과학 학원 리플릿은 A4 3단 접지입니다.'),
   ('현수막','멀리서도 꼭 필요한 말이 먼저 읽히도록 글자 크기와 색을 정리합니다.'),
   ('명함·엽서','작품 엽서처럼 사진이 주인공인 인쇄물은 글을 작게 얹어 사진을 살립니다.'),
   ('카드뉴스','인스타그램과 카카오톡에 올릴 여러 장짜리 홍보 이미지를 만듭니다.'),
   ('로고','기본 로고, 어두운 배경용, 아이콘까지 쓰임에 맞춰 만듭니다.')],
  extra='<h2>견적에 필요한 것</h2><p class="txt">인쇄물 종류와 크기, 수량, 필요한 날짜를 알려 주세요. 쓰고 계신 로고 파일이나 사진이 있으면 함께 보내 주셔도 좋습니다.</p>',
  cards_h='인쇄물·로고 작업', cards=['송인정과학 학원 리플릿','이병은제빵소 휴무 안내 현수막','정민세 도예 작품 엽서','도예가를 위한 온라인 전시관','OmniCanvas 로고','The Road 로고'],
  more=[('옴니캔버스 로고 이야기, 네 조각으로 O를 만든 이유',B+'5')]),
}
for slug, p in P.items():
    url = f'https://omnicanvas.kr/{slug}/'
    ld = {"@context":"https://schema.org","@graph":[
      {"@type":"Service","name":p['name'],"url":url,"description":p['desc'],"provider":{"@type":"ProfessionalService","@id":"https://omnicanvas.kr/#business","name":"OmniCanvas × The Road","url":"https://omnicanvas.kr/","telephone":"+82-31-886-1915"},"areaServed":["여주시","이천시","양평군","원주시","경기도","강원특별자치도","서울특별시","인천광역시","충청북도","충청남도"]},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"옴니캔버스","item":"https://omnicanvas.kr/"},{"@type":"ListItem","position":2,"name":p['name'],"item":url}]}]}
    e = html.escape
    others = ' '.join(f'<a href="/{s}/">{q["name"]}</a>' for s, q in P.items() if s != slug)
    page = f'''<!DOCTYPE html>
<html lang="ko">
<head>
{GA}
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{e(p['title'])}</title>
  <link rel="icon" href="/images/favicon.svg" type="image/svg+xml" />
  <meta name="description" content="{e(p['desc'])}" />
  <link rel="canonical" href="{url}" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="{url}" />
  <meta property="og:title" content="{e(p['title'])}" />
  <meta property="og:description" content="{e(p['desc'])}" />
  <meta property="og:image" content="https://omnicanvas.kr/images/og-omnicanvas.png" />
  <meta property="og:locale" content="ko_KR" />
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
  {FONTS}
  {STYLE}
  {CSS}
</head>
<body>
  {absu(HEADER)}
  <p class="crumb"><a href="/">옴니캔버스</a> › {p['name']}</p>
  <main class="sv">
    <h1>{p['h1']}</h1>
    <p class="lead">{p['lead']}</p>
    <h2>{p['rows_h']}</h2>
    <dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in p['rows'])}</dl>
    {p['extra']}
    <h2>{p['cards_h']}</h2>
    <div class="portfolio-grid">
        {(chr(10)+'        ').join(CARDS[c] for c in p['cards'])}
    </div>
    <h2>함께 읽어 보세요</h2>
    <p class="more">{''.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in p['more'])}</p>
    <p class="more">{others}</p>
    <section class="ask">
      <h2>{p['name']} 문의</h2>
      <p>전화 <a href="tel:031-886-1915">031-886-1915</a> · 이메일 <a href="mailto:road725@daum.net">road725@daum.net</a></p>
      <p>여주·이천·양평·원주를 중심으로 서울·경기·인천·강원·충청권 작업을 합니다.</p>
      <a class="go" href="/#contact">문의 양식 쓰기</a>
    </section>
  </main>
  <footer><p>© 2026 OmniCanvas × The Road. All rights reserved.</p></footer>
</body>
</html>
'''
    (R/slug).mkdir(exist_ok=True); (R/slug/'index.html').write_text(page, encoding='utf-8')
d = datetime.date.today().isoformat()
urls = ['', 'homepage/', 'book/', 'print/', 'mbti_all/', 'modu-birthday/']
(R/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url>\n    <loc>https://omnicanvas.kr/{u}</loc>\n' + (f'    <lastmod>{d}</lastmod>\n' if 'm' not in u or u=='homepage/' else '') + '  </url>\n' for u in urls) + '</urlset>\n', encoding='utf-8')
