"""Streamlit Web应用"""
import streamlit as st
import time
from datetime import datetime
import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from research_report_generator.engine import ResearchReportEngine
from research_report_generator.data_models import TaskStatus

# 页面配置
st.set_page_config(
    page_title="智能研报生成器",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 自定义样式
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1a1a2e;
        text-align: center;
        padding: 20px 0;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #666;
        text-align: center;
        margin-bottom: 30px;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .status-pending { color: #ffa500; }
    .status-running { color: #4361ee; }
    .status-done { color: #2ecc71; }
    .status-error { color: #e74c3c; }
    .report-section {
        background-color: #f8f9fa;
        padding: 20px;
        border-radius: 8px;
        margin: 10px 0;
    }
    .evidence-card {
        border-left: 4px solid #4361ee;
        padding: 10px 15px;
        margin: 10px 0;
        background-color: #f1f3f5;
        border-radius: 0 8px 8px 0;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def get_engine():
    """获取或创建引擎实例"""
    return ResearchReportEngine()


def main():
    # 初始化引擎
    engine = get_engine()
    
    # 标题
    st.markdown('<h1 class="main-header">📊 智能研报生成器</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">多Agent协作 · 多源数据 · 智能推理</p>', unsafe_allow_html=True)
    
    # 侧边栏 - 任务管理
    with st.sidebar:
        st.header("📋 任务管理")
        
        # 创建新任务
        with st.expander("➕ 创建新任务", expanded=True):
            topic = st.text_input(
                "研究主题",
                placeholder="例如：新能源汽车行业2025年展望",
                help="输入您要研究的行业或主题"
            )
            industry = st.selectbox(
                "行业",
                ["", "新能源汽车", "锂电池", "光伏", "人工智能", "医疗器械", "消费电子"],
                help="选择所属行业"
            )
            description = st.text_area(
                "补充描述（可选）",
                placeholder="补充您想重点关注的方向..."
            )
            
            start_btn = st.button("🚀 开始生成", type="primary", use_container_width=True)
    
    # 主内容区
    col1, col2, col3, col4 = st.columns(4)
    
    # 状态指标
    tasks = engine.hub.get_all_tasks()
    total_tasks = len(tasks)
    completed_tasks = len([t for t in tasks if t.status == TaskStatus.COMPLETED])
    in_progress = len([t for t in tasks if t.status == TaskStatus.IN_PROGRESS])
    
    with col1:
        st.metric("总任务数", total_tasks)
    with col2:
        st.metric("已完成", completed_tasks)
    with col3:
        st.metric("进行中", in_progress)
    with col4:
        st.metric("Agent数量", 7)
    
    st.divider()
    
    # 任务执行区
    if 'current_task_id' not in st.session_state:
        st.session_state.current_task_id = None
        st.session_state.progress = 0
    
    if start_btn and topic:
        with st.spinner("正在创建任务..."):
            task_id = engine.create_task(topic, description, industry)
            st.session_state.current_task_id = task_id
            
            # 创建进度条
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # 执行任务
            try:
                # Phase 1: 数据收集
                for i in range(10):
                    time.sleep(0.3)
                    progress_bar.progress(i + 1)
                    status_text.text(f"📥 阶段1/3: 数据收集... {i*10}%")
                
                task = engine.hub.get_task(task_id)
                collectors = set()
                for subtask in task.sub_tasks:
                    if subtask.assigned_to:
                        for c in subtask.assigned_to.split(","):
                            collectors.add(c.strip())
                
                collected = engine.collector.collect_all(task_id, task.industry, list(collectors))
                total_evidence = sum(len(v) for v in collected.values())
                
                for subtask in task.sub_tasks:
                    engine.hub.update_subtask(task_id, subtask.id, TaskStatus.COMPLETED)
                
                # Phase 2: 推理分析
                for i in range(10, 80):
                    time.sleep(0.2)
                    progress_bar.progress(i)
                    status_text.text(f"🧠 阶段2/3: 推理分析... {i}%")
                
                reasoning_result = engine.reasoner.reason(task_id, task.topic, task.industry)
                
                # Phase 3: 报告生成
                for i in range(80, 100):
                    time.sleep(0.15)
                    progress_bar.progress(i)
                    status_text.text(f"📝 阶段3/3: 报告生成... {i}%")
                
                report = engine.report_writer.generate_report(task_id)
                
                progress_bar.progress(100)
                status_text.text("✅ 报告生成完成！")
                
                st.session_state.report = report
                st.session_state.task_id = task_id
                st.session_state.evidence_count = total_evidence
                st.session_state.reasoning_result = reasoning_result
                
                st.rerun()
                
            except Exception as e:
                st.error(f"任务执行失败: {str(e)}")
    
    # 显示报告
    if hasattr(st.session_state, 'report') and st.session_state.report:
        report = st.session_state.report
        
        st.success("🎉 研报生成完成！")
        
        # 报告预览
        with st.expander("📄 执行摘要", expanded=True):
            st.markdown(report.executive_summary)
        
        # 下载选项
        col1, col2 = st.columns(2)
        
        with col1:
            markdown_content = engine.report_writer.export_markdown(report)
            st.download_button(
                "📥 下载Markdown",
                markdown_content,
                file_name=f"研报_{datetime.now().strftime('%Y%m%d')}.md",
                mime="text/markdown",
                use_container_width=True
            )
        
        with col2:
            html_content = f"<html><body><pre>{markdown_content}</pre></body></html>"
            st.download_button(
                "🌐 下载HTML",
                html_content,
                file_name=f"研报_{datetime.now().strftime('%Y%m%d')}.html",
                mime="text/html",
                use_container_width=True
            )
        
        st.divider()
        
        # 详细章节
        st.header("📑 报告内容")
        
        for i, section in enumerate(report.sections):
            with st.expander(f"{section.title}", expanded=(i < 2)):
                st.markdown(section.content)
        
        # 推理溯源
        if report.reasoning_trees:
            st.divider()
            st.header("🔍 推理溯源")
            
            for i, tree in enumerate(report.reasoning_trees):
                with st.expander(f"推理链 {i+1}", expanded=False):
                    st.json(tree)
        
        # 证据统计
        st.divider()
        st.header("📊 数据统计")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            evidence_count = st.session_state.get('evidence_count', 0)
            st.metric("收集证据", f"{evidence_count}条")
        
        with col2:
            reasoning_count = len(report.reasoning_trees)
            st.metric("推理链条", reasoning_count)
        
        with col3:
            source_count = len(report.sources)
            st.metric("引用来源", source_count)
    
    # 任务列表
    if tasks and not hasattr(st.session_state, 'report'):
        st.divider()
        st.header("📋 历史任务")
        
        for task in reversed(tasks[-5:]):  # 显示最近5个
            with st.container():
                col1, col2, col3 = st.columns([3, 1, 1])
                
                with col1:
                    st.write(f"**{task.topic}**")
                    st.caption(f"创建于: {task.created_at[:10]}")
                
                with col2:
                    status_color = {
                        TaskStatus.PENDING: "⚪",
                        TaskStatus.IN_PROGRESS: "🔵",
                        TaskStatus.COMPLETED: "🟢",
                        TaskStatus.FAILED: "🔴"
                    }
                    st.write(f"{status_color.get(task.status, '')} {task.status.value}")
                
                with col3:
                    if task.status == TaskStatus.COMPLETED:
                        if st.button("查看", key=f"view_{task.id}"):
                            report = engine.report_writer.generate_report(task.id)
                            st.session_state.report = report
                            st.session_state.task_id = task.id
                            st.rerun()
                
                st.divider()


if __name__ == "__main__":
    main()
