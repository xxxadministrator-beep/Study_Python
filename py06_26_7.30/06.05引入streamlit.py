import streamlit as st

import streamlit as st

# 设置页面的配置项
st.set_page_config(
    page_title="Streamlit 入门",
    page_icon="😂",
    # 布局
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://www.extremelycoolapp.com/help',
        'Report a bug': "https://www.extremelycoolapp.com/bug",
        'About': "# This is a header. This is an *extremely* cool app!"
    }
)




st.title("Streamlit 入门演示")
st.header("Streamlit 一级标题")
st.subheader("Streamlit 二级标题")

st.write("清晨，在第一缕阳光中醒来，推窗即可拥抱满眼绿意；夜晚，凭栏远眺城中的漫天星火，静享属于自己的惬意时光。这里不仅是一个居住的场所，更是心灵停泊的避风港，静候着下一位主人开启美好生活的新篇章。")
st.write("作为日常使用频率极高的洗手间，设计上严格遵循了干湿分离的原则。淋浴区通过透明钢化玻璃进行隔断，有效防止水汽和水花外溅，保持了洗漱区的干爽与洁净。内部不仅配置了智能马桶、恒温花洒和大容量防雾镜柜，还安装了高效的风暖浴霸与防臭地漏，通风排湿性能优异，让每一次洗漱体验都变得舒适而愉悦。整体空间在这些品质细节的烘托下，展现出一种质感满满的居家氛围。")
st.write("全屋的采光与视野同样令人称道。客厅与主卧均配备了超大尺寸的断桥铝双层中空玻璃窗，主区域更是采用了通透的落地窗设计，不仅能最大化地引入自然阳光，让室内显得宽敞明亮，其出色的密封性还能有效隔热防尘，将室外的四时风景变为了最动人的墙面装饰。")

# st.image("./resources/屏幕截图 2026-08-08 212033.png")
# st.audio("")
# st.video("./resources/video.mp4")
st.logo('resources/屏幕截图 2026-08-08 212033.png')

student_data = {
    "姓名": ['小王','小五','唐三','唐浩','三三'],
    '学号': ["20250455037","20250468002","20250458221","2025044231","20250468001"]
}
st.table(student_data)

name = st.text_input("请输入姓名")
st.write(f"您输入的姓名为:{name}")
password = st.text_input("请输入密码",type = "password")
st.write(f"您输入的密码为：:{password}")


gender = st.radio("请输入您的性别",['man','woman','unknown'])
st.write(f"您的性别为{gender}")


