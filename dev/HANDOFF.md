# 記帳小本本 / 小本本 — 專案交接

## 基本資料
- 手機記帳 web app（PWA，加到 iPhone 主畫面），單一檔案 vanilla HTML/CSS/JS
- 線上：https://btsai19.github.io/xiaobenben/ ；repo：btsai19/xiaobenben（main）
- 後端：Firebase 專案 xiaobenben-64249（Spark、Email/密碼登入需驗證信、Firestore asia-east1）
- 使用者：Brandon，寫繁體中文；朋友有英文、印地文使用者

## 檔案與流程（沙盒可能被清掉，以 repo 為準）
- 原始碼：app/index.html（單檔）；build.py 會產生 pkg/（改 Firebase/jspdf 為本地、做 icon、manifest、sw.js）
- 部署：進 xiaobenben/ → cp -r ../pkg/. . && cp ../app/index.html ../小本本.html → git add/commit/push
- 修改方式：寫 python patch 腳本（assert 計數後取代），不要手改超大單行
- 工具：dicttool.py（i18n 加字：add(s,{中文key:[en,ko,es,fr,hi,ja]})）、iconart.py（icon SVG）
- 私人：private/dev.css、dev-codes.txt（開發者外觀，絕不 commit/push）；推完檢查 git ls-files | grep -i -E "private|dev-codes|dev\.css" 要是空的

## 做事規則（Brandon 的習慣）
1. 推之前先問「要不要寫進更新紀錄/彈窗」；很小的改動不寫。他說「直接推不用寫」就直接推、不寫
2. 更新紀錄一天一筆（同天合併），標題要稍微吸睛
3. 每次推送要他明確同意（除非他說直接推）
4. 回覆繁體中文、短、適合手機
5. 自動模式擋推送時：照實說被擋、要做什麼、在哪，問他，不要繞路
6. 長任務要用任務清單，久了要簡短說在做什麼；避免印出超長行（DICT 行用 cut -c）

## 功能概況
- 記帳、分類、備註、帳本/子帳本、帳款（代墊/分帳/待收款）、數據（圓餅/長條/曲線）、月曆、備份匯出（PDF/CSV）
- 8 語言：zh-TW、en-US、zh-CN、ja-JP、ko-KR、es-MX、fr-FR、hi-IN（T(中文key) + DICT/DJA/DCN）
- 外觀：clean、paper、candy、neon、pixel、glass、news、pop、term、chalk、dev(開發者)
  - 標頭用 :is(body:not(.home) .cover,.pvh) 選擇器；側邊選單頭(.dhead.pvh)與收據(.receipt)都跟外觀走
- 開場動畫：同一次開啟 App 不重播；新工作階段 24 小時內且同外觀＝短版(1750ms)；超過 24h 或換外觀＝完整(3760ms)
- 禁止縮放（viewport + touch-action + gesture 事件）
- 標頭顏色延伸到螢幕頂（body.ext + syncExt）；底部分頁是懸浮短膠囊
- 分頁切換滑動動畫統一用 slideSwap()
- 設定：分頁角標開關（cfg.dueBadge）、頂端金額等
- 電腦版會顯示「請用手機開啟」頁：會動的手機模擬、可互動（鍵盤記帳/分帳小遊戲/5 色主題/語言切換）
- 新 icon：紫色斜放收據＋金色勾勾

## 測試方式
- 本機 http.server（port 8787，用完 pkill），Playwright headless Chromium
- 手機：viewport 390 寬、has_touch/is_mobile、service_workers='block'，init script 設 localStorage xbb-inst-skip=1、xbb-lang=zh-TW，註冊 a@t.dev / longenough1，等 6.5 秒，關 dialog
- 一定要複製「建好的」pkg/index.html 到 cl/site/index.html 再測

## 還沒在真機驗證
新 icon、iPhone 縮放封鎖、開場動畫規則、狀態列顏色延伸、滑動動畫手感、電腦版頁面、LINE/WhatsApp/聲音、開發者外觀的選單頭與收據
