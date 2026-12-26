"""Generate the 2027 Taichung New Year Cup static site.

Confirmed event facts come from the official key visual in this folder.
Update js/data.js when the organizer releases fixtures or announcements.
"""

from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent
EVENT_NAME = "2027 臺中賀歲盃全國足球邀請賽"
REGULATIONS_PDF = "assets/regulations-20261220.pdf?v=20261221"
SHANHAITUN_URL = "https://www.facebook.com/photo/?fbid=122103609578809957&amp;set=a.122103609590809957"
GROUP_RULES = [
    ("U15", "2011/09/01 以後出生", "25 分鐘"),
    ("U12", "2014/09/01 以後出生", "25 分鐘"),
    ("U10", "2016/09/01 以後出生", "25 分鐘"),
    ("U8", "2018/09/01 以後出生", "25 分鐘"),
    ("U6", "2020/09/01 以後出生", "20 分鐘"),
    ("U40 爸爸組", "2002/09/01 以前出生", "20 分鐘"),
    ("U18 媽媽組", "2002/09/01 以前出生", "20 分鐘"),
]
GROUP_ROWS = "".join(f'<tr><th scope="row">{group}</th><td>{birth}</td><td>{duration}</td></tr>' for group, birth, duration in GROUP_RULES)
NAV = [
    ("index.html", "首頁"),
    ("announcements.html", "大會公告"),
    ("schedule.html", "賽程查詢"),
    ("goal-leaderboard.html", "射手榜"),
    ("event-info.html", "賽事資訊"),
    ("regulations.html", "競賽規程"),
    ("venue-map.html", "比賽場地"),
    ("partners.html", "相關單位"),
    ("about.html", "關於賀歲盃"),
]


def page_header(kicker: str, title: str, lead: str) -> str:
    return f"""
    <section class="page-heading">
      <div class="container page-heading-inner">
        <div><span class="eyebrow">{escape(kicker)}</span><h1>{escape(title)}</h1><p>{escape(lead)}</p></div>
        <span class="page-heading-seal" aria-hidden="true">2027 <span>賀</span></span>
      </div>
    </section>"""


def render_page(filename: str, title: str, body: str) -> None:
    nav_links = "\n".join(
        '<a href="{}"{}>{}</a>'.format(
            file, ' aria-current="page"' if file == filename else "", escape(label)
        )
        for file, label in NAV
    )
    markup = f"""<!doctype html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#39101c">
  <meta name="description" content="{EVENT_NAME}，2027 年 1 月 22 日至 24 日於大甲體育場舉行。查詢賽事資訊、公告、賽程及場地。">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(title)}｜{EVENT_NAME}">
  <meta property="og:description" content="2027.01.22 — 01.24｜大甲體育場｜新年開踢，熱血相聚。">
  <meta property="og:image" content="assets/poster.jpg">
  <title>{escape(title)}｜{EVENT_NAME}</title>
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="css/site.css">
  <script src="js/data.js" defer></script>
  <script src="js/site.js" defer></script>
</head>
<body data-page="{filename.removesuffix('.html')}">
  <a class="skip-link" href="#main">跳至主要內容</a>
  <header class="site-header">
    <div class="container header-inner">
      <a href="index.html" class="brand" aria-label="臺中賀歲盃首頁">
        <span class="brand-icon" aria-hidden="true"><small>20</small><strong>賀</strong><small>27</small></span>
        <span class="brand-text"><strong>臺中賀歲盃</strong><small>TAICHUNG NEW YEAR CUP · 2027</small></span>
      </a>
      <nav class="site-nav" id="site-navigation" aria-label="主要導覽">
        {nav_links}
        <a class="nav-return" href="https://www.ctfatw.com/" target="_blank" rel="noopener noreferrer">回主網頁</a>
      </nav>
      <button type="button" class="menu-toggle" aria-controls="site-navigation" aria-expanded="false" aria-label="開啟選單">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>
  <main id="main">{body}
  </main>
  <footer class="site-footer">
    <div class="container footer-main">
      <div class="footer-identity"><span class="eyebrow">2027 / NEW YEAR CUP</span><strong>臺中賀歲盃<br>全國足球邀請賽</strong><p>新年開踢，熱血相聚。</p></div>
      <div class="footer-links"><span class="footer-heading">快速連結</span><a href="announcements.html">大會公告</a><a href="schedule.html">賽程查詢</a><a href="event-info.html">賽事資訊</a><a href="venue-map.html">比賽場地</a><a href="about.html">關於賀歲盃</a></div>
      <div class="footer-people"><span class="footer-heading">主辦單位</span><p>臺中市海線足球協會<br>臺中市山海屯運動協會</p><a href="https://www.ctfatw.com/" target="_blank" rel="noopener noreferrer">協會官方網站</a></div>
    </div>
    <div class="container footer-bottom"><span>© 2027 TAICHUNG NEW YEAR CUP</span><span>賽事細節以主辦單位正式公告為準。</span></div>
  </footer>
</body>
</html>
"""
    (ROOT / filename).write_text(markup, encoding="utf-8")


