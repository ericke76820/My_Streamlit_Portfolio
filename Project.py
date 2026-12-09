import streamlit as st
import base64
from pathlib import Path


# --- 網頁設定 ---
st.set_page_config(page_title="我的作品集", page_icon="🚀", layout="wide")

# --- 路徑設定 ---
# 取得目前這份 app.py 所在的資料夾路徑
current_dir = Path(__file__).parent if "__file__" in locals() else Path.cwd()
# 指向你的 assets 資料夾
ASSETS_DIR = current_dir / "assets"
# 定義檔案路徑
PDF_FILE = ASSETS_DIR / "第十二組_專題成果發表書.pdf"
MP4_FILE = ASSETS_DIR / "profile.mp4"

# --- 側邊欄 ---
with st.sidebar:
    st.title("導覽選單")
    st.markdown("---")
    st.write("🏃‍♂️ [個人簡介](#about)")
    st.write("🎓 [大學專題](#project)")
    st.write("📁 [個人作品](#portfolio)")
    st.write("📫 [聯絡我](#contact)")

# --- 主頁面：個人簡介 ---
st.title("👨‍💻 你好，我是 柯柏維", anchor="about")
st.subheader("研究方向：電腦視覺、AI 應用與軟硬體整合")
st.write("""
目前為高雄大學電機系計算機組碩士生，畢業於國立屏東大學電腦與通訊學系。熟悉與常接觸 Python、C 並且涉獵 Java，對人工智慧的落地應用與系統開發充滿熱情。

在大學在學期間除了扎實的資訊科學基礎（如資料結構、計算機組織），原本對於人工智慧感興趣的我，透過大學專題讓我更加了解人工智慧相關領域，決心研究所踏入研究這方面並且結合熱衷於動手實作的興質，以下為自己目前的實作經驗：
* **軟硬體系統整合：** 曾參與開發智慧電控水果分級機，解決嵌入式系統與影像辨識模型的兼容性問題。
* **AI 模型本地端部署：** 熟悉利用 LM Studio 與 Ollama 部署 Gemma、gpt-oss 等開放權重語言模型。
* **API 與系統串接：** 具備將本地 AI 模型整合至 Discord Bot 與 OpenClaw 系統的實務經驗。

我擅長從問題出發，透過程式將想法具現化，並期待未來能在軟體工程領域持續探索與成長並且著重於研究人工智慧領域。
""")

st.markdown("---")

# --- 主頁面：大學專題展示 ---
st.header("🎓 大學專題：智慧電控水果分級機", anchor="project")

# 建立兩欄：左邊放影片，右邊放文字介紹與 PDF
col_video, col_info = st.columns([3, 2])

with col_video:
    st.subheader("📺 專題演示影片")
    if MP4_FILE.exists():
        # 顯示影片，設置 start_time 可以指定開始秒數
        st.video(MP4_FILE, format="video/mp4", start_time=0)
        st.caption("這是我們專題的實際運行演示。")
    else:
        st.error(f"找不到影片檔案：{MP4_FILE}，請確認檔案已放入 assets 資料夾。")

with col_info:
    st.subheader("📝 專題摘要")
    st.write("""
    在這項專題中:
    - **我的負責範圍：機器學習、圖像處理與模型整合** 
    - **系統流程：** 主體使用Raspberry Pi 4。當水果輸入後會先經過攝影機拍照且計算重量(HX711電子秤套件)。再將圖片交由訓練好的模型處理圖像分割，將分割好的圖片與重量進行計算。再交由電控元件依照水果等級分至相對應的區塊。
    - **遇到的限制：**  訓練好的圖像分割模型與嵌入式系統的兼容性問題、機器學習環境、套件建置與衝突。
    """)
    
    st.markdown("---")
    
    # PDF 展示區塊
    st.subheader("📄 專題詳細報告")
    if PDF_FILE.exists():
        # 1. 提供下載按鈕
        with open(PDF_FILE, "rb") as f:
            PDFbyte = f.read()
        st.download_button(
            label="📥 下載 PDF 專題報告",
            data=PDFbyte,
            file_name="大學專題報告.pdf",
            mime="application/pdf",
        )
        
        st.write("或是直接在下方預覽：")
        st.pdf(PDFbyte, height=600)
        st.caption("若無法顯示專題更詳細的資訊，請直接下載出來!")

    else:
        st.error(f"找不到 PDF 檔案：{PDF_FILE}，請確認檔案已放入 assets 資料夾。")

