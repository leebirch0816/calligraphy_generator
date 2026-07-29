from pathlib import Path
from datetime import datetime
from io import BytesIO
import base64

import streamlit as st
from PIL import Image
from openai import OpenAI

ROOT = Path(__file__).resolve().parent
OUT_DIR = ROOT / "outputs"
OUT_DIR.mkdir(exist_ok=True)

DEFAULT_TEXT = "夫天地者，萬物之逆旅也；光陰者，百代之過客也。"

STYLE_PRESETS = {
    "顏真卿風格（厚重、端正、有力）": "Yan Zhenqing style Chinese calligraphy, powerful Tang dynasty regular script, thick and dignified brush strokes, upright structure, robust and confident, black ink on plain white paper",
    "王羲之風格（行書、流動）": "Wang Xizhi style Chinese calligraphy, elegant semi-cursive brushwork, flowing rhythm, refined and graceful black ink on plain white paper",
    "歐陽詢風格（瘦硬、嚴整）": "Ouyang Xun style Chinese calligraphy, slender strict regular script, precise structure, sharp disciplined black ink on plain white paper",
}

st.set_page_config(page_title="書法生成器", layout="centered")
st.title("書法生成器")
st.caption("輸入文字後生成整篇書法作品。")

with st.expander("API Key", expanded=True):
    api_key = st.text_input("OpenAI API key", type="password", placeholder="sk-...")
    st.write("只在這次頁面使用。")

text = st.text_area("輸入文字", value=DEFAULT_TEXT, height=140)
style_name = st.selectbox("書法風格", list(STYLE_PRESETS.keys()))
quality = st.selectbox("品質", ["medium", "low", "high"], index=0)
size = st.selectbox("尺寸", ["1024x1536", "1024x1024", "1536x1024"], index=0)

strict_text = st.checkbox("盡量保持文字正確", value=True)

prompt = f"""
Create a finished Chinese calligraphy artwork.

Exact text to render:
{text}

Style:
{STYLE_PRESETS[style_name]}

Layout requirements:
- Traditional vertical Chinese layout, columns arranged from right to left.
- Black ink only on a clean plain white background.
- No seals, no stamps, no frame, no decorative paper texture.
- Make the characters large, legible, balanced, and visually finished.
- Preserve the punctuation marks from the text.
""".strip()

if strict_text:
    prompt += "\n- The text must match the provided Chinese text exactly. Do not add, remove, replace, or invent characters."


if st.button("生成作品", type="primary"):
    if not api_key.strip():
        st.error("請先輸入 OpenAI API key。")
    elif not text.strip():
        st.error("請先輸入文字。")
    else:
        with st.spinner("正在生成，通常需要幾十秒..."):
            try:
                client = OpenAI(api_key=api_key.strip())
                result = client.images.generate(
                    model="gpt-image-1",
                    prompt=prompt,
                    size=size,
                    quality=quality,
                    n=1,
                )
                b64 = result.data[0].b64_json
                img = Image.open(BytesIO(base64.b64decode(b64))).convert("RGB")
                out_path = OUT_DIR / f"calligraphy_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                img.save(out_path)
                st.image(img, caption="作品預覽", use_container_width=True)
                st.success(f"已儲存：{out_path}")
            except Exception as e:
                st.error("生成失敗。請確認 API Key、額度、網路連線，或稍後再試。")
                st.exception(e)

