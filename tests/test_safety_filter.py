"""
Test suite for safety filter module.

Run with: python -m pytest tests/test_safety_filter.py
Or manually: python tests/test_safety_filter.py
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from modules.safety_filter import SafetyFilter, filter_text


def test_english_filtering():
    """Test English profanity filtering"""
    print("\n" + "="*70)
    print("TEST: English Filtering")
    print("="*70)
    
    filter = SafetyFilter(language='en')
    
    tests = [
        ("This is stupid", "This is unwise"),
        ("You're an idiot", "You're an inexperienced person"),
        ("Clean text here", "Clean text here"),
    ]
    
    for original, expected_contains in tests:
        result = filter.filter(original)
        print(f"\nInput:    {original}")
        print(f"Output:   {result}")
        print(f"Status:   {'✅ PASS' if 'stupid' not in result.lower() and 'idiot' not in result.lower() else '❌ FAIL'}")


def test_hindi_filtering():
    """Test Hindi profanity filtering"""
    print("\n" + "="*70)
    print("TEST: Hindi Filtering")
    print("="*70)
    
    filter = SafetyFilter(language='hi')
    
    tests = [
        "तुम बेवकूफ हो",
        "This is bewakoof idea",
        "यह एक साफ वाक्य है",
    ]
    
    for text in tests:
        result = filter.filter_detailed(text)
        print(f"\nInput:           {result.original_text}")
        print(f"Output:          {result.cleaned_text}")
        print(f"Words found:     {result.profane_words}")
        print(f"Replacements:    {result.replacements}")
        print(f"Status:          {'✅ FILTERED' if result.profane_words else '✅ CLEAN'}")


def test_auto_detection():
    """Test automatic language detection"""
    print("\n" + "="*70)
    print("TEST: Auto Language Detection")
    print("="*70)
    
    filter = SafetyFilter(auto_detect=True)
    
    tests = [
        ("This is stupid", "en"),
        ("तुम बेवकूफ हो", "hi"),
        ("நீ முட்டாள்", "ta"),
        ("నువ్వు మూర్ఖుడు", "te"),
    ]
    
    for text, expected_lang in tests:
        result = filter.filter_detailed(text)
        detected = result.detected_language
        print(f"\nText:             {text}")
        print(f"Detected Lang:    {detected}")
        print(f"Expected Lang:    {expected_lang}")
        print(f"Status:           {'✅ CORRECT' if detected == expected_lang else '❌ WRONG'}")


def test_quick_function():
    """Test quick filter_text function"""
    print("\n" + "="*70)
    print("TEST: Quick Filter Function")
    print("="*70)
    
    result = filter_text("You stupid idiot!", language='en')
    print(f"\nInput:    You stupid idiot!")
    print(f"Output:   {result}")
    print(f"Status:   {'✅ PASS' if 'stupid' not in result.lower() else '❌ FAIL'}")


def run_all_tests():
    """Run all test suites"""
    print("\n" + "#"*70)
    print("#" + " "*20 + "SAFETY FILTER TEST SUITE" + " "*25 + "#")
    print("#"*70)
    
    test_english_filtering()
    test_hindi_filtering()
    test_auto_detection()
    test_quick_function()
    
    print("\n" + "="*70)
    print("ALL TESTS COMPLETED")
    print("="*70 + "\n")


if __name__ == '__main__':
    run_all_tests()
