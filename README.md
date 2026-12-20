# 2027 臺中賀歲盃全國足球邀請賽網站

獨立靜態網站，參考城市盃的功能架構，主視覺使用本資料夾原有的 `主視覺.png`。首頁以大幅主視覺、活動日期、場地及四個快速入口為主，其他資訊分別放在內頁。

## 已確認資訊

- 活動：2027 臺中賀歲盃全國足球邀請賽
- 日期：2027 年 1 月 22–24 日
- 地點：大甲體育場
- 指導單位：臺中市政府運動局
- 主辦單位：臺中市海線足球協會、臺中市山海屯運動協會
- 協辦單位：創睿汽車股份有限公司

依官方主視覺及 12/20 版競賽規程整理。七組報名資格、五人制比賽時間、活動流程及獎勵已更新；正式對戰與成績仍待公布。
正式規程：`assets/regulations-20261220.pdf`（原檔 2027臺中賀歲盃全國足球邀請賽－競賽規程1220.pdf，共 11 頁）。山海屯運動協會標誌與 Facebook 連結由大會提供。

## 開啟網站

啟用 GitHub Pages 後的預計網址：https://taichung-city-coastal.github.io/2027-newyear-cup/

直接開啟 `index.html`，或在此資料夾執行 `python -m http.server 8000`，以 `http://localhost:8000/` 預覽。上傳到一般靜態網站空間時，請包含 `.html`、`css/`、`js/`、`assets/`。

## 後續維護

- `build_site.py`：所有九個頁面的 HTML 來源。更新內文後執行 `python -X utf8 build_site.py`。
- `css/site.css`：全站主視覺配色、頁面及手機排版。
- `js/site.js`：手機導覽、公告、賽程切換及射手榜顯示。
- `js/data.js`：大會公布新資料後，填入 `fixtures`、`groups`、`scorers`、`announcements`。競賽規程 PDF 可置於 `assets/` 並設定 `regulationsPdf`。
- `assets/poster.jpg`：由原始主視覺轉成網頁載入較快的 JPG，原始 PNG 保留在根目錄。

目前比分與射手資料仍為空，頁面會明確標示待公告；競賽規程已公告。協會官網的「回主網頁」連結沿用城市盃的 https://www.ctfatw.com/。
