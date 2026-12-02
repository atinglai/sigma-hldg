# SIGMA 新格控股 — 企業網站

[GitHub Pages 預覽](https://atinglai.github.io/sigma-hldg/)

新格控股（SIGMA Enterprise）多頁式企業網站，完成後將取代現行官網 www.sigma-hldg.com。內容以官網現行介紹為準（再生鋁合金、鋁液直供、鋅合金、廢金屬貿易）。繁體中文為主，並預留简体中文／English／日本語架構。

視覺為清新明亮的環保風：白綠底色、葉綠色重點、天空藍點綴、葉片造型圓角；頁面主視覺為明亮漸層搭配相框照片。廠區、設備、原料與環保產品照片取自新格官網；部分產業照片為授權圖庫，每張皆標示「產業示意」，並列於 `/credits/`。純靜態 HTML/CSS/JS，無框架，執行時不連線第三方。

## 頁面
| 路徑 | 頁面 |
|---|---|
| `/` | 首頁 |
| `/about/` | 關於新格（簡介、理念、規模與品牌、廠區環境、沿革） |
| `/products/` | 產品中心（ADC 系列含成分比較、3104/5182/6063/3033、鋁液直供、鋅合金、YSBC3、原料採購圖庫） |
| `/technology/` | 製程與品質（生產流程、生產現場、核心技術、品質管理） |
| `/sustainability/` | 永續循環（再生鋁、鋁灰資源化產品、環保設備、企業社會責任） |
| `/support/` | 技術支援（37 則可搜尋問答、壓鑄參數表） |
| `/locations/` | 全球據點（可篩選） |
| `/contact/` | 聯絡我們（表單產生寄往 info@sigmakao.com 的電子郵件） |
| `/credits/` | 圖片來源（僅繁中） |
| `/zh-hans/` `/en/` `/ja/` | 各語言同路由；未翻譯頁為 noindex 佔位頁，連回繁中 |

## 修改內容
所有 HTML 皆由程式產生，請勿手動修改 HTML。需要 Python 3.12 以上（本機使用 3.14：`py -3.14`）。

| 檔案 | 內容 |
|---|---|
| `tools/site_data.py` | 合金成分、據點、沿革、聯絡信箱 |
| `tools/faq.py` | 技術問答與壓鑄參數表 |
| `tools/i18n.py` | 語言、路由、介面文字 |
| `tools/build.py` | 頁面內容與版型；`VERSION` 為資源快取鍵（CSS/JS/字型變更時要更新，`assets/site.css` 的字型網址也要同步） |
| `tools/official_photos.json` | 新格官網照片清單：原圖、標題、來源頁、裁切範圍 |
| `tools/official_photos.py` | 去除官網縮圖的相框陰影、裁切並轉 WebP → `assets/photos/official/` |
| `tools/official_src/` | 官網照片原圖 |
| `tools/photos.json` / `tools/photo_grade.mjs` | 授權圖庫照片清單與處理腳本（4:3 卡片圖） |
| `tools/photos.py` | `img`、`figure`、`hero_art`、`gallery`、`mosaic` 等圖片輔助函式 |
| `tools/font_subset.py` | 依實際用字重新裁切 Noto Sans TC |
| `tools/og_image.py` | 產生社群分享縮圖 `assets/og-image.png` |

```powershell
py -3.14 -m pip install pillow fonttools brotli          # 一次性安裝
py -3.14 tools/official_photos.py                         # 官網照片有變更時
py -3.14 tools/build.py                                   # 產生所有頁面
py -3.14 tools/font_subset.py 路徑\NotoSansTC.ttf          # 文案變更後（字型下載方式見檔頭）
```
翻譯其他語言：在 `build.py` 撰寫該語言的頁面函式並註冊到 `BODIES`，再把語言加入 `TRANSLATED`。正式網域上線時修改 `build.py` 的 `BASE_URL`。

## 預覽與檢查
```powershell
py -3.14 -m http.server 4286 --bind 127.0.0.1
py -3.14 docs/verify-site.py [--source]   # 連結、id、aria、用語、官網找不到的內容、40 個 ADC 成分值比對官網
py -3.14 docs/check-public.py             # 部署後：公開檔案與本機一致
```

## 部署
GitHub Pages 發布 `main` 分支根目錄（`.nojekyll`）。推送後確認 Pages 部署完成，再執行 `check-public.py`。

## 上線前待辦
- 公司確認文案、數據與認證清單；如有高解析度原始照片，替換 `tools/official_src/` 後重跑 `official_photos.py`。
- 正式表單後端（目前表單會開啟訪客的電子郵件程式）。
- 自訂網域、更新 `BASE_URL`、舊 `.aspx` 網址轉址（需在網域伺服器／DNS 端處理）。
- 简体中文／English／日本語翻譯。