home = """
    <section class="hero">
      <div class="hero-aura" aria-hidden="true"></div>
      <div class="container hero-content">
        <h1 class="sr-only">2027 臺中賀歲盃全國足球邀請賽</h1>
        <div class="hero-overline">2027 · NEW YEAR FOOTBALL CUP <span class="hero-line"></span> 新春足球盛會</div>
        <div class="poster-frame">
          <img src="assets/poster.jpg" width="2000" height="1200" alt="2027 臺中賀歲盃全國足球邀請賽官方主視覺：白色祥獸與足球，1 月 22 日至 24 日於大甲體育場舉行。" decoding="sync" fetchpriority="high">
        </div>
        <div class="hero-info">
          <div class="hero-when"><span class="hero-date">01.22 <span aria-hidden="true">—</span> 01.24</span><span class="hero-year">2027<br>FRI — SUN</span></div>
          <span class="hero-divider" aria-hidden="true"></span>
          <div class="hero-where"><span>比賽地點 / VENUE</span><strong>臺中 · 大甲體育場</strong></div>
          <a class="hero-more" href="event-info.html" aria-label="查看賀歲盃賽事資訊">了解賽事</a>
        </div>
      </div>
    </section>
    <section class="home-links container" aria-labelledby="quick-title">
      <div class="home-links-head"><div><span class="eyebrow">YOUR GAME DAY GUIDE</span><h2 id="quick-title">賽事快速查詢<span class="gold-period">.</span></h2></div><p>想知道的賽事消息，直接點選查看。</p></div>
      <div class="quick-grid">
        <a href="announcements.html" class="quick-card"><span class="quick-index">01 / LATEST NEWS</span><span class="quick-body"><strong>大會公告</strong></span><span class="quick-bottom">最新通知與重要資訊</span></a>
        <a href="schedule.html" class="quick-card"><span class="quick-index">02 / MATCH CENTER</span><span class="quick-body"><strong>賽程查詢</strong></span><span class="quick-bottom">比賽日期與對戰安排</span></a>
        <a href="regulations.html" class="quick-card"><span class="quick-index">03 / REGULATIONS</span><span class="quick-body"><strong>競賽規程</strong></span><span class="quick-bottom">賽制與競賽相關規定</span></a>
        <a href="venue-map.html" class="quick-card"><span class="quick-index">04 / LOCATION</span><span class="quick-body"><strong>比賽場地</strong></span><span class="quick-bottom">大甲體育場及交通資訊</span></a>
      </div>
      <div class="home-update"><span class="update-label"><span class="pulse-dot"></span> 報名延期</span><p>賀歲盃報名延至 2027/1/3 23:59（臺灣時間）。</p><a href="announcements.html#official-announcements">查看延期公告</a></div>
    </section>"""


