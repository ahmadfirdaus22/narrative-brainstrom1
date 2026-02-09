# Narrative Engine POC - Brain-Inspired Content Generation

## 🧠 Concept

**Narrative Engine** is a brain-inspired AI-powered content generation system. Instead of using one large prompt, this system breaks down the content creation process into 5 specialized agents that work sequentially - similar to how different regions of the human brain collaborate when thinking and writing.

### Brain-Inspired Architecture

```
Raw Input
    ↓
🧠 Agent A (Parietal Lobe) → Filter information, extract key points
    ↓
🎯 Agent B (Prefrontal Cortex) → Analyze strategy, determine angle
    ↓
✍️ Agent C (Cerebral Cortex) → Write engaging content
    ↓
💭 Agent D (Limbic System) → Calibrate emotion, quality control
    ↓
👥 Agent E (Audience Simulator) → Evaluate from user perspective
    ↓
    [Score < 6?] → Return to Agent C (rewrite)
    [Score ≥ 6?] → Final Output ✅
```

## 🎯 POC Goals

Prove that the multi-agent pipeline approach produces content that is more:
- **Engaging** - Stronger hooks
- **Consistent** - Character voice maintained throughout
- **Quality** - Self-correction mechanism via Agent E
- **Strategic** - More thoughtful angle selection

## 🌐 Two Ways to Use

### Option 1: Streamlit Web Interface (Recommended)

Interactive web application with full configuration editing and visualization.

```bash
# Setup (one time)
./setup.sh

# Activate environment
source venv/bin/activate

# Run Streamlit app
streamlit run streamlit_app.py
```

The app opens at `http://localhost:8501` with:
- **🏠 Home** - Dashboard and quick stats
- **⚙️ Configuration** - Edit character, LLM settings, and prompts in real-time
- **🚀 Generate Content** - Create content with pipeline or baseline approach
- **📊 Comparison** - Side-by-side evaluation of both methods
- **📈 Results History** - View and download previous generations

