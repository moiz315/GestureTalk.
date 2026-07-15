"""
════════════════════════════════════════════════════════════════════════════════
  GestureTalk - GESTURE PRACTICE GUIDE
  For Pakistani Users - اردو میں سمجھیں
════════════════════════════════════════════════════════════════════════════════

آپ کے پاس 15 gestures ہیں۔ یہ guide آپ کو سکھائے گا کہ ہر gesture کیسے کریں۔

"""

GESTURS_WITH_DETAILS = {
    1: {
        "name": "HELLO",
        "videos": 13,
        "urdu": "السلام علیکم / نمسکار",
        "description": "Hand wave side to side greeting",
        "how_to": [
            "✓ Raise one hand to shoulder level",
            "✓ Wave hand left and right (not too fast)",
            "✓ Keep fingers together naturally",
            "✓ Repeat 3-5 times slowly",
        ],
        "tips": [
            "Not too fast - let the camera see each frame clearly",
            "Wave from the side, not up and down",
            "Hand should be visible and clear",
        ],
        "similar_to": "BYE (but BYE is also acceptable as hello in many regions)"
    },
    
    2: {
        "name": "THANK YOU",
        "videos": 14,
        "urdu": "شکریہ / دھن্यواد",
        "description": "Place both hands on chest and move forward",
        "how_to": [
            "✓ Bring both hands to chest (palms facing inward)",
            "✓ Move hands forward together slightly",
            "✓ Slight bow gesture (optional)",
            "✓ Return hands to rest position",
        ],
        "tips": [
            "Both hands should move together",
            "Clear chest-to-forward motion is important",
            "This is a respectful gesture",
        ],
        "similar_to": "PLEASE, SORRY"
    },
    
    3: {
        "name": "HELP",
        "videos": 22,
        "urdu": "مدد / سہائتہ",
        "description": "Raise hand up or cross both hands",
        "how_to": [
            "✓ Raise one or both hands upward",
            "✓ Or cross both hands in front of body",
            "✓ Make urgent, seeking motion",
            "✓ Can also wave hands back and forth",
        ],
        "tips": [
            "This shows need/urgency",
            "Raise hands from waist to shoulder or higher",
            "Move can be quick and repeated",
        ],
        "similar_to": "HELLO (in some variations)"
    },
    
    4: {
        "name": "YES",
        "videos": 22,
        "urdu": "ہاں / جی",
        "description": "Nod head or move hand up-down",
        "how_to": [
            "✓ Nod head up and down (YES sign)",
            "✓ Or move one hand up and down",
            "✓ Thumbs up sign (vertical thumb)",
            "✓ Repeated nodding motion",
        ],
        "tips": [
            "Up-down motion is key (not side to side)",
            "Clear nod visible in video",
            "Can use thumbs up instead",
        ],
        "similar_to": "GOOD (thumbs up is sometimes similar)"
    },
    
    5: {
        "name": "NO",
        "videos": 22,
        "urdu": "نہیں / ناہی",
        "description": "Shake hand left-right or wave hand negatively",
        "how_to": [
            "✓ Shake head left and right (NO sign)",
            "✓ Or shake one hand left and right",
            "✓ Can use index and middle finger crossed (NO sign)",
            "✓ Repeated left-right motion",
        ],
        "tips": [
            "LEFT-RIGHT motion (opposite of YES)",
            "Clear side-to-side movement",
            "More repetitions help recognition",
        ],
        "similar_to": "BAD (sometimes both use negative motion)"
    },
    
    6: {
        "name": "WATER",
        "videos": 17,
        "urdu": "پانی",
        "description": "Show glass/cup sign or pinch fingers",
        "how_to": [
            "✓ Make cup shape with hand (fingers curved together)",
            "✓ Bring to mouth like drinking",
            "✓ Or pinch thumb and fingers (small amount)",
            "✓ Repeat drinking motion",
        ],
        "tips": [
            "Cup shape is important",
            "Bring hand to face/mouth area",
            "Should show drinking action clearly",
        ],
        "similar_to": "FOOD (both are about consumption)"
    },
    
    7: {
        "name": "FOOD",
        "videos": 12,
        "urdu": "کھانا",
        "description": "Point to mouth or pretend eating",
        "how_to": [
            "✓ Point fingers to mouth/lips",
            "✓ Or bring hand to mouth like eating",
            "✓ Slight chewing motion (optional)",
            "✓ Can use both hands",
        ],
        "tips": [
            "Hand close to face/mouth is key",
            "Should show eating/consumption action",
            "This is WEAK - practice slowly and clearly",
        ],
        "similar_to": "WATER (both involve mouth)"
    },
    
    8: {
        "name": "DOCTOR",
        "videos": 19,
        "urdu": "ڈاکٹر",
        "description": "Extend arm like checking blood pressure",
        "how_to": [
            "✓ Extend one arm outward",
            "✓ Other hand checks arm like BP measurement",
            "✓ Or point like examining patient",
            "✓ Clear hand-on-arm motion",
        ],
        "tips": [
            "Medical/checking action is important",
            "One hand extended, other examines it",
            "Should show professional gesture",
        ],
        "similar_to": "HELP (both involve caring action)"
    },
    
    9: {
        "name": "PLEASE",
        "videos": 15,
        "urdu": "براہ کرم",
        "description": "Put hand on chest respectfully",
        "how_to": [
            "✓ Place one or both hands on chest",
            "✓ Slight bow gesture",
            "✓ Look downward respectfully",
            "✓ Hand movement forward slightly",
        ],
        "tips": [
            "Shows respectful request",
            "Chest to forward motion",
            "Similar to THANK YOU but more emphatic",
        ],
        "similar_to": "THANK YOU, SORRY"
    },
    
    10: {
        "name": "SORRY",
        "videos": 14,
        "urdu": "معافی / خیر مقدم",
        "description": "Put hand on chest or bow slightly",
        "how_to": [
            "✓ Hand on chest (over heart)",
            "✓ Slight bow of head/body",
            "✓ Apologetic facial expression",
            "✓ Can shake head slightly (regret)",
        ],
        "tips": [
            "Shows remorse/apology",
            "Chest placement important",
            "Respectful, slower movement",
        ],
        "similar_to": "THANK YOU, PLEASE"
    },
    
    11: {
        "name": "GOOD",
        "videos": 16,
        "urdu": "اچھا / بہترین",
        "description": "Thumbs up or show OK sign",
        "how_to": [
            "✓ Raise thumb upward (THUMBS UP)",
            "✓ Or make OK sign (thumb+fingers circle)",
            "✓ Keep hand visible and clear",
            "✓ Can nod head (YES + GOOD)",
        ],
        "tips": [
            "Thumbs UP is the main sign",
            "Thumb pointing upward clearly",
            "Universal positive gesture",
        ],
        "similar_to": "YES (both positive)"
    },
    
    12: {
        "name": "BAD",
        "videos": 16,
        "urdu": "برا / خراب",
        "description": "Thumbs down or shake hand negatively",
        "how_to": [
            "✓ Thumb pointing downward (THUMBS DOWN)",
            "✓ Or shake hand left-right (NO motion)",
            "✓ Frowning facial expression (helps)",
            "✓ Keep motion clear and deliberate",
        ],
        "tips": [
            "Opposite of GOOD (thumbs DOWN)",
            "Clear downward thumb motion",
            "Negative gesture",
        ],
        "similar_to": "NO (both negative)"
    },
    
    13: {
        "name": "NAME",
        "videos": 16,
        "urdu": "نام / پہچان",
        "description": "Point to yourself or spell in air",
        "how_to": [
            "✓ Point to yourself (chest/face)",
            "✓ Or make writing motion (spell name)",
            "✓ Or use hand gestures to indicate self",
            "✓ Can spell letters in air (optional)",
        ],
        "tips": [
            "Self-reference is key",
            "Point to own body",
            "Can be slow and deliberate",
        ],
        "similar_to": "Unique gesture"
    },
    
    14: {
        "name": "WHERE",
        "videos": 15,
        "urdu": "کہاں",
        "description": "Look around or point in direction",
        "how_to": [
            "✓ Look left, right, around (question gesture)",
            "✓ Hand point in questioning motion",
            "✓ Raised eyebrows (questioning look)",
            "✓ Turning head side to side",
        ],
        "tips": [
            "Shows confusion/question",
            "Looking around is important",
            "Hand pointing helps",
        ],
        "similar_to": "HELP (both show need/question)"
    },
    
    15: {
        "name": "TOILET",
        "videos": 13,
        "urdu": "واش روم / سر چہ",
        "description": "Point downward or indicate bathroom",
        "how_to": [
            "✓ Point downward (down to bathroom)",
            "✓ Or hand gesture indicating inside/go",
            "✓ Can have urgent/pressing motion",
            "✓ Repeated pointing",
        ],
        "tips": [
            "WEAK - needs careful practice",
            "Downward pointing is important",
            "Urgent motion helps differentiate",
        ],
        "similar_to": "Unique gesture"
    },
}


