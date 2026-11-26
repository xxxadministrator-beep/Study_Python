import streamlit as st
import os
from openai import OpenAI
import streamlit as st
from openai.resources.skills import content

print("--------->重新执行此文件，渲染展示页面")

st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="💩",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={}
)

#大标题
st.title("AI智能伴侣")

# Logo
# 侧边栏 Logo（仅侧边栏可见）
# st.logo("resources/logo.png")


# 系统提示词
system_prompt = "你是一名可爱的AI助理，你的名字是小徐，请你使用温柔可爱的语气回答用户的问题"

# 初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []


# 显示聊天记录
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])


#创建与AI大模型交互的客户端对象（DEEPSEEK_API_KEY：环境变量的名字，值是DeepSeek的API_KEY）
client = OpenAI(api_key='ollama',base_url="http://localhost:11434/v1/")

prompt = st.chat_input("请输入问题")
if prompt:
    st.chat_message("user").write(prompt)
    print("--------->调用AI大模型，提示词：",prompt)

    # 保存用户输入的提示词
    st.session_state.messages.append({"role": "user", "content": prompt})


    # 调用AI大模型
    # response = client.chat.completions.create(
    #     model="deepseek-v4-pro",
    #     messages=[
    #         {"role": "system", "content": system_prompt},
    #         *st.session_state.messages
    #     ],
    #     stream=False
    # )

    response = client.chat.completions.create(
        model="deepseek-r1:1.5b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        stream=True
    )

    #输出大模型返回的结果(非流式输出)
    # print("<----------AI大模型返回的结果：",response.choices[0].message.content)
    # st.chat_message("assistant").write(response.choices[0].message.content)

    # 输出大模型返回的结果（流式输出）
    response_message = st.empty()

    full_response = ""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            content = chunk.choices[0].delta.content
            full_response += content
            response_message.chat_message("assistant").write(content)



    # 保存大模型返回的结果
    st.session_state.messages.append({"role": "assistant", "content": response.choices[0].message.content})



