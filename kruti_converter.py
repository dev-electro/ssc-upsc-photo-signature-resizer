def kruti_to_unicode(kruti_text):
    """
    Simple function to fix common Kruti Dev font encoding issues.
    Useful for Govt Clerks and Typists converting legacy documents.
    """
    # Partial mapping for demonstration (Full mapping is complex)
    mapping = {
        'k': 'क', 'K': 'क्', 'i': 'ि', 'I': 'ी', 'A': 'ा',
        'j': 'र', 'Q': 'फ', 'D': '्', 'L': 'स', 'E': 'म'
    }
    
    unicode_text = ""
    for char in kruti_text:
        unicode_text += mapping.get(char, char)
        
    return unicode_text

if __name__ == "__main__":
    sample = "kL" # 'कस'
    print(f"Original (Kruti): {sample}")
    print(f"Converted (Unicode): {kruti_to_unicode(sample)}")
    print("\n For full document conversion (PDF/Word), go here: https://docset.in/tools/hindi-font-converter")
