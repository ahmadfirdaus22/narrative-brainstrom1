"""
Streamlit Web Interface for Narrative Engine

This application provides a user-friendly web interface for the brain-inspired
multi-agent content generation system with dynamic configuration editing.
"""

import streamlit as st
import json
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, List
import plotly.graph_objects as go
import pandas as pd
from dotenv import load_dotenv

from narrative_engine import NarrativeEngine
from single_prompt_baseline import SinglePromptBaseline

# Load environment variables from .env file
load_dotenv()


# Page configuration
st.set_page_config(
    page_title="Narrative Engine - Brain-Inspired Content Generation",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


def load_default_configs():
    """Load default configurations from files."""
    with open('config/character_config.json', 'r', encoding='utf-8') as f:
        character_config = json.load(f)
    
    with open('config/llm_config.json', 'r', encoding='utf-8') as f:
        llm_config = json.load(f)
    
    # Load all agent prompts
    prompts_dir = Path('prompts/agents')
    agent_prompts = {
        'agent_a': (prompts_dir / 'parietal_processor.txt').read_text(encoding='utf-8'),
        'agent_b': (prompts_dir / 'prefrontal_logic.txt').read_text(encoding='utf-8'),
        'agent_c': (prompts_dir / 'cerebral_writer.txt').read_text(encoding='utf-8'),
        'agent_d': (prompts_dir / 'limbic_editor.txt').read_text(encoding='utf-8'),
        'agent_e': (prompts_dir / 'audience_simulator.txt').read_text(encoding='utf-8'),
    }
    
    return character_config, llm_config, agent_prompts


def init_session_state():
    """Initialize session state with default configurations."""
    if 'initialized' not in st.session_state:
        character_config, llm_config, agent_prompts = load_default_configs()
        
        st.session_state.character_config = character_config
        st.session_state.llm_config = llm_config
        st.session_state.agent_prompts = agent_prompts
        st.session_state.results_history = []
        st.session_state.initialized = True


def reset_to_defaults():
    """Reset all configurations to default values."""
    character_config, llm_config, agent_prompts = load_default_configs()
    st.session_state.character_config = character_config
    st.session_state.llm_config = llm_config
    st.session_state.agent_prompts = agent_prompts
    st.success("✅ All configurations reset to defaults!")


def get_agent_description(agent_name: str) -> str:
    """Get human-readable description for each agent."""
    descriptions = {
        "agent_a": "Parietal Lobe - Input Processor (Fast filtering)",
        "agent_b": "Prefrontal Cortex - Logic Core (Strategic reasoning)",
        "agent_c": "Cerebral Cortex - Content Writer (Creative writing)",
        "agent_d": "Limbic System - Emotional Editor (Quality control)",
        "agent_e": "Audience Simulator - Engagement Evaluator (User perspective)"
    }
    return descriptions.get(agent_name, agent_name)


def page_home():
    """Home dashboard page."""
    st.title("🧠 Narrative Engine")
    st.subheader("Brain-Inspired Multi-Agent Content Generation System")
    
    st.markdown("""
    ### Welcome!
    
    This system uses a **brain-inspired architecture** with 5 specialized AI agents that work together
    to create engaging content, mimicking how different regions of the human brain collaborate.
    
    #### The 5-Agent Brain
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **🔍 Agent A - Parietal Lobe**  
        Filters information and extracts key points
        
        **🎯 Agent B - Prefrontal Cortex**  
        Strategic reasoning and angle selection
        
        **✍️ Agent C - Cerebral Cortex**  
        Content creation with character voice
        """)
    
    with col2:
        st.markdown("""
        **💭 Agent D - Limbic System**  
        Emotional calibration and quality control
        
        **👥 Agent E - Audience Simulator**  
        Evaluates engagement from user perspective
        """)
    
    st.markdown("---")
    
    # Quick stats
    if st.session_state.results_history:
        st.subheader("📊 Session Statistics")
        
        total_runs = len(st.session_state.results_history)
        pipeline_runs = sum(1 for r in st.session_state.results_history if 'score' in r)
        baseline_runs = total_runs - pipeline_runs
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Generations", total_runs)
        col2.metric("Pipeline Runs", pipeline_runs)
        col3.metric("Baseline Runs", baseline_runs)
        
        if pipeline_runs > 0:
            avg_score = sum(r.get('score', 0) for r in st.session_state.results_history if 'score' in r) / pipeline_runs
            col1.metric("Avg Quality Score", f"{avg_score:.1f}/10")
    
    st.markdown("---")
    
    st.markdown("""
    ### 🚀 Quick Start Guide
    
    1. **⚙️ Configuration** - Customize character persona, tone, and system prompts
    2. **🚀 Generate Content** - Input your content and generate with Pipeline or Baseline
    3. **📊 Comparison** - Run side-by-side comparison to evaluate performance
    4. **📈 Results History** - View and download previous generations
    
    **Current Character:** `{}`
    """.format(st.session_state.character_config['character_name']))
    
    st.info("💡 All configurations are stored in your browser session and won't persist after closing.")


def page_configuration():
    """Configuration editor page."""
    st.title("⚙️ Configuration")
    
    tab1, tab2, tab3 = st.tabs(["Character Config", "LLM Config", "Agent Prompts"])
    
    # Tab 1: Character Configuration
    with tab1:
        st.subheader("Character Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.session_state.character_config['character_name'] = st.text_input(
                "Character Name",
                value=st.session_state.character_config['character_name'],
                help="The name of your content creator character"
            )
            
            st.session_state.character_config['persona'] = st.text_area(
                "Persona",
                value=st.session_state.character_config['persona'],
                height=200,
                help="Character's background, personality, and traits"
            )
        
        with col2:
            st.session_state.character_config['tone_of_voice'] = st.text_area(
                "Tone of Voice",
                value=st.session_state.character_config['tone_of_voice'],
                height=200,
                help="How the character communicates and writing style"
            )
            
            st.session_state.character_config['internal_goal'] = st.text_area(
                "Internal Goal",
                value=st.session_state.character_config['internal_goal'],
                height=200,
                help="Character's driving purpose and motivation"
            )
    
    # Tab 2: LLM Configuration
    with tab2:
        st.subheader("LLM Configuration per Agent")
        st.caption("Configure which AI model each agent uses. Different models for different tasks optimize cost and quality.")
        
        for agent_name in ["agent_a", "agent_b", "agent_c", "agent_d", "agent_e"]:
            with st.expander(f"**{get_agent_description(agent_name)}**", expanded=False):
                config = st.session_state.llm_config[agent_name]
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    config['provider'] = st.selectbox(
                        "Provider",
                        ["openrouter", "openai"],
                        index=["openrouter", "openai"].index(config['provider']) if config['provider'] in ["openrouter", "openai"] else 0,
                        key=f"{agent_name}_provider",
                        help="OpenRouter provides unified access to all models"
                    )
                
                with col2:
                    # Show model suggestions based on provider
                    if config['provider'] == 'openrouter':
                        help_text = "OpenRouter models: openai/gpt-4o, anthropic/claude-3.5-sonnet, google/gemini-pro-1.5, etc."
                    else:
                        help_text = "OpenAI models: gpt-4o, gpt-4o-mini, gpt-4-turbo"
                    
                    config['model'] = st.text_input(
                        "Model",
                        value=config['model'],
                        key=f"{agent_name}_model",
                        help=help_text
                    )
                
                with col3:
                    config['temperature'] = st.slider(
                        "Temperature",
                        0.0, 1.0, float(config.get('temperature', 0.7)),
                        0.1,
                        key=f"{agent_name}_temp",
                        help="Higher = more creative, Lower = more deterministic"
                    )
                
                config['description'] = st.text_input(
                    "Description",
                    value=config.get('description', ''),
                    key=f"{agent_name}_desc"
                )
    
    # Tab 3: Agent Prompts
    with tab3:
        st.subheader("Agent System Prompts")
        st.caption("Edit the system prompts that guide each agent's behavior. These are the instructions each AI agent follows.")
        
        agent_tabs = st.tabs([
            "Agent A (Parietal)",
            "Agent B (Prefrontal)",
            "Agent C (Cerebral)",
            "Agent D (Limbic)",
            "Agent E (Audience)"
        ])
        
        agent_keys = ['agent_a', 'agent_b', 'agent_c', 'agent_d', 'agent_e']
        agent_names = [
            "Parietal Lobe - Input Processor",
            "Prefrontal Cortex - Logic Core",
            "Cerebral Cortex - Content Writer",
            "Limbic System - Emotional Editor",
            "Audience Simulator - Engagement Evaluator"
        ]
        
        for i, (tab, agent_key, agent_name) in enumerate(zip(agent_tabs, agent_keys, agent_names)):
            with tab:
                st.session_state.agent_prompts[agent_key] = st.text_area(
                    agent_name,
                    value=st.session_state.agent_prompts[agent_key],
                    height=400,
                    key=f"prompt_{agent_key}"
                )
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        if st.button("🔄 Reset to Defaults", use_container_width=True):
            reset_to_defaults()
            st.rerun()
    
    with col2:
        if st.button("💾 Save as JSON", use_container_width=True):
            # Create downloadable JSON
            export_data = {
                "character_config": st.session_state.character_config,
                "llm_config": st.session_state.llm_config,
                "agent_prompts": st.session_state.agent_prompts
            }
            st.download_button(
                "📥 Download Config",
                data=json.dumps(export_data, indent=2, ensure_ascii=False),
                file_name=f"narrative_config_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json"
            )


def display_result(result: Dict[str, Any], show_agent_outputs: bool = True):
    """Display generation result with formatting."""
    if 'error' in result:
        st.error(f"❌ Error: {result['error']}")
        return
    
    # Show agent outputs if available (pipeline)
    if show_agent_outputs and 'pipeline_outputs' in result:
        with st.expander("🔍 View Agent Outputs", expanded=False):
            agent_outputs = result['pipeline_outputs']
            
            tabs = st.tabs(["Agent A", "Agent B", "Agent C", "Agent D", "Agent E"])
            
            with tabs[0]:
                st.markdown("**Agent A - Filtered Points**")
                st.text(agent_outputs.get('agent_a_filtered_points', 'N/A'))
            
            with tabs[1]:
                st.markdown("**Agent B - Logic & Angle**")
                st.text(agent_outputs.get('agent_b_logic_angle', 'N/A'))
            
            with tabs[2]:
                st.markdown("**Agent C - Draft Content**")
                st.markdown(agent_outputs.get('agent_c_draft', 'N/A'))
            
            with tabs[3]:
                st.markdown("**Agent D - Final Draft**")
                st.markdown(agent_outputs.get('agent_d_final', 'N/A'))
            
            with tabs[4]:
                st.markdown("**Agent E - Evaluation**")
                st.text(agent_outputs.get('agent_e_evaluation', 'N/A'))
    
    # Final content
    st.markdown("### 📝 Final Content")
    st.markdown("---")
    st.markdown(result.get('final_content', 'N/A'))
    st.markdown("---")
    
    # Metadata
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("⏱️ Duration", f"{result.get('duration_seconds', 0):.2f}s")
    
    if 'score' in result:
        col2.metric("📊 Quality Score", f"{result['score']}/10")
        col3.metric("🔄 Retries", result.get('retries', 0))
        col4.metric("✅ Approved", "Yes" if result.get('approved', False) else "No")
    
    # Download button
    st.download_button(
        "📥 Download Result (JSON)",
        data=json.dumps(result, indent=2, ensure_ascii=False),
        file_name=f"result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
        mime="application/json"
    )


def page_generate():
    """Content generation page."""
    st.title("🚀 Generate Content")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Input")
        raw_input = st.text_area(
            "Raw content to process",
            height=300,
            placeholder="Paste article, news, social media post, or any content here...",
            help="Provide the raw content you want to transform into engaging content"
        )
        
        topic = st.text_input(
            "Topic Context",
            value="technology and AI",
            help="Topic context for better content filtering and angle selection"
        )
    
    with col2:
        st.subheader("Settings")
        
        approach = st.radio(
            "Generation Approach",
            ["Pipeline (Multi-Agent)", "Baseline (Single Prompt)"],
            help="Pipeline uses 5 specialized agents. Baseline uses one comprehensive prompt."
        )
        
        if approach == "Pipeline (Multi-Agent)":
            max_retries = st.number_input(
                "Max Retries",
                min_value=0,
                max_value=5,
                value=2,
                help="Maximum retry attempts if quality score is below threshold"
            )
            min_score = st.slider(
                "Minimum Score",
                min_value=1,
                max_value=10,
                value=6,
                help="Minimum quality score to approve content (1-10)"
            )
        
        st.markdown("---")
        
        generate_button = st.button("✨ Generate Content", type="primary", use_container_width=True)
    
    if generate_button:
        if not raw_input.strip():
            st.error("⚠️ Please provide input content to process")
        else:
            with st.spinner(f"Generating content using {approach}..."):
                try:
                    if approach == "Pipeline (Multi-Agent)":
                        engine = NarrativeEngine(
                            character_config=st.session_state.character_config,
                            llm_config=st.session_state.llm_config,
                            agent_prompts=st.session_state.agent_prompts
                        )
                        result = engine.process_pipeline(
                            raw_input=raw_input,
                            topic=topic,
                            max_retries=max_retries,
                            min_score=min_score
                        )
                    else:
                        baseline = SinglePromptBaseline(
                            character_config=st.session_state.character_config,
                            llm_config=st.session_state.llm_config
                        )
                        result = baseline.generate(raw_input=raw_input, topic=topic)
                    
                    # Store in history
                    st.session_state.results_history.append(result)
                    st.session_state.last_result = result
                    
                    st.success(f"✅ Content generated successfully in {result['duration_seconds']:.2f}s!")
                    
                except Exception as e:
                    st.error(f"❌ Error during generation: {str(e)}")
                    import traceback
                    st.code(traceback.format_exc())
    
    # Display last result
    if 'last_result' in st.session_state:
        st.markdown("---")
        display_result(st.session_state.last_result)


def page_comparison():
    """Comparison mode page."""
    st.title("📊 Pipeline vs Baseline Comparison")
    
    st.markdown("""
    Run both generation approaches side-by-side to compare quality, speed, and output characteristics.
    """)
    
    # Input selection
    input_source = st.radio(
        "Input Source",
        ["Sample Test Cases", "Custom Input"],
        horizontal=True
    )
    
    test_input = ""
    topic = "technology and AI"
    
    if input_source == "Sample Test Cases":
        test_files = list(Path("data/test_inputs").glob("*.txt"))
        if test_files:
            selected_file = st.selectbox(
                "Select Test Case",
                test_files,
                format_func=lambda x: x.stem.replace('_', ' ').title()
            )
            with open(selected_file, 'r', encoding='utf-8') as f:
                test_input = f.read()
            
            with st.expander("📄 View Selected Content", expanded=False):
                st.text_area("Content", test_input, height=200, disabled=True)
        else:
            st.warning("⚠️ No test cases found in data/test_inputs/")
    else:
        test_input = st.text_area(
            "Custom Input",
            height=200,
            placeholder="Enter your custom content here..."
        )
        topic = st.text_input("Topic Context", value="technology and AI")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Pipeline Settings")
        max_retries = st.number_input("Max Retries", 0, 5, 2, key="comp_retries")
        min_score = st.slider("Min Score", 1, 10, 6, key="comp_score")
    
    with col2:
        st.markdown("### ")
        st.info("Baseline uses default settings with single comprehensive prompt")
    
    if st.button("🚀 Run Comparison", type="primary", use_container_width=True):
        if not test_input.strip():
            st.error("⚠️ Please provide input content")
        else:
            col1, col2 = st.columns(2)
            
            # Run Pipeline
            with col1:
                st.subheader("🔵 Pipeline Approach")
                with st.spinner("Running pipeline..."):
                    try:
                        engine = NarrativeEngine(
                            character_config=st.session_state.character_config,
                            llm_config=st.session_state.llm_config,
                            agent_prompts=st.session_state.agent_prompts
                        )
                        pipeline_result = engine.process_pipeline(
                            raw_input=test_input,
                            topic=topic,
                            max_retries=max_retries,
                            min_score=min_score
                        )
                        st.session_state.results_history.append(pipeline_result)
                        display_result(pipeline_result, show_agent_outputs=False)
                    except Exception as e:
                        st.error(f"❌ Pipeline Error: {str(e)}")
            
            # Run Baseline
            with col2:
                st.subheader("🟡 Baseline Approach")
                with st.spinner("Running baseline..."):
                    try:
                        baseline = SinglePromptBaseline(
                            character_config=st.session_state.character_config,
                            llm_config=st.session_state.llm_config
                        )
                        baseline_result = baseline.generate(raw_input=test_input, topic=topic)
                        st.session_state.results_history.append(baseline_result)
                        display_result(baseline_result, show_agent_outputs=False)
                    except Exception as e:
                        st.error(f"❌ Baseline Error: {str(e)}")
            
            # Comparison metrics
            if 'pipeline_result' in locals() and 'baseline_result' in locals():
                st.markdown("---")
                st.subheader("📈 Comparison Metrics")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    # Duration comparison
                    fig = go.Figure(data=[
                        go.Bar(
                            name='Duration (seconds)',
                            x=['Pipeline', 'Baseline'],
                            y=[pipeline_result['duration_seconds'], baseline_result['duration_seconds']],
                            marker_color=['#3B82F6', '#F59E0B']
                        )
                    ])
                    fig.update_layout(
                        title="Execution Time",
                        yaxis_title="Seconds",
                        showlegend=False,
                        height=300
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    # Quality score (if available)
                    if 'score' in pipeline_result:
                        fig2 = go.Figure(data=[
                            go.Bar(
                                name='Quality Score',
                                x=['Pipeline'],
                                y=[pipeline_result['score']],
                                marker_color='#3B82F6'
                            )
                        ])
                        fig2.update_layout(
                            title="Quality Score (Pipeline)",
                            yaxis_title="Score (1-10)",
                            yaxis_range=[0, 10],
                            showlegend=False,
                            height=300
                        )
                        st.plotly_chart(fig2, use_container_width=True)


def page_results_history():
    """Results history page."""
    st.title("📈 Results History")
    
    if not st.session_state.results_history:
        st.info("No results yet. Generate some content first!")
        return
    
    st.markdown(f"**Total Generations:** {len(st.session_state.results_history)}")
    
    # Filter options
    col1, col2, col3 = st.columns(3)
    
    with col1:
        filter_type = st.selectbox(
            "Filter by Type",
            ["All", "Pipeline", "Baseline"]
        )
    
    with col2:
        if filter_type == "Pipeline" or filter_type == "All":
            min_score_filter = st.slider("Min Score", 0, 10, 0)
        else:
            min_score_filter = 0
    
    with col3:
        sort_by = st.selectbox("Sort By", ["Newest First", "Oldest First", "Highest Score"])
    
    # Filter and sort results
    filtered_results = st.session_state.results_history.copy()
    
    if filter_type == "Pipeline":
        filtered_results = [r for r in filtered_results if 'score' in r]
    elif filter_type == "Baseline":
        filtered_results = [r for r in filtered_results if 'score' not in r]
    
    if min_score_filter > 0:
        filtered_results = [r for r in filtered_results if r.get('score', 0) >= min_score_filter]
    
    if sort_by == "Newest First":
        filtered_results.reverse()
    elif sort_by == "Highest Score":
        filtered_results.sort(key=lambda x: x.get('score', 0), reverse=True)
    
    # Display results
    for i, result in enumerate(filtered_results):
        result_type = "Pipeline" if 'score' in result else "Baseline"
        icon = "🔵" if result_type == "Pipeline" else "🟡"
        
        with st.expander(
            f"{icon} Result #{len(st.session_state.results_history) - i} - {result_type} "
            f"({result.get('timestamp', 'Unknown time')[:19]})",
            expanded=False
        ):
            display_result(result, show_agent_outputs=True)
    
    # Clear history button
    st.markdown("---")
    if st.button("🗑️ Clear History", type="secondary"):
        st.session_state.results_history = []
        if 'last_result' in st.session_state:
            del st.session_state.last_result
        st.rerun()


def main():
    """Main application entry point."""
    # Initialize session state
    init_session_state()
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.radio(
        "Choose a page",
        ["🏠 Home", "⚙️ Configuration", "🚀 Generate Content", "📊 Comparison", "📈 Results History"],
        label_visibility="collapsed"
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown(f"""
    **Current Character:**  
    `{st.session_state.character_config['character_name']}`
    
    **Session Stats:**  
    Generations: {len(st.session_state.results_history)}
    """)
    
    # Route to appropriate page
    if page == "🏠 Home":
        page_home()
    elif page == "⚙️ Configuration":
        page_configuration()
    elif page == "🚀 Generate Content":
        page_generate()
    elif page == "📊 Comparison":
        page_comparison()
    elif page == "📈 Results History":
        page_results_history()


if __name__ == "__main__":
    main()