st.markdown("---")

# (後續的個人作品專案和聯絡資訊區塊保持不變...)
# 個人作品
# 定義作品資料
projects = [
    {
        "title": "Discord Bot (串接 LM Studio)",
        "file": ASSETS_DIR / "project_discord.mp4",
        "desc": "展示 Discord AI 助手的實際互動過程，包含自然語言對話與特定指令的執行回饋。",
        "url": "",
        "detail": "系統運行演示",
    },
    {
        "title": "Discord Bot - 核心架構",
        "file": ASSETS_DIR / "project_discord.png",
        "desc": "**技術堆疊：Python、discord.py、OpenAI Python SDK、asyncio**\n\n"
                "使用 discord.py 處理 Discord 互動，並透過 OpenAI Python SDK "
                "連接 LM Studio 的本地模型，實作 AI 對話與工具呼叫。"
                "工具包含網路搜尋、目錄分析與依允許清單開啟網頁；"
                "同時使用 asyncio 處理非同步訊息。",
        "url": "https://github.com/ericke76820/DISCORD_BOT",
        "detail": "核心程式碼展示",
    },
    {
        "title": "OpenClaw Web GUI 整合應用",
        "file": ASSETS_DIR / "project_openclaw_decode.mp4",
        "desc": "展示透過 OpenClaw Dashboard 直接與後端 Ollama 模型進行互動與指令下達的流暢體驗。",
        "url": "",
        "detail": "系統運行演示",
    },
    {
        "title": "本地 LLM 模型比較",
        "file": ASSETS_DIR / "project_openclaw.png",
        "desc": "**技術堆疊：Ollama, OpenClaw, PowerShell**\n\n圖為展示 OpenClaw Gateway 與背景服務的運行狀態。透過 Ollama 將大型語言模型（如 Qwen）部署於本地端，並將節點成功註冊至 OpenClaw Dashboard，實現無需依賴雲端資源的純本地端 AI 網頁控制中心。使用 Ollama 與 OpenClaw 測試不同模型，觀察工具呼叫、數字處理與回覆表現，並整理實驗結果與限制。",
        "url": "https://github.com/ericke76820/LMTestingReport",
        "detail": "伺服器運行狀態展示",
    }
]

# --- 個人作品迴圈 ---
st.header("📁 個人作品", anchor="portfolio")

for p in projects:
    col_media, col_txt = st.columns([3, 2])

    with col_media:
        st.subheader(f"🖼️/📺 {p['title']}")
        
        if p["file"].exists():
            # 取得副檔名並轉為小寫
            file_extension = p["file"].suffix.lower()
            
            # 判斷檔案類型
            if file_extension in [".mp4", ".mov", ".avi"]:
                st.video(str(p["file"]))
                st.caption(f"{p['detail']}")
            elif file_extension in [".png", ".jpg", ".jpeg", ".gif"]:
                st.image(str(p["file"]), use_container_width=True)
                st.caption(f"{p['detail']}")
            else:
                st.warning(f"不支援的檔案格式：{file_extension}")
        else:
            st.error(f"找不到檔案：{p['file'].name}，請確認檔案已放入 assets 資料夾。")
    

    with col_txt:
        st.subheader(f"🖼️ 作品說明")
        st.write(p["desc"])
        if p["url"].strip():
            st.subheader(f"作品連結:")
            st.write(p["url"])
    
    st.markdown("---")

st.subheader("📫 聯絡方式", anchor="contact")
st.write("""
    聯絡我
    - **電子郵件：** m1155158@mail.nuk.edu.tw
    - **電話：** 0937798302
    """)