def print_guide():
    """Print detailed gesture guide"""
    
    print("\n" + "="*80)
    print("  GestureTalk - GESTURE PRACTICE GUIDE (اردو ہدایات)")
    print("="*80)
    
    print("\n📌 WEAK GESTURES (ضروری ہے کہ احتیاط سے کریں):")
    print("   • FOOD (12 videos) - mouth/eating motion is CRITICAL")
    print("   • HELLO (13 videos) - steady wave side-to-side")
    print("   • TOILET (13 videos) - downward pointing IMPORTANT")
    print("   • SORRY (14 videos) - respectful chest gesture")
    print("   • THANK YOU (14 videos) - chest-forward motion\n")
    
    print("="*80)
    print("\n")
    
    for num in range(1, 16):
        g = GESTURS_WITH_DETAILS[num]
        print(f"\n{'─'*80}")
        print(f"  #{num:2d}. {g['name']:<15} ({g['videos']} videos)")
        print(f"       {g['urdu']}")
        print(f"{'─'*80}")
        
        print(f"\n  📖 What it means:\n     {g['description']}\n")
        
        print(f"  ✅ How to do it:")
        for step in g['how_to']:
            print(f"     {step}")
        
        print(f"\n  💡 Tips for recognition:")
        for tip in g['tips']:
            print(f"     • {tip}")
        
        if g['similar_to']:
            print(f"\n  ⚠️  Similar to: {g['similar_to']}")