announcements = page_header("LATEST NEWS / OFFICIAL UPDATES", "大會公告", "掌握賀歲盃賽事消息與最新通知。") + """
    <section class="container content-section">
      <div class="content-title"><span class="eyebrow">OFFICIAL INFORMATION</span><h2>賽事資訊</h2></div>
      <article class="notice-feature">
        <div class="notice-top"><span class="tag tag-bright">主視覺資訊</span><span>2027 NEW YEAR CUP</span></div>
        <div class="notice-feature-body"><div><h3>2027 臺中賀歲盃<br>全國足球邀請賽</h3><p>活動時間為 2027 年 1 月 22 日至 24 日，地點為大甲體育場。競賽規程已更新，正式對戰安排依大會公告。</p><a href="event-info.html" class="text-action">查看賽事資訊</a></div><span class="notice-stamp" aria-hidden="true">賀</span></div>
      </article>
      <div id="official-announcements" class="announcement-list" aria-live="polite"></div>
      <div id="announcements-empty" class="quiet-card"><div><h3>更多公告將陸續公布</h3><p>請留意主辦單位最新通知，正式賽程、競賽規程及報名方式公布後會更新在這裡。</p></div></div>
    </section>"""


schedule = page_header("MATCH CENTER / SCHEDULE", "賽程查詢", "依日期查看賀歲盃對戰安排與比賽結果。") + """
    <section class="container content-section">
      <div class="match-board">
        <div class="board-controls">
          <div><span class="control-caption">選擇比賽日期</span><div class="chip-group" role="group" aria-label="比賽日期">
            <button type="button" class="filter-chip is-active" data-day="all" aria-pressed="true">全部日期</button>
            <button type="button" class="filter-chip" data-day="2027-01-22" aria-pressed="false">1/22（五）</button>
            <button type="button" class="filter-chip" data-day="2027-01-23" aria-pressed="false">1/23（六）</button>
            <button type="button" class="filter-chip" data-day="2027-01-24" aria-pressed="false">1/24（日）</button>
          </div></div>
          <div id="match-groups" hidden><span class="control-caption">選擇比賽組別</span><div class="chip-group" data-group-filters role="group" aria-label="比賽組別"></div></div>
        </div>
        <div class="board-title"><div><span class="eyebrow">THE FIXTURES</span><h2>賽事中心</h2></div><span class="tag tag-muted" data-fixture-status>正式賽程待公告</span></div>
        <div class="tab-strip" role="tablist" aria-label="賽事資訊分類">
          <button type="button" id="tab-matches" data-tab="matches" role="tab" aria-selected="true" aria-controls="tab-panel-matches" tabindex="0" class="tab-button is-active">比賽賽程</button>
          <button type="button" id="tab-groups" data-tab="groups" role="tab" aria-selected="false" aria-controls="tab-panel-groups" tabindex="-1" class="tab-button">小組積分</button>
          <button type="button" id="tab-bracket" data-tab="bracket" role="tab" aria-selected="false" aria-controls="tab-panel-bracket" tabindex="-1" class="tab-button">淘汰賽階梯圖</button>
        </div>
        <section id="tab-panel-matches" class="tab-panel" role="tabpanel" aria-labelledby="tab-matches"><div data-fixtures aria-live="polite"></div><div class="empty-panel" data-fixtures-empty><h3>正式對戰表尚未公布</h3><p>賽事日期已確認，詳細場次、隊伍與比賽時間將在大會公告後更新。</p><a class="button-outline" href="announcements.html">前往大會公告</a></div></section>
        <section id="tab-panel-groups" class="tab-panel" role="tabpanel" aria-labelledby="tab-groups" hidden><div class="empty-panel"><h3>小組積分待公布</h3><p>正式分組與成績確認後，將於此公布小組積分資訊。</p></div></section>
        <section id="tab-panel-bracket" class="tab-panel" role="tabpanel" aria-labelledby="tab-bracket" hidden><div class="empty-panel"><h3>淘汰賽資訊待公布</h3><p>正式晉級籤表將依大會賽程與實際比賽結果更新。</p></div></section>
      </div>
      <p class="page-footnote">尚未取得正式對戰資料，頁面不展示其他比賽的隊伍、比分或排名。</p>
    </section>"""


