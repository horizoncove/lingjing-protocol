import re

def extract_text(file_path):
    with open(file_path, 'rb') as f:
        content = f.read()
    
    # Try common encodings
    for encoding in ['utf-8', 'utf-16', 'gbk']:
        try:
            text = content.decode(encoding, errors='ignore')
            # Extract strings that look like Chinese characters or relevant keywords
            # Chinese range: \u4e00-\u9fa5
            chinese_parts = re.findall(r'[\u4e00-\u9fa5\w\s.,!?-]{5,}', text)
            if chinese_parts:
                print(f"--- Encoding: {encoding} ---")
                print('\n'.join(chinese_parts[:100]))
        except Exception as e:
            print(f"Error with {encoding}: {e}")

if __name__ == "__main__":
    extract_text(r"D:/Daoist/道家法事广告素材分析报告.pdf")