# 記帳小本本（小本本）— Claude Code 專案說明

給 Claude Code 讀的專案說明。Brandon 寫繁體中文，請用繁體中文回覆，短、直接。

## 這是什麼
手機記帳 web app（PWA，加到 iPhone 主畫面），單一檔案 vanilla HTML/CSS/JS，無框架。
- 線上：https://btsai19.github.io/xiaobenben/（GitHub Pages，repo btsai19/xiaobenben，main 分支）
- 後端：Firebase 專案 xiaobenben-64249（Spark 方案、Email/密碼登入需驗證信、Firestore asia-east1）
- 朋友有英文、印地文使用者，所以 8 語言都要維護

## Repo 結構
- 根目錄：已建好的成品（index.html、小本本.html、manifest、sw.js、icon、firebase-*.js、jspdf）。GitHub Pages 直接吃這裡，**不要直接改根目錄的 index.html**
- dev/index.src.html：**原始碼（要改這個）**
- dev/build.py：把原始碼建成成品（改成本地 Firebase/jspdf、產生 icon、manifest、sw.js、preview）
- dev/dicttool.py：i18n 加字工具
- dev/iconart.py：icon SVG 繪製
- dev/HANDOFF.md：功能概況與測試方式
- dev/test-example.py：Playwright 測試範例

### 建置注意（Claude Code 環境不同於舊沙盒）
build.py 用相對路徑：讀 `app/index.html`、寫 `pkg/`，並 `sys.path.insert(0,'/home/claude')` 匯入 iconart。移到新環境時：
1. 建一個工作資料夾，放 `app/index.html`（= dev/index.src.html 的複本）、`pkg/`（先把根目錄的 firebase-*.js、jspdf.umd.min.js 複製進去）、iconart.py
2. 把 build.py 裡的 `/home/claude` 改成 iconart.py 所在路徑（或改成 `dirname(__file__)`），然後 `python3 build.py`
3. 建好把 `pkg/` 內容覆蓋回 repo 根目錄，並把 pkg/index.html 另存為 `小本本.html`
建議第一件事：把這些路徑整理成 repo 內可直接跑的腳本（例如 `dev/build.sh`），之後就不用手動搬。

## 修改方式
- 用 python patch 腳本修改：取代前先 `assert s.count(舊字串)==1`，再寫回
- index.html 有超長行（DICT/DJA/DCN 翻譯表），不要整行印出，用 `cut -c1-200` 或窄範圍 grep
- 文字一律用 `T('中文key', ...)`；新增文字要用 dicttool.add 補齊 8 語言：zh-TW、en-US、zh-CN、ja-JP、ko-KR、es-MX、fr-FR、hi-IN（DICT 陣列順序 en,ko,es,fr,hi；DJA=日文；DCN=簡中）
- 外觀（skin）：clean、paper、candy、neon、pixel、glass、news、pop、term、chalk、dev。標頭用 `:is(body:not(.home) .cover,.pvh)` 選擇器；側邊選單頭 `.dhead.pvh`、收據 `.receipt` 也跟外觀走。新增 UI 要逐一檢查每種外觀
- 開發者外觀（dev）的 CSS 是**私人檔案**（Brandon 本機的 private/dev.css、dev-codes.txt），不在 repo 的明文裡，**絕不 commit/push**。每次推完檢查：`git ls-files | grep -i -E "private|dev-codes|dev\.css"` 必須是空的

## 重要功能與規則（別弄壞）
- 開場動畫：同一次開啟 App 不重播（sessionStorage `xbb-live`）；新工作階段 24 小時內且同外觀＝短版；超過 24 小時或換外觀＝完整版（localStorage `xbb-splash-at`）
- 禁止縮放（viewport maximum-scale、touch-action、gesture 事件）
- 標頭顏色延伸到螢幕頂（`body.ext` + `syncExt()`）；底部分頁是懸浮短膠囊
- 畫面切換滑動動畫統一用 `slideSwap()`
- 結清單筆要有確認視窗（`ask(...)`）；「全部結清」原本就有
- 驗證畫面有「信裡的連結點不了？」：貼上驗證連結用 `auth.applyActionCode` 直接驗證（Gmail 會把 Firebase 預設驗證信的連結關掉）
- 電腦版會顯示「請用手機開啟」頁（`html.isdesk`），有會動、可互動的手機模擬
- 更新紀錄在 index.html 裡的列表（搜尋 `title:'` 與 `v:` 版本物件）

## Brandon 的工作規則
1. **推送前先問**：這次改動要不要寫進更新紀錄/彈窗？很小的改動不寫。他說「直接推不用寫」就直接推、不寫
2. 更新紀錄**一天一筆**（同天合併），標題稍微吸睛，細節放下面
3. 每次推送要他明確同意，除非他說「直接推」
4. 被自動模式/權限擋住時：照實說被擋、要做什麼、在哪，問他，不要繞路
5. 不能繞過被封鎖的服務（Firebase 信件樣板編輯被 Firebase 擋住，改不了）
6. 長任務用任務清單；久沒回報就簡短說在做什麼
7. 沒有真機驗證過的要老實說（iPhone 縮放封鎖、狀態列顏色、動畫手感、電腦版頁面、LINE/WhatsApp、聲音、開發者外觀的選單頭與收據）

## 測試
- 本機 `python3 -m http.server 8787 --bind 127.0.0.1`（用完 kill），Playwright headless Chromium
- 手機 context：viewport 390 寬、`has_touch`、`is_mobile`、`service_workers='block'`、init script 設 `localStorage xbb-inst-skip=1`、`xbb-lang=zh-TW`
- 註冊流程：a@t.dev / longenough1，等 6.5 秒，關掉 dialog
- **一定要測建好的成品**（pkg/index.html），不是原始碼
- 逐一切換外觀截圖確認；確認沒有 pageerror

## 還沒做 / 想法
- 把建置路徑整理成 repo 內可直接執行的腳本
- 其他專案（麻將記分桌、算牌練習桌、THE GRID 等）是獨立專案，不在這個 repo