scorers = page_header("MATCH CENTER / GOALS", "射手榜", "記錄每一顆精彩進球，見證球場上的高光時刻。") + """
    <section class="container content-section"><div class="match-board">
      <div class="board-title"><div><span class="eyebrow">TOP SCORERS</span><h2>分組射手榜</h2></div><span class="tag tag-muted" data-scorer-status>進球紀錄待公告</span></div>
      <div id="scorer-groups" class="scorer-filters" hidden><span class="control-caption">選擇比賽組別</span><div class="chip-group" data-scorer-filters role="group" aria-label="射手榜組別"></div></div>
      <div data-scorer-list aria-live="polite"></div>
      <div class="empty-panel" data-scorers-empty><h3>射手榜尚無資料</h3><p>待正式賽事開始並確認球員進球紀錄後，將陸續更新排名。</p><a class="button-outline" href="schedule.html">查看比賽賽程</a></div>
    </div></section>"""


event_info = page_header("EVENT DETAILS / THE TOURNAMENT", "賽事資訊", "新年開踢，相約臺中大甲。") + """
    <section class="container content-section">
      <div class="detail-grid">
        <article class="detail-card"><span class="detail-label">EVENT DATE / 活動日期</span><strong class="date-number">01.22 <em>—</em> 01.24</strong><p>2027 年 1 月 22 日（五）至 1 月 24 日（日）</p></article>
        <article class="detail-card"><span class="detail-label">VENUE / 活動場地</span><strong class="venue-name">大甲體育場</strong><p>臺中市大甲區</p><a class="text-action" href="venue-map.html">查看場地與導航</a></article>
      </div>
      <div class="info-layout">
        <div class="info-copy"><span class="eyebrow">ABOUT THE GAMES</span><h2>賀歲相聚，<br>一起踢出新年好球。</h2><p>2027 臺中賀歲盃全國足球邀請賽將於大甲體育場舉行。歡迎關注賽事公告，掌握活動與對戰資訊。</p></div>
        <div class="info-list"><div><span>活動名稱</span><strong>2027 臺中賀歲盃全國足球邀請賽</strong></div><div><span>比賽組別</span><strong>U15、U12、U10、U8、U6、U40 爸爸組、U18 媽媽組</strong></div><div><span>比賽人制</span><strong>五人制，每隊最多 14 位、隊職員 3 位</strong></div><div><span>正式賽程</span><strong>活動前兩週公告</strong></div><div><span>主辦單位</span><strong>臺中市海線足球協會<br>臺中市山海屯運動協會</strong></div></div>
      </div>
      <div class="content-title" id="registration-dates"><h2>最新報名時程（臺灣時間）</h2></div>
      <div class="info-list"><div><span>報名截止（已延期）</span><strong>2027/1/3 23:59</strong></div><div><span>錄取公告</span><strong>2027/1/4 12:59</strong></div><div><span>球員名單截止</span><strong>2027/1/8 23:59</strong></div><div><span>繳費截止</span><strong>2027/1/15 23:59</strong></div></div>
      <div class="inline-banner"><p>報名與相關截止時間以最新延期公告為準。</p><a href="https://www.ctfatw.com/" target="_blank" rel="noopener noreferrer">前往協會官網報名</a></div>
      <div class="content-title"><h2>活動流程</h2></div>
      <div class="detail-grid rules-summary"><article class="detail-card"><h3>1/22（五）分組預賽</h3><p>07:00–08:00 球隊報到<br>08:00–17:00 分組預賽</p></article><article class="detail-card"><h3>1/23（六）分組複賽</h3><p>07:00–08:00 球隊報到<br>08:00–17:00 分組複賽</p></article><article class="detail-card"><h3>1/24（日）分組決賽</h3><p>07:00–08:00 球隊報到<br>08:00–14:00 分組決賽<br>14:00–17:00 頒獎、閉幕</p></article><article class="detail-card"><h3>報名及聯絡</h3><p>電子報名：協會官網，並加入賽事 LINE 群組。<br>趙志宏總幹事：<a href="tel:0963176897">0963-176897</a></p><a class="text-action" href="https://www.ctfatw.com/" target="_blank" rel="noopener noreferrer">協會官網</a></article></div>
      <div class="inline-banner"><p>各組參賽資格、比賽時間及獎勵請參閱 12/20 版競賽規程。</p><a href="regulations.html">查看競賽規程</a></div>
    </section>"""


