"""
Single Prompt Baseline - Traditional Approach

This script implements the traditional single-prompt approach for comparison.
Uses one comprehensive prompt to generate content, without the multi-agent pipeline.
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


class SinglePromptBaseline:
    """
    Traditional single-prompt content generation for comparison with pipeline approach.
    """
    
    def __init__(
        self,
        character_config: Optional[Dict[str, Any]] = None,
        llm_config: Optional[Dict[str, Any]] = None,
        character_config_path: str = "config/character_config.json",
        llm_config_path: str = "config/llm_config.json"
    ):
        """
        Initialize the baseline generator.
        
        Args:
            character_config: Direct character configuration dict (takes precedence over file)
            llm_config: Direct LLM configuration dict (takes precedence over file)
            character_config_path: Path to character configuration JSON (fallback)
            llm_config_path: Path to LLM configuration JSON (fallback)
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
        
        # Use the baseline configuration
        self.llm = self._create_llm()
        
    def _load_json(self, filepath: str) -> Dict[str, Any]:
        """Load JSON configuration file."""
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def _create_llm(self):
        """Create LLM instance based on baseline configuration."""
        config = self.llm_config["baseline"]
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
    
    def _create_comprehensive_prompt(self) -> str:
        """
        Create a comprehensive single prompt that attempts to do everything
        the multi-agent pipeline does in one go.
        """
        character_name = self.character_config["character_name"]
        persona = self.character_config["persona"]
        tone_of_voice = self.character_config["tone_of_voice"]
        internal_goal = self.character_config["internal_goal"]
        
        prompt = f"""You are {character_name}, a content creator with the following characteristics:

PERSONA: {persona}

TONE OF VOICE: {tone_of_voice}

INTERNAL GOAL: {internal_goal}

TASK:
Create engaging content based on the provided input. The content must:

1. FILTERING & ANALYSIS:
   - Extract key points from raw input
   - Remove noise and irrelevant information
   - Identify key facts

2. STRATEGIC THINKING:
   - Determine a unique and interesting angle/perspective
   - Ensure alignment with your internal goal
   - Think about the key message to convey

3. CONTENT CREATION:
   - Create a strong hook (2-3 opening sentences that make people stop scrolling)
   - Develop content with clear structure
   - Use everyday analogies for easier understanding
   - Insert subtle humor when appropriate
   - Ensure tone matches your character

4. EMOTIONAL CALIBRATION:
   - Ensure tone is not too aggressive or too soft
   - Balance between critical and constructive
   - Content should feel genuine and human

5. QUALITY STANDARDS:
   - Hook must be strong and not clickbait
   - Natural and conversational language
   - Short paragraphs (2-3 sentences max) for readability
   - Avoid excessive jargon
   - Clear takeaway or call-to-action at the end
   - Target length: 250-400 words

OUTPUT FORMAT:
Provide the final content ready to publish. Don't include notes or explanations - just the content itself.

IMPORTANT:
- Write as if you're speaking directly to the audience
- Top priority: engaging and educational
- Must feel like written by a human, not AI or a corporate account
"""
        return prompt
    
    def generate(self, raw_input: str, topic: str = "technology and AI") -> Dict[str, Any]:
        """
        Generate content using single comprehensive prompt.
        
        Args:
            raw_input: Raw text input to process
            topic: Topic context (not heavily used in single prompt)
            
        Returns:
            Dictionary containing output and metadata
        """
        print("=" * 80)
        print("📝 SINGLE PROMPT BASELINE STARTED")
        print("=" * 80)
        
        start_time = datetime.now()
        
        system_prompt = self._create_comprehensive_prompt()
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"INPUT:\n\n{raw_input}\n\nTOPIC CONTEXT: {topic}")
        ]
        
        print("\n🤖 Generating content with single prompt...")
        
        response = self.llm.invoke(messages)
        content = response.content
        
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        result = {
            "timestamp": start_time.isoformat(),
            "duration_seconds": duration,
            "method": "single_prompt_baseline",
            "character": self.character_config["character_name"],
            "raw_input": raw_input,
            "topic": topic,
            "final_content": content,
            "llm_config": self.llm_config["baseline"]
        }
        
        print(f"\n✅ GENERATION COMPLETED in {duration:.2f}s")
        print("=" * 80)
        
        return result
    
    def save_result(self, result: Dict[str, Any], output_dir: str = "results"):
        """Save result to JSON file."""
        os.makedirs(output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"baseline_{timestamp}.json"
        filepath = os.path.join(output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 Results saved to: {filepath}")
        return filepath


def main():
    """Example usage of the Single Prompt Baseline."""
    # Initialize baseline
    baseline = SinglePromptBaseline()
    
    # Example input (same as narrative_engine.py for fair comparison)
    raw_input = """
    OpenAI baru saja mengumumkan GPT-5 yang diklaim 10x lebih pintar dari GPT-4.
    Model ini bisa melakukan reasoning yang lebih kompleks dan memahami konteks lebih dalam.
    Harga akses API naik 3x lipat. Beberapa perusahaan tech mulai khawatir tentang biaya operasional.
    Komunitas AI research mempertanyakan apakah peningkatan kemampuan sebanding dengan kenaikan harga.
    """
    
    # Generate content
    result = baseline.generate(
        raw_input=raw_input,
        topic="teknologi AI dan dampaknya"
    )
    
    # Save result
    baseline.save_result(result)
    
    # Print final content
    print("\n" + "=" * 80)
    print("📝 FINAL CONTENT:")
    print("=" * 80)
    print(result["final_content"])
    print("=" * 80)


if __name__ == "__main__":
    main()
