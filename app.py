import streamlit as st
import requests
from bs4 import BeautifulSoup
import re

# 网页配置
st.set_page_config(page_title="小说ID识别器", page_icon="📖")

st.title("📖 精准小说提取器")
st.caption("输入 ID 自动匹配 GoodNovel 和 MotoNovel 书名")

# 核心功能函数
def clean_title(title):
    if not title: return ""
    junk_patterns = [r'(?i)\s*[-—|:]\s*motonovel.*', r'(?i)\s*[-—|:]\s*goodnovel.*', r'(?i)\s*[-—|:]\s*read\s+online.*']
    for pat in junk_patterns:
        title = re.sub(pat, '', title)
    return title.strip()

def fetch_title(url, site_key, code):
    headers = {"User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15"}
    try:
        resp = requests.get(url, headers=headers, timeout=5)
        if resp.status_code == 200:
            soup = BeautifulSoup(resp.text, 'html.parser')
            # 尝试从 title 或 h1 提取
            title = soup.title.string if soup.title else ""
            if not title or site_key in title.lower():
                h1 = soup.find('h1')
                if h1: title = h1.get_text()
            return clean_title(title)
    except:
        return None
    return None

# UI 界面
code = st.text_input("请输入小说代码 (ID):", placeholder="例如: 123456")

if st.button("开始识别", type="primary"):
    if code:
        with st.spinner('正在全网搜索...'):
            col1, col2 = st.columns(2)
            
            # MotoNovel 检查
            mn_title = fetch_title(f"https://motonovel-h5.bkneng.com/book/{code}", "motonovel", code)
            with col1:
                st.subheader("MotoNovel")
                if mn_title:
                    st.success(mn_title)
                    st.code(mn_title) # 点击即可复制
                else:
                    st.error("未找到")

            # GoodNovel 检查
            gn_title = fetch_title(f"https://www.goodnovel.com/book/{code}", "goodnovel", code)
            with col2:
                st.subheader("GoodNovel")
                if gn_title:
                    st.success(gn_title)
                    st.code(gn_title) # 点击即可复制
                else:
                    st.error("未找到")
    else:
        st.warning("请输入代码后再点击识别")

st.info("提示：在手机上长按上方浅灰色框内的文字即可快速复制书名。")
