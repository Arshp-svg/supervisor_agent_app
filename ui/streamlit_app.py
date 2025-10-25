import streamlit as st
import sys
from pathlib import Path
from datetime import datetime

# Add the project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from langchain_core.messages import HumanMessage
from core import graph


# Page configuration
st.set_page_config(
    page_title="Multi-Agent Supervisor System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .agent-card {
        background: #f8f9fa;
        border-left: 4px solid #007bff;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 5px;
    }
    .status-running {
        color: #ffc107;
    }
    .status-completed {
        color: #28a745;
    }
    .status-pending {
        color: #6c757d;
    }
</style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Initialize session state variables"""
    if 'task_history' not in st.session_state:
        st.session_state.task_history = []
    if 'current_task' not in st.session_state:
        st.session_state.current_task = None
    if 'is_running' not in st.session_state:
        st.session_state.is_running = False


def display_agent_status(agent_name, status, message=""):
    """Display agent status card"""
    status_class = f"status-{status}"
    status_emoji = {
        "pending": "⏳",
        "running": "🔄",
        "completed": "✅"
    }
    
    st.markdown(f"""
    <div class="agent-card">
        <h4>{status_emoji.get(status, '❓')} {agent_name}</h4>
        <p class="{status_class}">Status: {status.title()}</p>
        {f'<p>{message[:200]}...</p>' if message else ''}
    </div>
    """, unsafe_allow_html=True)


def run_task_with_ui(task):
    """Run task and update UI in real-time"""
    
    # Create placeholders for real-time updates
    status_container = st.container()
    progress_bar = st.progress(0)
    
    with status_container:
        st.subheader("🔄 Processing Task...")
        
        # Agent status placeholders
        supervisor_placeholder = st.empty()
        researcher_placeholder = st.empty()
        analyst_placeholder = st.empty()
        writer_placeholder = st.empty()
        
        # Initialize all agents as pending
        with supervisor_placeholder.container():
            display_agent_status("Supervisor", "running", "Coordinating the team...")
        with researcher_placeholder.container():
            display_agent_status("Researcher", "pending")
        with analyst_placeholder.container():
            display_agent_status("Analyst", "pending")
        with writer_placeholder.container():
            display_agent_status("Writer", "pending")
    
    try:
        # Run the task
        result = graph.invoke({
            "messages": [HumanMessage(content=task)]
        })
        
        # Update progress
        progress_bar.progress(1.0)
        
        # Update final status
        with supervisor_placeholder.container():
            display_agent_status("Supervisor", "completed", "Task coordination complete!")
        with researcher_placeholder.container():
            display_agent_status("Researcher", "completed", "Research data gathered successfully")
        with analyst_placeholder.container():
            display_agent_status("Analyst", "completed", "Analysis completed")
        with writer_placeholder.container():
            display_agent_status("Writer", "completed", "Final report generated")
        
        return result
        
    except Exception as e:
        st.error(f"❌ Error occurred: {str(e)}")
        return None


def main():
    """Main Streamlit application"""
    
    initialize_session_state()
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🤖 Multi-Agent Supervisor System</h1>
        <p>Powered by LangGraph & Groq</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("📋 Control Panel")
        
        # Example tasks
        st.subheader("💡 Example Tasks")
        example_tasks = [
            "What are the benefits and risks of AI in healthcare?",
            "Analyze the current state of renewable energy adoption",
            "Research the impact of remote work on productivity",
            "Investigate the latest trends in cybersecurity",
            "Compare different cloud computing platforms"
        ]
        
        selected_example = st.selectbox(
            "Choose an example task:",
            ["Custom Task"] + example_tasks
        )
        
        # Task history
        if st.session_state.task_history:
            st.subheader("📚 Recent Tasks")
            for i, task_info in enumerate(reversed(st.session_state.task_history[-5:])):
                with st.expander(f"Task {len(st.session_state.task_history) - i}"):
                    st.write(f"**Task:** {task_info['task'][:100]}...")
                    st.write(f"**Status:** {'✅ Completed' if task_info['completed'] else '❌ Failed'}")
                    st.write(f"**Time:** {task_info['timestamp']}")
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("🎯 Task Input")
        
        # Task input
        if selected_example != "Custom Task":
            task_input = st.text_area(
                "Enter your task:",
                value=selected_example,
                height=100,
                help="Describe what you want the multi-agent system to research and analyze"
            )
        else:
            task_input = st.text_area(
                "Enter your task:",
                height=100,
                placeholder="e.g., Analyze the impact of artificial intelligence on job markets",
                help="Describe what you want the multi-agent system to research and analyze"
            )
        
        # Action buttons
        col_btn1, col_btn2, col_btn3 = st.columns([2, 1, 1])
        
        with col_btn1:
            run_button = st.button(
                "🚀 Run Analysis",
                type="primary",
                disabled=st.session_state.is_running or not task_input.strip(),
                use_container_width=True
            )
        
        with col_btn2:
            clear_button = st.button("🗑️ Clear", use_container_width=True)
        
        with col_btn3:
            if st.button("📊 Stats", use_container_width=True):
                st.balloons()
    
    with col2:
        st.header("ℹ️ System Info")
        st.info("""
        **How it works:**
        
        1. **Supervisor** coordinates the workflow
        2. **Researcher** gathers information
        3. **Analyst** provides insights
        4. **Writer** creates final report
        
        Each agent uses Groq LLM for processing.
        """)
        
        # System metrics
        if st.session_state.task_history:
            total_tasks = len(st.session_state.task_history)
            completed_tasks = sum(1 for task in st.session_state.task_history if task['completed'])
            
            st.metric("Total Tasks", total_tasks)
            st.metric("Success Rate", f"{(completed_tasks/total_tasks*100):.1f}%")
    
    # Handle button clicks
    if clear_button:
        st.rerun()
    
    if run_button and task_input.strip():
        st.session_state.is_running = True
        st.session_state.current_task = task_input.strip()
        
        # Run the task
        with st.spinner("Processing task..."):
            result = run_task_with_ui(task_input.strip())
        
        if result:
            # Add to history
            st.session_state.task_history.append({
                'task': task_input.strip(),
                'completed': result.get('task_completed', False),
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'result': result
            })
            
            # Display results
            st.success("✅ Task completed successfully!")
            
            # Show final report
            if result.get('final_report'):
                st.header("📄 Final Report")
                st.markdown(result['final_report'])
                
                # Download button
                st.download_button(
                    label="📥 Download Report",
                    data=result['final_report'],
                    file_name=f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    mime="text/plain"
                )
            
            # Show detailed results in expander
            with st.expander("🔍 View Detailed Results"):
                st.json({
                    'task_completed': result.get('task_completed', False),
                    'research_data_length': len(result.get('research_data', '')),
                    'analysis_data_length': len(result.get('analysis_data', '')),
                    'final_report_length': len(result.get('final_report', '')),
                    'messages_count': len(result.get('messages', []))
                })
        
        st.session_state.is_running = False
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #6c757d;'>
        <p>🤖 Multi-Agent Supervisor System | Built with Streamlit, LangGraph & Groq</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()