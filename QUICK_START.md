# 🚀 Quick Start Guide - Streamlit UI

## Ready to Use in 3 Steps!

### Step 1: Setup Environment (One Time)

```bash
cd /Users/lawencon/projects/Narrative-Brainstrom1

# Run the setup script
./setup.sh

# This will:
# - Create virtual environment
# - Install all dependencies
# - Create .env template
```

### Step 2: Add Your API Keys

Edit the `.env` file and add your OpenRouter API key:

```bash
# Open .env file
nano .env
```

Add your key:
```
OPENROUTER_API_KEY=sk-or-v1-your-key-here
```

**Get your OpenRouter key:**
1. Go to https://openrouter.ai/keys
2. Sign up (free)
3. Create API key
4. Copy the key (starts with `sk-or-v1-`)

**Why OpenRouter?**
- 🔑 One key for all models (GPT-4, Claude, Gemini, etc.)
- 💰 Pay-as-you-go (no subscriptions)
- 🚀 100+ models available

Save and exit (Ctrl+X, then Y, then Enter).

### Step 3: Launch Streamlit

```bash
# Activate virtual environment
source venv/bin/activate

# Run Streamlit app
streamlit run streamlit_app.py
```

Your browser will automatically open to `http://localhost:8501`

---

## What You Can Do

### 🏠 Home Page
- View system overview
- See session statistics
- Understand the 5-agent architecture

### ⚙️ Configuration Page
**Edit everything in real-time:**
- Character persona, tone, and goals
- LLM models and settings per agent
- All 5 agent system prompts

**Try this:**
1. Go to Character Config tab
2. Change "Character Name" to your own name
3. Edit "Persona" to describe yourself
4. Go to Generate Content and see your voice!

### 🚀 Generate Content Page
**Create content with AI:**
1. Paste any article, news, or text
2. Choose "Pipeline" or "Baseline"
3. Adjust settings (retries, min score)
4. Click "Generate Content"
5. View results with quality score

**Example inputs:**
- News articles about tech
- Social media posts
- Product descriptions
- Blog post ideas

### 📊 Comparison Page
**Compare both approaches:**
1. Select a test case or paste custom input
2. Click "Run Comparison"
3. See side-by-side results
4. View charts comparing speed and quality

### 📈 Results History
**Track all your generations:**
- Filter by type or score
- Sort by date or quality
- Download as JSON
- Clear history when done

---

## Tips for Best Results

### 1. Start with Pipeline Approach
- Uses 5 specialized agents
- Better quality output
- Self-correcting mechanism
- See how each agent contributes

### 2. Experiment with Settings
- Higher "Min Score" = stricter quality
- More "Max Retries" = more attempts
- Try different LLM models per agent

### 3. Customize Your Character
- Make it sound like you
- Use your own writing style
- Set goals that match your needs

### 4. Use Test Cases First
- Start with sample inputs
- See how it works
- Then try your own content

---

## Common Issues

### "Module not found" error
```bash
# Make sure virtual environment is active
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### "Invalid API key" error
```bash
# Check your .env file
cat .env

# Make sure keys are correct (no spaces)
```

### Port already in use
```bash
# Use different port
streamlit run streamlit_app.py --server.port 8502
```

### Streamlit won't start
```bash
# Check Python version (need 3.8+)
python3 --version

# Try reinstalling streamlit
pip uninstall streamlit
pip install streamlit
```

---

## Next Steps

1. **Test with Sample Inputs**
   - Go to Comparison page
   - Try all 5 test cases
   - Compare Pipeline vs Baseline

2. **Customize Everything**
   - Edit character to match your brand
   - Adjust LLM models for cost/quality
   - Fine-tune prompts for your use case

3. **Generate Real Content**
   - Paste your actual content
   - Generate with your settings
   - Review and iterate

4. **Track Results**
   - Use Results History page
   - Filter for best outputs (score 8+)
   - Download for documentation

---

## Need Help?

- Read full README.md for details
- Check STREAMLIT_IMPLEMENTATION.md for technical info
- All configurations are in session state (no files changed)
- Reset to defaults anytime in Config page

**Happy Generating! 🎉**
