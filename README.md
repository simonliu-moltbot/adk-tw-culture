# 🎨 Taiwan Culture Guide Agent (台灣藝文展覽小幫手)

This is a Google ADK agent that helps users find cultural events and exhibitions in Taiwan using government open data.

這是一個 Google ADK Agent，利用政府開放資料協助使用者搜尋台灣的藝文活動與展覽資訊。

## Features (功能)
- **City Search**: Find exhibitions in specific cities (e.g., Taipei, Kaohsi).
  - 城市搜尋：查詢特定城市的展覽 (如：台北、高雄)。
- **Keyword Search**: Filter by topic (e.g., Photography, Anime).
  - 關鍵字搜尋：依主題過濾 (如：攝影、動漫)。
- **Real-time Data**: Fetches directly from Ministry of Culture Open Data.
  - 即時資料：直接串接文化部開放資料。

## Setup (安裝設定)

### Prerequisites (前置需求)
- Python 3.11+
- Docker (optional)
- **Google API Key** (for Gemini model)

### Installation (安裝)
1. Clone the repo / 複製專案:
   ```bash
   git clone <repo_url>
   cd adk-tw-culture
   ```
2. Set up environment / 設定環境變數:
   ```bash
   cp .env.example .env
   # Edit .env and set GOOGLE_API_KEY=your_key_here
   ```

## Usage (使用方法)

### Local Development (Web UI) / 本地開發
```bash
pip install -r requirements.txt
make dev
```
Open browser at `http://localhost:8000`.

### Docker Run / Docker 執行
```bash
make build
make run
```
Open browser at `http://localhost:8000`.

### CLI Mode / 命令列模式
To test without the Web UI:
```bash
python tw_culture/main.py
```

## Data Source (資料來源)
- [Ministry of Culture Open Data (文化部開放資料)](https://cloud.culture.tw/)