def print_quick_reference():
    """Quick reference table"""
    
    print("\n" + "="*80)
    print("  QUICK REFERENCE - All 15 Gestures")
    print("="*80 + "\n")
    
    print(f"{'#':<3} {'GESTURE':<18} {'VIDEOS':<8} {'DESCRIPTION':<50}")
    print("-" * 80)
    
    for num in range(1, 16):
        g = GESTURS_WITH_DETAILS[num]
        status = "(WEAK)" if g['videos'] < 15 else ""
        
        print(f"{num:<3} {g['name']:<18} {g['videos']:<8} {g['description']:<50} {status}")


def main():
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "quick":
            print_quick_reference()
            return
    
    print_guide()
    
    print("\n\n" + "="*80)
    print("  PRACTICE TIPS (عملی مشورے)")
    print("="*80)
    
    print("""
1. CLEAR MOTION - Motion should be clear and visible
   ✓ Slow down your movements
   ✓ Make sure full hand/body is in frame
   ✓ Repeat motion 2-3 times per gesture

2. LIGHTING - Good lighting is essential
   ✓ Face towards light source
   ✓ Avoid backlighting
   ✓ Clear shadows on hands

3. CAMERA POSITION - Webcam should see your full body
   ✓ Hands fully visible
   ✓ Not too close, not too far
   ✓ Center yourself in frame

4. PRACTICE WEAK GESTURES FIRST
   ✓ FOOD - eat motion from mouth down
   ✓ HELLO - side-to-side wave only
   ✓ TOILET - point down motion
   
5. DIFFERENCE BETWEEN SIMILAR GESTURES
   ✓ YES (up-down nod) vs NO (left-right shake)
   ✓ GOOD (thumbs UP) vs BAD (thumbs DOWN)
   ✓ HELLO (wave) vs HELP (raise hand)
   ✓ THANK YOU (respectful) vs PLEASE (asking)

6. TEST WITH run.py
   ✓ Show gesture for 3-5 seconds
   ✓ Wait for detection (should be 5-8 sec now with new settings)
   ✓ Check if correct in history panel on right
   ✓ If wrong, check the tips and practice more

════════════════════════════════════════════════════════════════════════════════
  To start: python run.py
  To prepare models: python train/preprocess.py && python train/train.py
════════════════════════════════════════════════════════════════════════════════
    """)


if __name__ == "__main__":
    main()
