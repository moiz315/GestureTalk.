"""
GestureTalk - Gesture Confusion Matrix
Shows which gestures are similar and need careful practice
"""

GESTURE_CONFUSION = {
    "HELLO": {
        "description": "Wave hand side-to-side",
        "key_feature": "LEFT-RIGHT motion (wave)",
        "similar_to": ["HELP (both involve hand motion)", "NO (also left-right but different)"],
        "confusion_risk": "⚠️ MEDIUM - watch for HELP",
        "tips": [
            "✓ Slow side-to-side wave",
            "✓ Wave from elbow/shoulder",
            "✓ Keep it steady and clear",
            "✗ Don't do rapid movements",
            "✗ Don't mix with HELP (raise hand)"
        ]
    },
    
    "HELP": {
        "description": "Raise hand up or cross both hands",
        "key_feature": "UPWARD raising motion",
        "similar_to": ["HELLO (both involve hands)", "YES (both involve raising)"],
        "confusion_risk": "⚠️ MEDIUM - watch for HELLO",
        "tips": [
            "✓ Raise hand upward to shoulder/above head",
            "✓ Can cross both hands",
            "✓ Urgent/seeking motion",
            "✗ Don't just wave (that's HELLO)",
            "✗ Don't nod (that's YES)"
        ]
    },
    
    "YES": {
        "description": "Nod head up-down",
        "key_feature": "UP-DOWN motion (nodding)",
        "similar_to": ["NO (opposite motion)", "GOOD (thumbs up is similar positive)"],
        "confusion_risk": "🟢 LOW - distinctive up-down motion",
        "tips": [
            "✓ Clear up-down nod",
            "✓ Repeat nodding motion",
            "✓ Head nod is most distinctive",
            "✗ Don't do left-right (that's NO)",
            "✗ Don't do thumbs instead of nod"
        ]
    },
    
    "NO": {
        "description": "Shake head left-right",
        "key_feature": "LEFT-RIGHT motion (shaking)",
        "similar_to": ["YES (opposite motion)", "BAD (thumbs down is similar negative)"],
        "confusion_risk": "🟢 LOW - opposite of YES",
        "tips": [
            "✓ Clear left-right head shake",
            "✓ Repeat shaking motion",
            "✓ Opposite of nodding (YES)",
            "✗ Don't do up-down (that's YES)",
            "✗ Don't do fingers crossed unless clarifying"
        ]
    },
    
    "GOOD": {
        "description": "Thumbs up sign",
        "key_feature": "THUMB pointing UP",
        "similar_to": ["BAD (opposite - thumbs down)", "YES (both positive)"],
        "confusion_risk": "🟢 LOW - clear thumbs up",
        "tips": [
            "✓ Thumb clearly pointing UP",
            "✓ Fist with thumb extended upward",
            "✓ Visible and unmistakable",
            "✗ Don't point thumb down (that's BAD)",
            "✗ Don't just nod (that's YES)"
        ]
    },
    
    "BAD": {
        "description": "Thumbs down sign",
        "key_feature": "THUMB pointing DOWN",
        "similar_to": ["GOOD (opposite - thumbs up)", "NO (both negative)"],
        "confusion_risk": "🟢 LOW - clear thumbs down",
        "tips": [
            "✓ Thumb clearly pointing DOWN",
            "✓ Fist with thumb extended downward",
            "✓ Visible and unmistakable",
            "✗ Don't point thumb up (that's GOOD)",
            "✗ Don't do head shake (that's NO)"
        ]
    },
    
    "WATER": {
        "description": "Cup shape + drinking motion",
        "key_feature": "Cup shape HAND + MOUTH",
        "similar_to": ["FOOD (both involve mouth)", "NAME (different - points to self)"],
        "confusion_risk": "⚠️ MEDIUM - watch for FOOD",
        "tips": [
            "✓ Make cup shape with hand",
            "✓ Bring to mouth like drinking",
            "✓ Clear drinking/consuming motion",
            "✗ Don't just point at mouth (that's FOOD)",
            "✗ Don't use flat hand"
        ]
    },
    
    "FOOD": {
        "description": "Point to mouth or eating motion",
        "key_feature": "Hand to MOUTH + EATING",
        "similar_to": ["WATER (both involve mouth)", "NAME (different - points to self)"],
        "confusion_risk": "🔴 HIGH - easily confused with WATER",
        "tips": [
            "✓ Hand close to MOUTH/LIPS",
            "✓ Show eating/consumption",
            "✓ Bring hand to face area",
            "✓ **THIS IS WEAK - Practice slowly and clearly**",
            "✗ Don't make cup (that's WATER)",
            "✗ Don't point away from mouth"
        ]
    },
    
    "THANK YOU": {
        "description": "Chest-forward motion",
        "key_feature": "HANDS ON CHEST + MOVE FORWARD",
        "similar_to": ["PLEASE (similar gesture)", "SORRY (similar respectful gesture)"],
        "confusion_risk": "🟠 MEDIUM - watch for PLEASE/SORRY",
        "tips": [
            "✓ Both hands on chest",
            "✓ Move forward respectfully",
            "✓ Grateful expression",
            "✗ Don't make it too quick",
            "✗ Don't do only one hand"
        ]
    },
    
    "PLEASE": {
        "description": "Respectful chest gesture",
        "key_feature": "HAND ON CHEST + SLIGHT BOW",
        "similar_to": ["THANK YOU (similar motion)", "SORRY (also respectful)"],
        "confusion_risk": "🟠 MEDIUM - very similar to THANK YOU",
        "tips": [
            "✓ Hand on chest",
            "✓ Respectful gesture",
            "✓ More requesting, less grateful",
            "✗ Don't make too quick",
            "✗ Different from THANK YOU in intention"
        ]
    },
    
    "SORRY": {
        "description": "Chest gesture with bow",
        "key_feature": "HAND ON CHEST + APOLOGETIC",
        "similar_to": ["THANK YOU (similar gesture)", "PLEASE (similar respectful)"],
        "confusion_risk": "🟠 MEDIUM - very similar to THANK YOU",
        "tips": [
            "✓ Hand on chest over heart",
            "✓ Apologetic/remorseful expression",
            "✓ Slower, respectful motion",
            "✓ **THIS IS WEAK - Slow practice needed**",
            "✗ Don't confuse with THANK YOU"
        ]
    },
    
    "DOCTOR": {
        "description": "Arm extend + checking gesture",
        "key_feature": "ARM EXTENDED + OTHER ARM EXAMINES",
        "similar_to": ["HELP (both show care/need)", "NAME (both have distinct motions)"],
        "confusion_risk": "🟢 LOW - distinctive medical action",
        "tips": [
            "✓ Extend one arm",
            "✓ Other hand checks/examines it",
            "✓ Like blood pressure check",
            "✓ Professional gesture",
            "✗ Don't just raise hand (that's HELP)"
        ]
    },
    
    "NAME": {
        "description": "Point to yourself",
        "key_feature": "POINT TO OWN BODY/FACE",
        "similar_to": ["Unique gesture - not easily confused"],
        "confusion_risk": "🟢 LOW - self-reference is distinct",
        "tips": [
            "✓ Point to yourself",
            "✓ Can point to chest, face, or body",
            "✓ Can spell in air",
            "✗ Don't point away from yourself",
            "✗ Don't confuse with WHERE (looking around)"
        ]
    },
    
    "WHERE": {
        "description": "Look around / point direction",
        "key_feature": "LOOKING AROUND + QUESTIONING",
        "similar_to": ["HELP (both show need/questions)", "NAME (both have distinct motions)"],
        "confusion_risk": "⚠️ MEDIUM - watch for HELP",
        "tips": [
            "✓ Look left, right, around",
            "✓ Questioning expression",
            "✓ Hand pointing helps",
            "✗ Don't just point without looking",
            "✗ Don't raise hand high (that's HELP)"
        ]
    },
    
    "TOILET": {
        "description": "Point downward",
        "key_feature": "POINT DOWN + URGENCY",
        "similar_to": ["Mostly unique - downward point"],
        "confusion_risk": "🔴 HIGH - easily missed if not clear",
        "tips": [
            "✓ Point DOWNWARD clearly",
            "✓ Urgent/pressing motion",
            "✓ Repeat pointing down",
            "✓ **THIS IS WEAK - Practice clearly**",
            "✗ Don't point sideways",
            "✗ Don't do anything else"
        ]
    },
}


