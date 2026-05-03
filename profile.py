import streamlit as st


st.set_page_config(
    page_title="lk | AI 应用工程师",
    page_icon="🧡",
    layout="centered",
)


WARM_ORANGE = "#FF8C42"
SOFT_ORANGE = "#FFA552"
CREAM = "#FBF9F4"
TEXT = "#2F2A25"
MUTED = "#786F66"


st.markdown(
    f"""
    <style>
        :root {{
            --warm-orange: {WARM_ORANGE};
            --soft-orange: {SOFT_ORANGE};
            --cream: {CREAM};
            --text: {TEXT};
            --muted: {MUTED};
            --card: #FFFFFF;
            --line: #F0E4D8;
        }}

        .stApp {{
            background: var(--cream);
            color: var(--text);
        }}

        .block-container {{
            max-width: 720px;
            padding-top: 2.4rem;
            padding-bottom: 3rem;
        }}

        h1, h2, h3, p, span, div {{
            letter-spacing: 0;
        }}

        .hero {{
            text-align: center;
            padding: 1.2rem 0 1.5rem;
        }}

        .avatar {{
            width: 112px;
            height: 112px;
            margin: 0 auto 1rem;
            border-radius: 999px;
            background: linear-gradient(145deg, #E9E2DA, #CFC8BF);
            border: 6px solid #FFFFFF;
            box-shadow: 0 12px 30px rgba(255, 140, 66, 0.15);
            display: flex;
            align-items: center;
            justify-content: center;
            color: #8B8178;
            font-size: 2rem;
            font-weight: 700;
        }}

        .name {{
            margin: 0;
            color: var(--text);
            font-size: 2.1rem;
            font-weight: 750;
            line-height: 1.15;
        }}

        .title {{
            margin: 0.45rem 0 0;
            color: var(--warm-orange);
            font-size: 1.05rem;
            font-weight: 650;
        }}

        .intro {{
            max-width: 560px;
            margin: 0.75rem auto 0;
            color: var(--muted);
            font-size: 1rem;
            line-height: 1.75;
        }}

        .section-title {{
            margin: 2.1rem 0 0.75rem;
            color: var(--text);
            font-size: 1.35rem;
            font-weight: 750;
        }}

        .group-title {{
            margin: 1.1rem 0 0.55rem;
            color: #4A4038;
            font-size: 0.98rem;
            font-weight: 700;
        }}

        .badge-wrap {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.55rem;
            margin-bottom: 0.25rem;
        }}

        .badge {{
            display: inline-flex;
            align-items: center;
            min-height: 2rem;
            padding: 0.32rem 0.75rem;
            border-radius: 999px;
            background: #FFF2E8;
            color: #6C3B18;
            border: 1px solid #FFD9BF;
            font-size: 0.9rem;
            font-weight: 600;
            white-space: nowrap;
        }}

        .project-title {{
            margin: 0 0 0.75rem;
            color: var(--text);
            font-size: 1.08rem;
            font-weight: 750;
        }}

        .project-line {{
            margin: 0.35rem 0;
            color: var(--muted);
            font-size: 0.92rem;
            line-height: 1.62;
        }}

        .project-line strong {{
            color: #4A4038;
        }}

        .project-link {{
            display: inline-flex;
            align-items: center;
            margin-top: 0.55rem;
            color: var(--warm-orange) !important;
            font-weight: 700;
            text-decoration: none;
        }}

        .timeline {{
            margin-top: 0.6rem;
            padding: 1.15rem 1.2rem;
            border-radius: 18px;
            background: #FFFFFF;
            border: 1px solid var(--line);
            box-shadow: 0 10px 28px rgba(84, 59, 37, 0.06);
        }}

        .timeline-step {{
            margin: 0;
            color: var(--muted);
            line-height: 1.8;
            font-size: 0.96rem;
        }}

        .timeline-now {{
            margin: 0;
            color: var(--text);
            line-height: 1.8;
            font-size: 0.98rem;
            font-weight: 700;
        }}

        .down {{
            color: var(--warm-orange);
            font-size: 1.2rem;
            font-weight: 800;
            margin: 0.35rem 0;
        }}

        div[data-testid="stVerticalBlockBorderWrapper"] {{
            border-color: var(--line);
            border-radius: 18px;
            background: rgba(255, 255, 255, 0.78);
            box-shadow: 0 10px 28px rgba(84, 59, 37, 0.06);
        }}

        @media (max-width: 640px) {{
            .block-container {{
                padding-left: 1.1rem;
                padding-right: 1.1rem;
            }}

            .name {{
                font-size: 1.85rem;
            }}

            .avatar {{
                width: 96px;
                height: 96px;
            }}
        }}
    </style>
    """,
    unsafe_allow_html=True,
)


