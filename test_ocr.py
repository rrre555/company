import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

from ocr import OCREngine, find_and_click

print("="*60)
print("OCR SKILL TEST - Finding '播放' or 'Play' button")
print("="*60)

# Initialize OCR
print("\n[Step 1] Initializing OCR engine...")
ocr = OCREngine()
print("[OK] OCR ready")

# Read screen text
print("\n[Step 2] Reading screen text...")
results = ocr.read_screen()

print(f"\n[Step 3] Found {len(results)} text regions:")
for i, (text, conf, bbox) in enumerate(results[:15], 1):
    print(f"  {i}. '{text}' (confidence: {conf:.2f})")

# Look for play button text
print("\n[Step 4] Looking for play-related text...")
play_keywords = ['播放', 'Play', '暂停', 'Pause', '▶', '⏸']
found_play = False

for keyword in play_keywords:
    matches = ocr.find_text(keyword, results)
    if matches:
        for x, y, conf, text in matches:
            print(f"  [FOUND] '{text}' at ({int(x)}, {int(y)}) conf={conf:.2f}")
            found_play = True

if not found_play:
    print("  [NOT FOUND] No play button text found")
    print("  [TIP] Make sure QiShui music is visible on screen")

print("\n" + "="*60)
print("OCR test complete!")
print("="*60)
