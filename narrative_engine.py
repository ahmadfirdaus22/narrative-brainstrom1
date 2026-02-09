"""
Narrative Engine - Brain-Inspired Multi-Agent Content Generation System

This module implements the main pipeline orchestration that connects
all agents (Parietal, Prefrontal, Cerebral, Limbic, Audience Simulator)
to generate engaging content.
"""

import json
import os
from datetime import datetime
from typing import Dict, Any, Optional
from pathlib import Path
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

# Load environment variables from .env file
load_dotenv()


class NarrativeEngine:
    """
    Main orchestrator for the brain-inspired narrative generation pipeline.
    Coordinates the flow of information through 5 specialized agents.
    """
    
    def __init__(
        self,
        character_config: Optional[Dict[str, Any]] = None,
        llm_config: Optional[Dict[str, Any]] = None,
        agent_prompts: Optional[Dict[str, str]] = None,
        character_config_path: str = "config/character_config.json",
        llm_config_path: str = "config/llm_config.json",
        prompts_dir: str = "prompts/agents"
    ):
        """
        Initialize the Narrative Engine.
        
        Args:
            character_config: Direct character configuration dict (takes precedence over file)
            llm_config: Direct LLM configuration dict (takes precedence over file)
            agent_prompts: Direct agent prompts dict (takes precedence over files)
            character_config_path: Path to character configuration JSON (fallback)
            llm_config_path: Path to LLM configuration JSON (fallback)
            prompts_dir: Directory containing agent prompt templates (fallback)
        """
        # Load character config
        if character_config is not None:
            self.character_config = character_config
        else:
            self.character_config = self._load_json(character_config_path)
        
        # Load LLM config
        if llm_config is not None:
            self.llm_config = llm_config
        else:
            self.llm_config = self._load_json(llm_config_path)
        
        # Load prompts
        if agent_prompts is not None:
            self.prompts = agent_prompts
        else:
            self.prompts_dir = Path(prompts_dir)
            self.prompts = {
                "agent_a": self._load_prompt("parietal_processor.txt"),
                "agent_b": self._load_prompt("prefrontal_logic.txt"),
                "agent_c": self._load_prompt("cerebral_writer.txt"),
                "agent_d": self._load_prompt("limbic_editor.txt"),
                "agent_e": self._load_prompt("audience_simulator.txt"),
            }
        
        # Initialize LLM instances for each agent
        self.agents = {
            "agent_a": self._create_llm("agent_a"),
            "agent_b": self._create_llm("agent_b"),
            "agent_c": self._create_llm("agent_c"),
            "agent_d": self._create_llm("agent_d"),
            "agent_e": self._create_llm("agent_e"),
        }
        
    def _load_json(self, filepath: str) -> Dict[str, Any]:
        """Load JSON configuration file."""
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def _load_prompt(self, filename: str) -> str:
        """Load prompt template from file."""
        filepath = self.prompts_dir / filename
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    
    def _create_llm(self, agent_name: str):
        """Create LLM instance based on configuration."""
        config = self.llm_config[agent_name]
        provider = config["provider"]
        model = config["model"]
        temperature = config.get("temperature", 0.7)
        
        if provider == "openrouter":
            # OpenRouter uses OpenAI-compatible API
            openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
            if not openrouter_api_key:
                raise ValueError(
                    "OPENROUTER_API_KEY not found in environment variables. "
                    "Please set it in your .env file. Get your key from: https://openrouter.ai/keys"
                )
            
            return ChatOpenAI(
                model=model,
                temperature=temperature,
                api_key=openrouter_api_key,  # Explicitly pass the API key
                base_url="https://openrouter.ai/api/v1",
                default_headers={
                    "HTTP-Referer": "https://github.com/narrative-engine",
                    "X-Title": "Narrative Engine"
                }
            )
        elif provider == "openai":
            return ChatOpenAI(
                model=model,
                temperature=temperature,
                model_kwargs={"top_p": 0.9}
            )
        else:
            raise ValueError(f"Unsupported provider: {provider}. Use 'openrouter' or 'openai'.")
    
    def _format_prompt(self, template: str, **kwargs) -> str:
        """Format prompt template with character context and custom variables."""
        # Add character context
        context = {
            "character_name": self.character_config["character_name"],
            "persona": self.character_config["persona"],
            "tone_of_voice": self.character_config["tone_of_voice"],
            "internal_goal": self.character_config["internal_goal"],
        }
        context.update(kwargs)
        
        return template.format(**context)
    
    def run_agent_a(self, raw_input: str, topic: str = "technology and AI") -> str:
        """
        Agent A: Parietal Lobe - Input Processor
        Filters raw input and extracts key points.
        """
        print("\n🧠 Agent A (Parietal Lobe) - Processing input...")
        
        system_prompt = self._format_prompt(self.prompts["agent_a"], topic=topic)
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"RAW INPUT:\n\n{raw_input}")
        ]
        
        response = self.agents["agent_a"].invoke(messages)
        output = response.content
        
        print(f"✅ Agent A Output:\n{output[:200]}...\n")
        return output
    
    def run_agent_b(self, filtered_points: str) -> str:
        """
        Agent B: Prefrontal Cortex - Logic Core
        Analyzes points and determines strategic angle.
        """
        print("\n🎯 Agent B (Prefrontal Cortex) - Reasoning...")
        
        system_prompt = self._format_prompt(self.prompts["agent_b"])
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"POINTS FROM AGENT A:\n\n{filtered_points}")
        ]
        
        response = self.agents["agent_b"].invoke(messages)
        output = response.content
        
        print(f"✅ Agent B Output:\n{output[:200]}...\n")
        return output
    
    def run_agent_c(self, logic_angle: str) -> str:
        """
        Agent C: Cerebral Cortex - The Writer
        Creates engaging content based on logic and angle.
        """
        print("\n✍️ Agent C (Cerebral Cortex) - Writing content...")
        
        system_prompt = self._format_prompt(self.prompts["agent_c"])
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"LOGIC AND ANGLE FROM AGENT B:\n\n{logic_angle}")
        ]
        
        response = self.agents["agent_c"].invoke(messages)
        output = response.content
        
        print(f"✅ Agent C Output:\n{output[:200]}...\n")
        return output
    
    def run_agent_d(self, draft: str) -> str:
        """
        Agent D: Limbic System - Decision Maker
        Reviews and refines emotional tone of content.
        """
        print("\n💭 Agent D (Limbic System) - Emotional calibration...")
        
        system_prompt = self._format_prompt(self.prompts["agent_d"])
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"DRAFT FROM AGENT C:\n\n{draft}")
        ]
        
        response = self.agents["agent_d"].invoke(messages)
        output = response.content
        
        print(f"✅ Agent D Output:\n{output[:200]}...\n")
        return output
    
    def run_agent_e(self, final_draft: str) -> tuple[int, str]:
        """
        Agent E: Audience Simulator - Quality Gate
        Evaluates content from audience perspective.
        
        Returns:
            tuple: (score, full_evaluation)
        """
        print("\n👥 Agent E (Audience Simulator) - Evaluating...")
        
        system_prompt = self._format_prompt(self.prompts["agent_e"])
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"CONTENT TO EVALUATE:\n\n{final_draft}")
        ]
        
        response = self.agents["agent_e"].invoke(messages)
        evaluation = response.content
        
        # Extract score from evaluation
        score = self._extract_score(evaluation)
        
        print(f"✅ Agent E Score: {score}/10\n")
        return score, evaluation
    
    def _extract_score(self, evaluation: str) -> int:
        """Extract numerical score from Agent E's evaluation."""
        import re
        
        # Look for patterns like "ENGAGEMENT SCORE: 7/10" or "Score: 8"
        patterns = [
            r"ENGAGEMENT SCORE:\s*(\d+)/10",
            r"Score:\s*(\d+)/10",
            r"SCORE:\s*(\d+)",
            r"(\d+)/10"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, evaluation, re.IGNORECASE)
            if match:
                return int(match.group(1))
        
        # Default to 5 if no score found
        print("⚠️ Warning: Could not extract score, defaulting to 5")
        return 5
    
    def _extract_final_draft(self, agent_d_output: str) -> str:
        """Extract the FINAL DRAFT section from Agent D's output."""
        # Look for "FINAL DRAFT:" marker
        if "FINAL DRAFT:" in agent_d_output:
            parts = agent_d_output.split("FINAL DRAFT:", 1)
            return parts[1].strip()
        
        # If no marker found, return the whole output
        return agent_d_output
    
    def process_pipeline(
        self,
        raw_input: str,
        topic: str = "teknologi dan AI",
        max_retries: int = 2,
        min_score: int = 6
    ) -> Dict[str, Any]:
        """
        Run the complete brain-inspired pipeline.
        
        Args:
            raw_input: Raw text input to process
            topic: Topic context for filtering
            max_retries: Maximum number of retries if score is low
            min_score: Minimum acceptable score from Agent E
            
        Returns:
            Dictionary containing all outputs and metadata
        """
        print("=" * 80)
        print("🚀 NARRATIVE ENGINE PIPELINE STARTED")
        print("=" * 80)
        
        start_time = datetime.now()
        
        # Agent A: Filter and extract
        agent_a_output = self.run_agent_a(raw_input, topic)
        
        # Agent B: Reason and strategize
        agent_b_output = self.run_agent_b(agent_a_output)
        
        # Agent C: Write content (with potential retries)
        retry_count = 0
        agent_c_output = None
        agent_d_output = None
        agent_e_score = 0
        agent_e_evaluation = ""
        
        while retry_count <= max_retries:
            if retry_count > 0:
                print(f"\n🔄 RETRY {retry_count}/{max_retries} - Score was too low, rewriting hook...")
            
            # Agent C: Write
            agent_c_output = self.run_agent_c(agent_b_output)
            
            # Agent D: Emotional calibration
            agent_d_output = self.run_agent_d(agent_c_output)
            
            # Extract final draft
            final_draft = self._extract_final_draft(agent_d_output)
            
            # Agent E: Evaluate
            agent_e_score, agent_e_evaluation = self.run_agent_e(final_draft)
            
            # Check if score meets threshold
            if agent_e_score >= min_score:
                print(f"✅ Score {agent_e_score}/10 meets threshold ({min_score}). Approved!")
                break
            else:
                print(f"❌ Score {agent_e_score}/10 below threshold ({min_score}).")
                retry_count += 1
                
                if retry_count <= max_retries:
                    # Give feedback to Agent C for next iteration
                    agent_b_output += f"\n\nFEEDBACK FROM PREVIOUS ATTEMPT (Score: {agent_e_score}/10):\n{agent_e_evaluation}\n\nPlease rewrite with a stronger hook and better engagement."
        
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        # Compile results
        result = {
            "timestamp": start_time.isoformat(),
            "duration_seconds": duration,
            "character": self.character_config["character_name"],
            "raw_input": raw_input,
            "topic": topic,
            "pipeline_outputs": {
                "agent_a_filtered_points": agent_a_output,
                "agent_b_logic_angle": agent_b_output,
                "agent_c_draft": agent_c_output,
                "agent_d_final": agent_d_output,
                "agent_e_evaluation": agent_e_evaluation,
            },
            "final_content": self._extract_final_draft(agent_d_output),
            "score": agent_e_score,
            "retries": retry_count,
            "approved": agent_e_score >= min_score
        }
        
        print("\n" + "=" * 80)
        print(f"✅ PIPELINE COMPLETED in {duration:.2f}s")
        print(f"📊 Final Score: {agent_e_score}/10 | Retries: {retry_count}")
        print("=" * 80)
        
        return result
    
    def save_result(self, result: Dict[str, Any], output_dir: str = "results"):
        """Save pipeline result to JSON file."""
        os.makedirs(output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"pipeline_{timestamp}.json"
        filepath = os.path.join(output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 Results saved to: {filepath}")
        return filepath


def main():
    """Example usage of the Narrative Engine."""
    # Initialize engine
    engine = NarrativeEngine()
    
    # Example input
    raw_input = """
    OpenAI baru saja mengumumkan GPT-5 yang diklaim 10x lebih pintar dari GPT-4.
    Model ini bisa melakukan reasoning yang lebih kompleks dan memahami konteks lebih dalam.
    Harga akses API naik 3x lipat. Beberapa perusahaan tech mulai khawatir tentang biaya operasional.
    Komunitas AI research mempertanyakan apakah peningkatan kemampuan sebanding dengan kenaikan harga.
    """
    
    # Run pipeline
    result = engine.process_pipeline(
        raw_input=raw_input,
        topic="teknologi AI dan dampaknya",
        max_retries=2,
        min_score=6
    )
    
    # Save result
    engine.save_result(result)
    
    # Print final content
    print("\n" + "=" * 80)
    print("📝 FINAL CONTENT:")
    print("=" * 80)
    print(result["final_content"])
    print("=" * 80)


if __name__ == "__main__":
    main()
