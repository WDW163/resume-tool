import streamlit as st
import urllib.request
import json

st.set_page_config(page_title="HR简历精修神器", page_icon="📝")
st.title("📝 HR 视角 · 简历精修神器")
st.markdown("把你干瘪的流水账经历贴进来，资深 HR 帮你改写成大厂高薪格式！")

# 从云端保险箱自动读取密钥
api_key = st.secrets["DEEPSEEK_API_KEY"]

original_resume = st.text_area("请粘贴你的原版经历/项目描述：", height=200)

if st.button("🚀 一键升华（免费体验）", type="primary"):
    if not original_resume:
        st.warning("请先粘贴你的经历哦！")
    else:
        with st.spinner("HR 正在绞尽脑汁为你润色..."):
            url = "https://api.deepseek.com/chat/completions"
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}"
            }
            
            system_prompt = """你现在是一个拥有10年经验的资深互联网大厂HR。
            请帮我优化以下这段大学生的简历经历。要求：
            1. 使用 STAR 法则（情境、任务、行动、结果）重新组织语言。
            2. 语言必须精炼、专业，多使用强动词（如：主导、推进、落地、优化）。
            3. 尽可能将描述量化（比如提升了百分之几、服务了多少人等）。
            4. 不要捏造虚假经历，只做表达上的极致升华。
            5. 直接输出优化后的简历内容，不需要任何废话和开场白。"""
            
            data = {
                "model": "deepseek-chat",
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": original_resume}
                ]
            }

            try:
                req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), headers=headers, method='POST')
                with urllib.request.urlopen(req) as response:
                    result = json.loads(response.read().decode('utf-8'))
                    reply = result['choices'][0]['message']['content']
                    
                    st.success("✅ 优化完成！可以直接复制下方内容：")
                    st.code(reply, language="markdown")
                    
            except Exception as e:
                st.error(f"出错了，请检查云端密钥配置: {e}")