regulations = page_header("RULES / TOURNAMENT GUIDE", "競賽規程", "參賽資格、競賽辦法及獎勵規定。") + f"""
    <section class="container content-section"><div class="regulations-card">
      <div class="regulations-art" aria-hidden="true"><span>2027</span><strong>賀</strong><span>RULES</span></div>
      <div class="regulations-copy"><span class="tag tag-muted">規程已公告</span><h2>2027 賀歲盃競賽規程</h2><p>2027 臺中賀歲盃全國足球邀請賽｜12/20 版完整 PDF，共 12 頁。</p><p>報名截止已延至 2027/1/3 23:59（臺灣時間），最新報名時程以<a href="announcements.html#official-announcements">延期公告</a>為準。</p><a href="{REGULATIONS_PDF}" class="button-solid" download>下載競賽規程 PDF</a><a class="text-action pdf-link" href="{REGULATIONS_PDF}" data-regulations-pdf target="_blank" rel="noopener noreferrer">開啟正式競賽規程 PDF</a></div>
    </div>
      <div class="content-title rules-heading"><h2>競賽組別與資格</h2></div>
      <div class="rules-table-wrap"><table class="rules-table"><thead><tr><th scope="col">組別</th><th scope="col">出生日期資格</th><th scope="col">比賽時間</th></tr></thead><tbody>{GROUP_ROWS}</tbody></table></div>
      <p class="page-footnote">U15、U12、U10、U8 分上下半場，中場休息 3 分鐘。成人組出生資格依原 PDF 列示。</p>
      <div class="content-title rules-heading"><h2>競賽辦法與獎勵</h2></div>
      <div class="detail-grid rules-summary">
        <article class="detail-card"><h3>比賽人制及用球</h3><p>五人制；每隊最多 14 位、隊職員 3 位。採低彈 4 號球及中華民國足球協會審定之最新五人制規則。</p></article>
        <article class="detail-card"><h3>小組積分與同分</h3><p>勝 3 分、和 1 分、敗 0 分。平手不延長，每隊各派一名選手輪流踢點球，做為同分時的勝負判決；三隊以上同分依正式規程排序。</p></article>
        <article class="detail-card"><h3>淘汰賽及決賽</h3><p>淘汰賽平手不延長，直接 PK 3 球；準決賽及決賽平手直接 PK 5 球。</p></article>
        <article class="detail-card"><h3>獎勵辦法</h3><p>每位參賽者獎牌一枚；各組依報名隊數頒發獎盃（8 隊取 1 隊）；各歲組冠軍保障 2027 臺中港盃正取資格。</p></article>
      </div>
      <div class="content-title rules-heading"><h2>完整競賽規程</h2></div>
      <object class="rules-pdf" data="{REGULATIONS_PDF}#view=FitH" type="application/pdf" aria-label="賀歲盃競賽規程 PDF 預覽"><p>若瀏覽器不支援 PDF 預覽，請<a href="{REGULATIONS_PDF}" target="_blank" rel="noopener noreferrer">開啟完整 PDF</a>。</p></object>
      <p class="page-footnote">以上為規程重點摘要，完整競賽辦法以大會正式 PDF 及最新公告為準。</p>
    </section>"""


venue = page_header("THE VENUE / TAICHUNG", "比賽場地", "2027 賀歲盃，相約大甲體育場。") + """
    <section class="container content-section">
      <article class="venue-feature"><figure class="venue-photo"><img src="assets/dajia-stadium.jpg" width="599" height="449" loading="lazy" alt="大甲體育場跑道與中央草地的實景照片"><figcaption>照片來源：<a href="https://iplay.sports.gov.tw/GymInfo/Index/14626" target="_blank" rel="noopener noreferrer">全國運動場館資訊網 iPlay</a></figcaption></figure><div class="venue-description"><span class="eyebrow">01 / OFFICIAL VENUE</span><h2>大甲體育場</h2><p class="venue-region">臺中市大甲區 · 臺灣</p><p>賽事於大甲體育場舉行。球場入口、報到地點與各場次分配，請依大會最新通知。</p><a class="button-solid" href="https://www.google.com/maps/search/?api=1&amp;query=%E5%A4%A7%E7%94%B2%E9%AB%94%E8%82%B2%E5%A0%B4%20%E8%87%BA%E4%B8%AD%E5%B8%82" target="_blank" rel="noopener noreferrer">開啟 Google 地圖</a></div></article>
      <p class="page-footnote">地圖搜尋由 Google 地圖提供；行前請確認主辦單位最新公布的交通及報到資訊。</p>
    </section>"""