**Features:**
- ✨ Dynamic configuration editing (no file editing needed)
- 📊 Visual comparison charts
- 💾 Download results as JSON
- 🔄 Session-based (changes don't persist after closing)
- 🔑 **Single API key** - OpenRouter provides access to all models

**Why OpenRouter?**
- 🎯 One API key for GPT-4, Claude, Gemini, and 100+ other models
- 💰 Pay only for what you use (no subscriptions)
- 🚀 Unified API (OpenAI-compatible)
- 📊 Built-in usage tracking

### Option 2: Command Line Interface

Traditional CLI scripts for automation and scripting.

```bash
# Setup (one time)
./setup.sh

# Activate environment
source venv/bin/activate

# Test pipeline approach
python narrative_engine.py

# Test baseline approach
python single_prompt_baseline.py

# Full comparison
python run_comparison.py
```

## 📋 Prerequisites

- Python 3.8+
- OpenRouter API Key (provides access to all models with one key)
  - Get it from: https://openrouter.ai/keys
  - Gives you access to GPT-4, Claude, Gemini, and many other models
  - Pay-as-you-go pricing, no separate subscriptions needed

## 🔧 Configuration

### Character Configuration

Edit via Streamlit UI or `config/character_config.json`:

```json
{
  "character_name": "TechAI",
  "persona": "Critical but humorous tech enthusiast...",
  "tone_of_voice": "Casual and conversational...",
  "internal_goal": "Educate the public about AI..."
}
```

### LLM Configuration

Edit via Streamlit UI or `config/llm_config.json`:

```
narrative-engine-poc/
├── config/
│   ├── character_config.json      # Definisi karakter (CakAI)
│   └── llm_config.json            # Konfigurasi LLM per agent
├── prompts/
│   └── agents/
│       ├── parietal_processor.txt    # Agent A: Filter
│       ├── prefrontal_logic.txt      # Agent B: Reasoning
│       ├── cerebral_writer.txt       # Agent C: Writer
│       ├── limbic_editor.txt         # Agent D: Editor
│       └── audience_simulator.txt    # Agent E: Evaluator
├── data/
│   └── test_inputs/
│       ├── input_01_tech_news.txt        # Regulasi AI
│       ├── input_02_social_trend.txt     # AI Boyfriend/Girlfriend
│       ├── input_03_industry_report.txt  # Future of Work
│       ├── input_04_controversy.txt      # Data Scraping Ethics
│       └── input_05_educational.txt      # RAG Explainer
├── results/                       # Output dari test runs
│   ├── pipeline/                  # Hasil pipeline approach
│   ├── baseline/                  # Hasil baseline approach
│   └── comparison_report_*.json   # Laporan perbandingan
├── narrative_engine.py            # Main pipeline orchestrator
├── single_prompt_baseline.py      # Baseline untuk comparison
├── run_comparison.py              # Automated testing suite
├── requirements.txt               # Python dependencies
├── .env.example                   # Template environment variables
└── README.md                      # File ini
```

## 🔧 Konfigurasi

### Character Configuration

Edit `config/character_config.json` untuk mengubah persona, tone of voice, dan internal goal karakter:

```json
{
  "character_name": "CakAI",
  "persona": "Tech enthusiast yang kritis tapi humoris...",
  "tone_of_voice": "Santai, menggunakan analogi sehari-hari...",
  "internal_goal": "Mengedukasi orang awam tentang AI..."
}
```

### LLM Configuration

Edit `config/llm_config.json` untuk mengubah model yang digunakan per agent:

```json
{
  "agent_a": {
    "provider": "openai",
    "model": "gpt-4o-mini",
    "temperature": 0.3
  },
  "agent_b": {
    "provider": "anthropic",
    "model": "claude-3-5-sonnet-20241022",
    "temperature": 0.7
  },
  ...
}
```

**Recommendation:**
- Agent B & C (reasoning & writing): Most powerful models (Claude 3.5 Sonnet, GPT-4o)
- Agent A & E (filtering & scoring): Fast & cheap models (GPT-4o-mini)
- Agent D (editing): Balanced model (GPT-4o)

## 📁 Project Structure

### Pipeline Results (CLI)

File di `results/pipeline/pipeline_*.json` contains:
- `pipeline_outputs`: Output from each agent
- `final_content`: Final approved content
- `score`: Score from Agent E (1-10)
- `retries`: How many times Agent C had to rewrite
- `duration_seconds`: Total execution time

### Baseline Results (CLI)

File in `results/baseline/baseline_*.json` contains:
- `final_content`: Content generated by single prompt
- `duration_seconds`: Execution time
- `llm_config`: Model used

### Comparison Report (CLI)

File `results/comparison_report_*.json` contains:
- Summary statistics (avg score, avg duration, success rate)
- Individual results untuk setiap test case
- Score distribution dari pipeline

## 🧪 Custom Test Cases

Tambahkan test case sendiri dengan membuat file `.txt` di `data/test_inputs/`:

```bash
# Buat file baru
nano data/test_inputs/input_06_custom.txt

# Isi dengan artikel/konten yang ingin ditest
# Lalu run comparison lagi
python run_comparison.py
```

## 💡 Usage Tips

### 1. Test with Your Own Input (Web UI)

Use the **Generate Content** page in Streamlit:
1. Navigate to 🚀 Generate Content
2. Paste your content
3. Choose Pipeline or Baseline
4. Adjust settings
5. Click Generate

### 2. Test with Your Own Input (CLI)

```python
from narrative_engine import NarrativeEngine

engine = NarrativeEngine()

result = engine.process_pipeline(
    raw_input="[Paste your article or content here]",
    topic="relevant topic",
    max_retries=2,
    min_score=6
)

print(result["final_content"])
```

### 3. Adjust Score Threshold

For stricter quality control:

```python
result = engine.process_pipeline(
    raw_input="...",
    min_score=7  # Only approve if score ≥ 7
)
```

Or in Streamlit UI, use the slider in Generate Content page.

### 4. Monitoring Token Usage

OpenRouter provides built-in usage tracking in your dashboard at https://openrouter.ai/activity

Estimated costs with OpenRouter:
- GPT-4o-mini: ~$0.15 per 1M input tokens, ~$0.60 per 1M output tokens
- GPT-4o: ~$2.50 per 1M input tokens, ~$10.00 per 1M output tokens
- Claude 3.5 Sonnet: ~$3.00 per 1M input tokens, ~$15.00 per 1M output tokens

One pipeline run (5 agents + potential retries) ≈ $0.10 - $0.30 per test case.

### 5. Debugging

If you encounter errors, check:
1. API keys in `.env` are correct
2. Virtual environment is activated
3. All dependencies are installed
4. Rate limits from providers (wait a few seconds if hit)

For Streamlit, errors are displayed in the UI with traceback.

## 📈 Success Metrics

POC is successful if:

✅ **Technical Success:**
- Pipeline runs end-to-end without errors
- Agent E retry mechanism functions properly
- Execution completes in < 2 minutes per input

✅ **Quality Success:**
- Average score from Agent E ≥ 6
- Character voice consistent across all outputs
- Content subjectively more engaging than baseline

✅ **Business Success:**
- Output ready to publish or needs minor editing only
- Stakeholders feel quality is better than single-prompt
- Approach can scale for production

## 🔮 Next Steps

After successful POC, possible next steps:

1. **Production-ize:**
   - Add proper error handling & logging
   - Implement caching for Agent A outputs
   - Add monitoring & observability

2. **Enhance:**
   - Add more agent types (Fact-checker, SEO optimizer, etc.)
   - Implement parallel processing for independent agents
   - Add memory/context persistence across runs

3. **Scale:**
   - Support multiple characters/personas
   - Batch processing for high volume
   - Integration with CMS or publishing platforms

4. **Optimize:**
   - Fine-tune prompts based on test results
   - Experiment with different model combinations
   - Reduce cost with smarter model selection

## 🤝 Contributing

This is an internal POC. If you have improvement ideas or find bugs:

1. Test your changes locally
2. Document changes clearly
3. Share comparison results before & after changes

## 📝 Notes

- **Character "TechAI"** is a sample. You can create multiple character configs for different personas via Streamlit UI or JSON files.
- **Prompts** in `prompts/agents/` can be customized per your needs (edit in UI or files).
- **Test inputs** are samples for POC. For production, use real content from your pipeline.
- **Indonesian version** of character config is backed up in `config/character_config_indonesian.json`.

## 🐛 Troubleshooting

### Error: "No module named 'streamlit'"
```bash
# Make sure virtual environment is active
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Error: "Invalid API Key"
```bash
# Check .env file exists and content is correct
cat .env

# Verify API key is valid in provider dashboard
```

### Error: "Rate limit exceeded"
```bash
# Wait a few minutes, then try again
# Or adjust sleep time in run_comparison.py (line: time.sleep(3))
```

### Streamlit app won't start
```bash
# Check if port 8501 is available
lsof -i :8501

# Use different port if needed
streamlit run streamlit_app.py --server.port 8502
```

## 📞 Support

For questions or issues, contact the development team or open an issue in this repository.

---

**Built with 🧠 by the Narrative Engine Team**

**Last Updated:** 2026-02-08  
**Version:** 2.0 (with Streamlit UI)

