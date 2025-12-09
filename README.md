# Content Localization Engine with Safety Layer

🎯 **SIH 2025 Project** - AI-powered multilingual content localization with built-in profanity detection and filtering.

## Features

✅ **Multilingual Support**: English, Hindi, Tamil, Telugu
✅ **Automatic Safety Filtering**: Built-in profanity detection
✅ **Smart Replacement**: Replaces offensive words with appropriate synonyms
✅ **Auto Language Detection**: Automatically detects input language
✅ **Modular Architecture**: Easy to extend and customize

## Project Structure

```
Content-localization-engine/
├── modules/
│   ├── __init__.py
│   ├── translator.py          # Translation with safety integration
│   ├── safety_filter.py       # Safety layer module (to be added)
│   ├── tts.py                 # Text-to-speech (future)
│   └── asr.py                 # Speech recognition (future)
├── tests/
│   └── test_safety_filter.py  # Safety filter tests
├── data/
│   ├── input/                 # Input files
│   └── output/                # Output files
├── main.py                    # Main pipeline
├── requirements.txt           # Dependencies
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/Vamsi-Krishnan/Content-localization-engine.git
cd Content-localization-engine
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add Safety Layer Module

**Download the safety filter module from Safety-layer repo:**

```bash
cd modules
curl -O https://raw.githubusercontent.com/Vamsi-Krishnan/Safety-layer/main/safety_filter.py
cd ..
```

Or manually download from: [Safety-layer/safety_filter.py](https://github.com/Vamsi-Krishnan/Safety-layer/blob/main/safety_filter.py)

## Usage

### Run Demo

```bash
python main.py
```

### Run Tests

```bash
python tests/test_safety_filter.py
```

### Use in Your Code

```python
from modules.translator import Translator

# Initialize with safety filtering enabled
translator = Translator(
    source_lang='en',
    target_lang='hi',
    enable_safety=True
)

# Translate and filter automatically
output = translator.translate("Your text here")
print(output)
```

### Direct Safety Filtering

```python
from modules.safety_filter import SafetyFilter

# Quick filtering
filter = SafetyFilter(language='hi')
clean_text = filter.filter("तुम बेवकूफ हो")
print(clean_text)  # Output: तुम अनजान हो
```

## How Safety Layer Works

1. **Input** → Text with potential profanity
2. **Detection** → Identifies offensive words using comprehensive wordlists
3. **Replacement** → Replaces with appropriate synonyms or masks with asterisks
4. **Output** → Clean, safe text ready for distribution

## Supported Languages

| Language | Code | Profanity Detection | Synonym Replacement |
|----------|------|---------------------|---------------------|
| English  | `en` | ✅ | ✅ |
| Hindi    | `hi` | ✅ | ✅ |
| Tamil    | `ta` | ✅ | ✅ |
| Telugu   | `te` | ✅ | ✅ |

## Integration Points

The safety layer is integrated at these critical points:

1. **Translation Output** → Filters translated text before returning
2. **TTS Input** (future) → Ensures clean audio generation
3. **API Responses** (future) → All outbound content is filtered

## Next Steps

- [ ] Add actual translation API integration
- [ ] Implement text-to-speech with safety filtering
- [ ] Add speech-to-text module
- [ ] Create REST API endpoints
- [ ] Add more comprehensive test coverage

## Contributing

This is an SIH 2025 project. For questions or contributions, please contact the team.

## License

MIT License

---

**Built with ❤️ for SIH 2025**
