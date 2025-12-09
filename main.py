"""
Main pipeline for Content Localization Engine with Safety Layer.

This demonstrates the integration of safety filtering in the translation pipeline.

Usage:
    python main.py
"""

from modules.translator import Translator
from modules.safety_filter import SafetyFilter


def process_content(text: str, source_lang: str, target_lang: str) -> str:
    """
    Main content processing pipeline with integrated safety filtering.
    
    Args:
        text: Input text to process
        source_lang: Source language code
        target_lang: Target language code
    
    Returns:
        Processed and filtered text
    """
    # Initialize translator with safety filtering enabled
    translator = Translator(
        source_lang=source_lang,
        target_lang=target_lang,
        enable_safety=True  # Safety filter is ON by default
    )
    
    # Translate and filter in one step
    safe_output = translator.translate(text)
    
    return safe_output


def demo():
    """Demo of the content localization engine"""
    print("="*70)
    print(" "*15 + "CONTENT LOCALIZATION ENGINE DEMO")
    print("="*70)
    
    # Example 1: English text with profanity
    print("\n[Example 1: English Text]")
    input_text = "This is a stupid idea and you're an idiot!"
    output = process_content(input_text, 'en', 'en')
    print(f"Input:  {input_text}")
    print(f"Output: {output}")
    
    # Example 2: Hindi text with profanity
    print("\n[Example 2: Hindi Text]")
    input_text = "तुम बेवकूफ हो और गधा भी"
    output = process_content(input_text, 'hi', 'hi')
    print(f"Input:  {input_text}")
    print(f"Output: {output}")
    
    # Example 3: Clean text (no filtering needed)
    print("\n[Example 3: Clean Text]")
    input_text = "This is a wonderful project for SIH 2025"
    output = process_content(input_text, 'en', 'en')
    print(f"Input:  {input_text}")
    print(f"Output: {output}")
    
    print("\n" + "="*70)
    print(" "*20 + "Demo Complete!")
    print("="*70 + "\n")


if __name__ == '__main__':
    demo()