def print_confusion_guide():
    """Print gesture confusion guide"""
    print("\n" + "="*80)
    print("  GESTURE CONFUSION GUIDE - Learn to Differentiate")
    print("="*80 + "\n")
    
    # Print key distinctions
    print("🔴 MOST CONFUSING PAIRS (Practice these carefully!)\n")
    
    pairs = [
        ("HELLO (wave side)", "HELP (raise hand)", "HELLO is side-to-side, HELP is upward"),
        ("YES (up-down nod)", "NO (left-right shake)", "YES = up-down, NO = left-right (OPPOSITE!)"),
        ("GOOD (thumbs UP)", "BAD (thumbs DOWN)", "GOOD points up, BAD points down (OPPOSITE!)"),
        ("THANK YOU", "PLEASE", "Both chest gestures - THANK YOU is grateful, PLEASE is asking"),
        ("THANK YOU", "SORRY", "Both respectful - SORRY is more apologetic"),
        ("WATER (cup)", "FOOD (eating)", "WATER has cup shape, FOOD is eating motion from mouth"),
        ("TOILET (point down)", "All others", "TOILET is uniquely downward - most distinctive!"),
    ]
    
    for i, (g1, g2, diff) in enumerate(pairs, 1):
        print(f"{i}. {g1:<25} vs {g2:<25}")
        print(f"   → {diff}\n")
    
    print("\n" + "="*80)
    print("  DETAILED GESTURE BREAKDOWN")
    print("="*80 + "\n")
    
    for gesture, info in GESTURE_CONFUSION.items():
        print(f"\n{'─'*80}")
        print(f"  {gesture}")
        print(f"{'─'*80}")
        
        print(f"\n  📝 What it is: {info['description']}")
        print(f"  🔑 Key feature: {info['key_feature']}")
        print(f"  ⚠️  Risk level: {info['confusion_risk']}")
        
        if info['similar_to']:
            print(f"\n  Similar to:")
            for similar in info['similar_to']:
                print(f"    • {similar}")
        
        print(f"\n  Tips:")
        for tip in info['tips']:
            print(f"    {tip}")


