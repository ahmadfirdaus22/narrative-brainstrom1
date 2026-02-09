# 🔄 Migration to OpenRouter

## What Changed?

The Narrative Engine now uses **OpenRouter** as a unified LLM provider, simplifying setup from multiple API keys to just one.

### Before (Multiple Keys)
```env
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_API_KEY=...
```

### After (Single Key)
```env
OPENROUTER_API_KEY=sk-or-v1-...
```

---

## Why OpenRouter?

### Benefits:
1. 🔑 **Single API Key** - Access 100+ models with one key
2. 💰 **Pay-as-you-go** - No separate subscriptions needed
3. 🚀 **Unified API** - OpenAI-compatible interface
4. 📊 **Usage Tracking** - Built-in dashboard at openrouter.ai
5. 🔄 **Easy Switching** - Change models instantly without new keys
6. 💵 **Cost Effective** - Competitive pricing across all models

### Supported Models:
- **OpenAI**: GPT-4o, GPT-4o-mini, GPT-4-turbo
- **Anthropic**: Claude 3.5 Sonnet, Claude 3 Opus
- **Google**: Gemini Pro 1.5, Gemini Flash 1.5
- **Meta**: Llama 3.1 70B/405B
- **And 100+ more!**

See full list: https://openrouter.ai/models

---

## Migration Steps

### Step 1: Get OpenRouter API Key

1. Go to https://openrouter.ai
2. Sign up (free, no credit card required for testing)
3. Go to https://openrouter.ai/keys
4. Create a new API key
5. Copy the key (starts with `sk-or-v1-`)

### Step 2: Update Environment Variables

Edit your `.env` file:

```bash
# Remove old keys (or comment out)
# OPENAI_API_KEY=sk-...
# ANTHROPIC_API_KEY=sk-ant-...
# GOOGLE_API_KEY=...

# Add OpenRouter key
OPENROUTER_API_KEY=sk-or-v1-your-key-here
```

### Step 3: Update Dependencies

```bash
# Activate virtual environment
source venv/bin/activate

# Update dependencies (removes unused packages)
pip install -r requirements.txt
```

### Step 4: Test the Setup

```bash
# Run Streamlit app
streamlit run streamlit_app.py

# Or test CLI
python narrative_engine.py
```

---

## Model Name Changes

Model names now use OpenRouter format:

| Old (Direct) | New (OpenRouter) |
|-------------|------------------|
| `gpt-4o-mini` | `openai/gpt-4o-mini` |
| `gpt-4o` | `openai/gpt-4o` |
| `claude-3-5-sonnet-20241022` | `anthropic/claude-3.5-sonnet` |
| `gemini-pro` | `google/gemini-pro-1.5` |

**Already updated in `config/llm_config.json`** - no manual changes needed!

---

## Configuration Updates

### llm_config.json (Already Updated)

```json
{
  "agent_a": {
    "provider": "openrouter",
    "model": "openai/gpt-4o-mini",
    "temperature": 0.3
  },
  "agent_b": {
    "provider": "openrouter",
    "model": "anthropic/claude-3.5-sonnet",
    "temperature": 0.7
  }
}
```

### Streamlit UI

In the Configuration page:
- Provider dropdown now shows: `openrouter` and `openai` (for fallback)
- Model field accepts OpenRouter format: `provider/model-name`
- Helpful tooltips show available models

---

## Cost Comparison

### Direct API (Before)
- Need separate accounts with each provider
- Different billing systems
- Minimum charges or subscriptions
- Complex cost tracking

### OpenRouter (Now)
- Single account
- Unified billing
- Pay only for what you use
- Clear usage dashboard
- Often competitive or cheaper pricing

**Example monthly usage:**
- 100 pipeline runs with mixed models
- Old way: ~$25-30 + separate account management
- OpenRouter: ~$20-25 with single dashboard

---

## Troubleshooting

### "Invalid API key" error

```bash
# Check your key format
cat .env | grep OPENROUTER

# Should look like:
# OPENROUTER_API_KEY=sk-or-v1-...

# Make sure no spaces or quotes
```

### Models not working

```bash
# Check OpenRouter status
# Visit: https://openrouter.ai/status

# Check model availability
# Visit: https://openrouter.ai/models
```

### Need to use direct APIs?

You can still use direct OpenAI API by setting provider to `openai` in config:

```json
{
  "agent_a": {
    "provider": "openai",
    "model": "gpt-4o-mini",
    "temperature": 0.3
  }
}
```

Then set `OPENAI_API_KEY` in `.env` file.

---

## FAQ

**Q: Do I need to change my code?**  
A: No! All changes are already implemented. Just update your `.env` file.

**Q: What about rate limits?**  
A: OpenRouter handles rate limiting across providers. Very generous limits.

**Q: Can I try different models easily?**  
A: Yes! Just change the model name in Streamlit UI or config file. No new API keys needed.

**Q: Is my data secure?**  
A: Yes. OpenRouter doesn't store your prompts and responses. Same security as direct API access.

**Q: What about model availability?**  
A: OpenRouter has 100+ models. If one is down, easily switch to another with same provider quality.

**Q: Do I lose any features?**  
A: No! All features work the same. Actually, you gain access to more models.

---

## Rollback (If Needed)

If you want to go back to direct APIs:

1. Restore old dependencies:
```bash
pip install langchain-anthropic langchain-google-genai
```

2. Change provider in `config/llm_config.json`:
```json
{
  "provider": "anthropic",  // instead of "openrouter"
  "model": "claude-3-5-sonnet-20241022"
}
```

3. Add old API keys back to `.env`

---

## Support

- OpenRouter Docs: https://openrouter.ai/docs
- OpenRouter Discord: https://discord.gg/openrouter
- Model Pricing: https://openrouter.ai/models
- Usage Dashboard: https://openrouter.ai/activity

**Migration Complete! Enjoy simplified access to all LLM models! 🎉**