def badges(items: list[str]) -> None:
    html = '<div class="badge-wrap">'
    html += "".join(f'<span class="badge">{item}</span>' for item in items)
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)


def project_card(
    title: str,
    intro: str,
    architecture: str,
    tech_stack: str,
    github: str,
    highlight: str | None = None,
) -> None:
    with st.container(border=True):
        st.markdown(f'<p class="project-title">{title}</p>', unsafe_allow_html=True)
        st.markdown(
            f"""
            <p class="project-line"><strong>简介：</strong>{intro}</p>
            <p class="project-line"><strong>架构：</strong>{architecture}</p>
            <p class="project-line"><strong>技术栈：</strong>{tech_stack}</p>
            """,
            unsafe_allow_html=True,
        )
        if highlight:
            st.markdown(
                f'<p class="project-line"><strong>亮点：</strong>{highlight}</p>',
                unsafe_allow_html=True,
            )
        st.markdown(
            f'<a class="project-link" href="{github}">GitHub：#</a>',
            unsafe_allow_html=True,
        )


st.markdown(
    """
    <section class="hero">
        <div class="avatar">lk</div>
        <h1 class="name">lk</h1>
        <p class="title">AI 应用工程师 <span style="font-weight: 500;">（学习中）</span></p>
        <p class="intro">Python 自学者，专注 AI 应用开发，目前正在构建作品集</p>
    </section>
    """,
    unsafe_allow_html=True,
)


st.markdown('<h2 class="section-title">技术栈</h2>', unsafe_allow_html=True)

st.markdown('<p class="group-title">编程语言与框架</p>', unsafe_allow_html=True)
badges(["Python（中级）", "FastAPI", "Streamlit", "Pydantic"])

st.markdown('<p class="group-title">AI / LLM</p>', unsafe_allow_html=True)
badges(["Anthropic SDK / Claude API", "RAG（检索增强生成）", "向量数据库（chromadb）"])

st.markdown('<p class="group-title">核心概念</p>', unsafe_allow_html=True)
badges(["HTTP / REST API", "流式响应（StreamingResponse）", "生成器 / yield"])

st.markdown('<p class="group-title">工程工具</p>', unsafe_allow_html=True)
badges(["Git / GitHub（基础）"])


st.markdown('<h2 class="section-title">项目展示</h2>', unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="medium")

with col1:
    project_card(
        title="文档问答系统",
        intro="基于 RAG 的 PDF 文档问答系统，用户上传 PDF 后可对文档内容自由提问",
        architecture="Streamlit 前端 + FastAPI 后端 + chromadb 向量数据库",
        tech_stack="Python, FastAPI, Streamlit, chromadb, Anthropic Claude, RAG",
        github="#",
    )

with col2:
    project_card(
        title="AI 写作助手",
        intro="基于 Claude API 的多场景中文写作工具，支持 5 种场景模板（朋友圈、邮件、小红书等）和打字机式流式输出",
        architecture="Streamlit 前端 + FastAPI 后端，前后端流式协作",
        tech_stack="Python, FastAPI, Streamlit, Pydantic, Anthropic SDK",
        highlight="通过生成器 yield + StreamingResponse + iter_content 实现端到端的流式管道",
        github="#",
    )


st.markdown('<h2 class="section-title">学习路径</h2>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="timeline">
        <p class="timeline-step"><strong>2026 年初：</strong>开始 Python 自学（从 0 基础起步）</p>
        <p class="down">↓</p>
        <p class="timeline-step"><strong>学习路径：</strong></p>
        <p class="timeline-step">
            Python 基础 → 函数/装饰器/生成器 → API 调用 →
            HTTP/JSON → FastAPI → Streamlit → 流式输出 →
            RAG → 向量数据库 → Agent / Function Calling（学习中）
        </p>
        <p class="down">↓</p>
        <p class="timeline-now">当前阶段：作品集 + 求职准备</p>
    </div>
    """,
    unsafe_allow_html=True,
)