def print_quick_difference_table():
    """Print quick reference for differences"""
    
    print("\n" + "="*80)
    print("  QUICK DIFFERENCE CHART")
    print("="*80 + "\n")
    
    print("UP-DOWN vs LEFT-RIGHT:")
    print("─" * 80)
    print(f"{'UP-DOWN (nose to chin):':<40} {'LEFT-RIGHT (ear to ear):':<40}")
    print(f"{'✓ YES (nod head)':<40} {'✓ NO (shake head)':<40}")
    print(f"{'✓ HELP (raise hand)':<40} {'✓ HELLO (wave hand)':<40}")
    print(f"{'✓ THUMBS UP (good)':<40} {'✓ THUMBS DOWN (bad)':<40}")
    
    print("\n\nCHEST GESTURES:")
    print("─" * 80)
    print(f"{'THANK YOU:':<40} {'PLEASE:':<40}")
    print(f"{'Both hands on chest':<40} {'Hand on chest':<40}")
    print(f"{'Grateful expression':<40} {'Respectful/asking':<40}")
    print(f"{'Move forward':<40} {'Slight bow':<40}")
    
    print(f"\n{'SORRY:':<80}")
    print(f"{'Hand on chest, apologetic, remorseful':<80}")
    
    print("\n\nMOUTH-RELATED GESTURES:")
    print("─" * 80)
    print(f"{'WATER:':<40} {'FOOD:':<40}")
    print(f"{'Cup shape hand':<40} {'Hand to MOUTH':<40}")
    print(f"{'Drinking motion':<40} {'Eating motion':<40}")
    print(f"{'Cup visible':<40} {'MOUTH IS CRITICAL':<40}")
    
    print("\n\nSELF-REFERENCE & LOCATION:")
    print("─" * 80)
    print(f"{'NAME:':<40} {'WHERE:':<40}")
    print(f"{'Point to SELF':<40} {'Look AROUND':<40}")
    print(f"{'Chest/face/body':<40} {'Questioning gesture':<40}")
    print(f"{'Self identification':<40} {'Location/direction search':<40}")
    
    print("\n" + "="*80)


if __name__ == "__main__":
    print("\nGestureTalk - Gesture Confusion Reference\n")
    print("1. Detailed breakdown")
    print("2. Quick difference chart")
    print("\nSelect (1 or 2): ", end="")
    
    choice = input().strip()
    
    if choice == "1":
        print_confusion_guide()
    elif choice == "2":
        print_quick_difference_table()
    else:
        print("Invalid choice")