partners = page_header("ORGANIZERS / PARTNERS", "相關單位", "感謝各單位共同支持賀歲盃足球盛會。") + f"""
    <section class="container content-section"><div class="partner-grid">
      <article class="partner-card"><span class="partner-type">指導單位 / GUIDANCE</span><span class="partner-emblem" aria-hidden="true">指</span><h2>臺中市政府運動局</h2></article>
      <article class="partner-card"><span class="partner-type">主辦單位 / ORGANIZER</span><span class="partner-emblem" aria-hidden="true">主</span><h2>臺中市海線足球協會</h2><a href="https://www.ctfatw.com/" target="_blank" rel="noopener noreferrer">官方網站</a></article>
      <article class="partner-card"><span class="partner-type">主辦單位 / ORGANIZER</span><a class="partner-logo" href="{SHANHAITUN_URL}" target="_blank" rel="noopener noreferrer"><img src="assets/山海屯_logo.jpg" alt="臺中市山海屯運動協會官方標誌" loading="lazy"></a><h2>臺中市山海屯運動協會</h2><a href="{SHANHAITUN_URL}" target="_blank" rel="noopener noreferrer">Facebook</a></article>
      <article class="partner-card"><span class="partner-type">協辦單位 / SUPPORT</span><span class="partner-emblem" aria-hidden="true">協</span><h2>臺中市大安區體育會</h2></article>
      <article class="partner-card"><span class="partner-type">協辦單位 / SUPPORT</span><span class="partner-emblem" aria-hidden="true">協</span><h2>臺中市大安區體育會足球委員會</h2></article>
      <article class="partner-card"><span class="partner-type">協辦單位 / SUPPORT</span><span class="partner-emblem" aria-hidden="true">協</span><h2>臺中市私立大自然幼兒園</h2></article>
      <article class="partner-card"><span class="partner-type">協辦單位 / SUPPORT</span><span class="partner-emblem" aria-hidden="true">協</span><h2>創睿汽車股份有限公司</h2></article>
    </div><p class="page-footnote">單位名稱依 12/20 版競賽規程及活動主視覺列示。</p></section>"""


about = page_header("OUR STORY / NEW YEAR CUP", "關於賀歲盃", "以足球迎接新的一年，讓熱情在球場相遇。") + """
    <section class="container content-section"><div class="about-layout"><div><span class="eyebrow">A NEW YEAR. A NEW GAME.</span><h2>新年第一踢，<br><em>從大甲開始。</em></h2><p>2027 臺中賀歲盃全國足球邀請賽將於 1 月 22 日至 24 日在大甲體育場登場。邀請關注賽事的球迷與選手，一起迎接新春的足球時刻。</p><a class="button-solid" href="event-info.html">了解賽事資訊</a></div><img src="assets/poster.jpg" width="2000" height="1200" loading="lazy" alt="2027 臺中賀歲盃官方主視覺"></div></section>"""


PAGES = {
    "index.html": ("首頁", home),
    "announcements.html": ("大會公告", announcements),
    "schedule.html": ("賽程查詢", schedule),
    "goal-leaderboard.html": ("射手榜", scorers),
    "event-info.html": ("賽事資訊", event_info),
    "regulations.html": ("競賽規程", regulations),
    "venue-map.html": ("比賽場地", venue),
    "partners.html": ("相關單位", partners),
    "about.html": ("關於賀歲盃", about),
}


if __name__ == "__main__":
    for filename, (title, content) in PAGES.items():
        render_page(filename, title, content)
        print(f"Generated {filename}")
