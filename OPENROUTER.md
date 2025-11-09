# OpenRouter Integration & Dry Run Mode

This document describes the new OpenRouter integration and dry-run mode features added to Bilingual Book Maker.

## OpenRouter Support

OpenRouter (https://openrouter.ai) is a unified API that provides access to many AI models from different providers (OpenAI, Anthropic, Google, Meta, etc.) through a single API key.

### Setup

1. Get your OpenRouter API key from https://openrouter.ai/keys

2. Add it to your `.env` file:
   ```bash
   BBM_OPENROUTER_API_KEY=your_openrouter_api_key_here
   ```

3. Or provide it via command line:
   ```bash
   --openrouter_key your_api_key_here
   ```

### Usage

#### Basic Usage with Default Models

```bash
python3 make_book.py \
  --book_name test_books/animal_farm.epub \
  --model openrouter \
  --language zh-hans
```

This will use the default OpenRouter model (Claude 3.5 Sonnet).

#### Specifying a Custom Model

OpenRouter supports hundreds of models. You can specify any model using the `--model_name` parameter:

```bash
python3 make_book.py \
  --book_name test_books/animal_farm.epub \
  --model openrouter \
  --model_name "anthropic/claude-3.5-sonnet" \
  --language zh-hans
```

#### Popular Model Examples

```bash
# GPT-4 Turbo
--model openrouter --model_name "openai/gpt-4-turbo"

# GPT-4o
--model openrouter --model_name "openai/gpt-4o"

# Claude 3.5 Sonnet
--model openrouter --model_name "anthropic/claude-3.5-sonnet"

# Claude 3 Opus
--model openrouter --model_name "anthropic/claude-3-opus"

# Gemini Pro 1.5
--model openrouter --model_name "google/gemini-pro-1.5"

# Llama 3.1 70B
--model openrouter --model_name "meta-llama/llama-3.1-70b-instruct"

# Mistral Large
--model openrouter --model_name "mistralai/mistral-large"

# Qwen 2.5 72B
--model openrouter --model_name "qwen/qwen-2.5-72b-instruct"

# DeepSeek Chat
--model openrouter --model_name "deepseek/deepseek-chat"
```

For a complete list of available models, visit: https://openrouter.ai/models

### Advantages of OpenRouter

- **Single API key**: Access multiple AI providers with one key
- **Cost comparison**: Compare pricing across different models
- **Fallback options**: Easily switch between models if one is unavailable
- **Pay-as-you-go**: No subscription required, pay only for what you use
- **Unified API**: Same API format for all models

## Dry Run Mode

The dry-run mode allows you to analyze your book and estimate translation costs **without actually translating anything**.

### Usage

Add the `--dry_run` flag to any translation command:

```bash
python3 make_book.py \
  --book_name test_books/animal_farm.epub \
  --model openrouter \
  --model_name "anthropic/claude-3.5-sonnet" \
  --language zh-hans \
  --dry_run
```

### What Dry Run Does

1. **Analyzes the book**: Counts paragraphs, characters, and estimates tokens
2. **Estimates costs**: Shows estimated costs for popular AI models
3. **No translation**: Does not perform any actual translation or API calls
4. **No charges**: You won't be charged anything during a dry run

### Example Output

```
📊 Analyzing book for translation estimation (Dry Run Mode)...

📖 Book Analysis Results:
   Total paragraphs to translate: 1,234
   Total characters: 156,789
   Estimated input tokens: 39,197

💡 Token Estimates:
   Input tokens: 39,197
   Output tokens (estimated): 58,796
   Total tokens: 97,993

💰 Estimated Translation Costs:
   Note: These are rough estimates. Actual costs may vary.

   GPT-4 Turbo          : $2.16 ($0.39 input + $1.76 output)
   GPT-4o               : $1.08 ($0.20 input + $0.88 output)
   Claude 3.5 Sonnet    : $1.00 ($0.12 input + $0.88 output)
   Claude 3 Opus        : $5.00 ($0.59 input + $4.41 output)
   Gemini 1.5 Pro       : $0.34 ($0.05 input + $0.29 output)
   Llama 3.1 70B        : $0.09 ($0.04 input + $0.05 output)

✅ Dry run completed. No translation was performed.
   To proceed with translation, remove the --dry_run flag.
```

### Use Cases

- **Budget planning**: Estimate costs before committing to a translation
- **Model selection**: Compare costs between different models
- **Large books**: Check token counts for very large books
- **Cost optimization**: Decide if a cheaper model is sufficient for your needs

## Complete Example Workflow

### 1. First, do a dry run to estimate costs

```bash
python3 make_book.py \
  --book_name my_book.epub \
  --model openrouter \
  --model_name "anthropic/claude-3.5-sonnet" \
  --language fr \
  --dry_run
```

### 2. Review the estimated costs

Check the output to see which model offers the best value for your needs.

### 3. Proceed with actual translation

Remove the `--dry_run` flag to perform the translation:

```bash
python3 make_book.py \
  --book_name my_book.epub \
  --model openrouter \
  --model_name "anthropic/claude-3.5-sonnet" \
  --language fr
```

## Environment Variables

The following environment variables are supported:

```bash
# OpenRouter API Key
BBM_OPENROUTER_API_KEY=your_key_here
```

You can create a `.env` file in the project root using the provided `.env.example` template:

```bash
cp .env.example .env
# Then edit .env and add your API keys
```

## Troubleshooting

### API Key Not Found

If you get an error about missing API key:
- Make sure you've set `BBM_OPENROUTER_API_KEY` in your `.env` file
- Or provide the key via `--openrouter_key` flag

### Invalid Model Name

If you get an error about an invalid model:
- Check the model name at https://openrouter.ai/models
- Make sure to use the exact format: `provider/model-name`
- Examples: `anthropic/claude-3.5-sonnet`, `openai/gpt-4o`

### Cost Estimates Don't Match Actual Costs

The dry-run estimates are approximations:
- Token counts may vary slightly depending on the model's tokenizer
- Output token estimates assume 1.5x input tokens (actual may vary)
- Pricing may change; check https://openrouter.ai/models for current rates
- Additional system prompts and context may add extra tokens

## Advanced Options

### Custom Temperature

```bash
--temperature 0.7
```

### Custom Prompts

```bash
--prompt "Translate {text} to {language} in a formal style"
```

### Parallel Processing (EPUB only)

```bash
--parallel-workers 4
```

## Credits

- OpenRouter integration developed for cost-effective multi-model access
- Dry-run mode helps with budget planning and model selection
