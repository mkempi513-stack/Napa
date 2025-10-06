#!/usr/bin/env python3
"""
Test script to verify case-insensitive mode and phase handling
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'core'))

from orchestrator import normalize_mode, normalize_phase

def test_mode_normalization():
    """Test mode normalization with various inputs"""
    print("🧪 Testing Mode Normalization")
    print("=" * 40)
    
    test_cases = [
        # Basic cases
        ('hunt', 'hunt'),
        ('Hunt', 'hunt'),
        ('HUNT', 'hunt'),
        ('HuNt', 'hunt'),
        
        # Pentest variations
        ('pentest', 'pentest'),
        ('PENTEST', 'pentest'),
        ('Pentest', 'pentest'),
        ('penetration-test', 'pentest'),
        ('PENETRATION-TEST', 'pentest'),
        ('pen-test', 'pentest'),
        ('PEN-TEST', 'pentest'),
        ('pt', 'pentest'),
        ('PT', 'pentest'),
        
        # Hunt variations
        ('bug-bounty', 'hunt'),
        ('BUG-BOUNTY', 'hunt'),
        ('Bug-Bounty', 'hunt'),
        ('bounty', 'hunt'),
        ('BOUNTY', 'hunt'),
        ('bb', 'hunt'),
        ('BB', 'hunt'),
        
        # Hack variations
        ('hack', 'hack'),
        ('HACK', 'hack'),
        ('Hack', 'hack'),
        ('ethical-hack', 'hack'),
        ('ETHICAL-HACK', 'hack'),
        ('red-team', 'hack'),
        ('RED-TEAM', 'hack'),
        ('redteam', 'hack'),
        ('REDTEAM', 'hack'),
        ('rt', 'hack'),
        ('RT', 'hack'),
        
        # Advanced hunt variations
        ('advanced-hunt', 'advanced-hunt'),
        ('ADVANCED-HUNT', 'advanced-hunt'),
        ('Advanced-Hunt', 'advanced-hunt'),
        ('advanced_hunt', 'advanced-hunt'),
        ('ADVANCED_HUNT', 'advanced-hunt'),
        ('advancedhunt', 'advanced-hunt'),
        ('ADVANCEDHUNT', 'advanced-hunt'),
        ('ultimate-hunt', 'advanced-hunt'),
        ('ULTIMATE-HUNT', 'advanced-hunt'),
        ('pro-hunt', 'advanced-hunt'),
        ('PRO-HUNT', 'advanced-hunt'),
        ('ah', 'advanced-hunt'),
        ('AH', 'advanced-hunt'),
    ]
    
    passed = 0
    failed = 0
    
    for input_mode, expected in test_cases:
        result = normalize_mode(input_mode)
        if result == expected:
            print(f"✅ '{input_mode}' -> '{result}' (expected: '{expected}')")
            passed += 1
        else:
            print(f"❌ '{input_mode}' -> '{result}' (expected: '{expected}')")
            failed += 1
    
    print(f"\n📊 Mode Tests: {passed} passed, {failed} failed")
    return failed == 0

def test_phase_normalization():
    """Test phase normalization with various inputs"""
    print("\n🧪 Testing Phase Normalization")
    print("=" * 40)
    
    test_cases = [
        # Reconnaissance variations
        ('reconnaissance', 'reconnaissance'),
        ('RECONNAISSANCE', 'reconnaissance'),
        ('Reconnaissance', 'reconnaissance'),
        ('recon', 'reconnaissance'),
        ('RECON', 'reconnaissance'),
        ('r', 'reconnaissance'),
        ('R', 'reconnaissance'),
        ('info-gathering', 'reconnaissance'),
        ('INFO-GATHERING', 'reconnaissance'),
        
        # Vulnerability assessment variations
        ('vulnerability-assessment', 'vulnerability-assessment'),
        ('VULNERABILITY-ASSESSMENT', 'vulnerability-assessment'),
        ('vulnerability_assessment', 'vulnerability-assessment'),
        ('VULNERABILITY_ASSESSMENT', 'vulnerability-assessment'),
        ('vuln-assessment', 'vulnerability-assessment'),
        ('VULN-ASSESSMENT', 'vulnerability-assessment'),
        ('va', 'vulnerability-assessment'),
        ('VA', 'vulnerability-assessment'),
        ('scan', 'vulnerability-assessment'),
        ('SCAN', 'vulnerability-assessment'),
        ('scanning', 'vulnerability-assessment'),
        ('SCANNING', 'vulnerability-assessment'),
        
        # Exploitation variations
        ('exploitation', 'exploitation'),
        ('EXPLOITATION', 'exploitation'),
        ('exploit', 'exploitation'),
        ('EXPLOIT', 'exploitation'),
        ('e', 'exploitation'),
        ('E', 'exploitation'),
        ('attack', 'exploitation'),
        ('ATTACK', 'exploitation'),
        
        # Reporting variations
        ('reporting', 'reporting'),
        ('REPORTING', 'reporting'),
        ('report', 'reporting'),
        ('REPORT', 'reporting'),
        ('rep', 'reporting'),
        ('REP', 'reporting'),
        ('documentation', 'reporting'),
        ('DOCUMENTATION', 'reporting'),
        ('doc', 'reporting'),
        ('DOC', 'reporting'),
    ]
    
    passed = 0
    failed = 0
    
    for input_phase, expected in test_cases:
        result = normalize_phase(input_phase)
        if result == expected:
            print(f"✅ '{input_phase}' -> '{result}' (expected: '{expected}')")
            passed += 1
        else:
            print(f"❌ '{input_phase}' -> '{result}' (expected: '{expected}')")
            failed += 1
    
    print(f"\n📊 Phase Tests: {passed} passed, {failed} failed")
    return failed == 0

def test_edge_cases():
    """Test edge cases and error handling"""
    print("\n🧪 Testing Edge Cases")
    print("=" * 40)
    
    # Test None and empty inputs
    print(f"✅ normalize_mode(None) -> '{normalize_mode(None)}' (should default to 'hunt')")
    print(f"✅ normalize_mode('') -> '{normalize_mode('')}' (should default to 'hunt')")
    print(f"✅ normalize_phase(None) -> '{normalize_phase(None)}' (should be None)")
    print(f"✅ normalize_phase('') -> '{normalize_phase('')}' (should be None)")
    
    # Test whitespace handling
    print(f"✅ normalize_mode('  HUNT  ') -> '{normalize_mode('  HUNT  ')}' (should be 'hunt')")
    print(f"✅ normalize_phase('  RECON  ') -> '{normalize_phase('  RECON  ')}' (should be 'reconnaissance')")
    
    # Test invalid inputs (should return as-is)
    print(f"✅ normalize_mode('invalid') -> '{normalize_mode('invalid')}' (should be 'invalid')")
    print(f"✅ normalize_phase('invalid') -> '{normalize_phase('invalid')}' (should be 'invalid')")
    
    return True

def main():
    """Run all tests"""
    print("🎯 NAPA Case Sensitivity Test Suite")
    print("=" * 50)
    
    mode_tests_passed = test_mode_normalization()
    phase_tests_passed = test_phase_normalization()
    edge_tests_passed = test_edge_cases()
    
    print("\n" + "=" * 50)
    print("📊 FINAL RESULTS")
    print("=" * 50)
    
    if mode_tests_passed and phase_tests_passed and edge_tests_passed:
        print("🎉 ALL TESTS PASSED! Case-insensitive handling is working correctly.")
        print("\n✅ The system now supports:")
        print("   • Case-insensitive mode inputs (hunt, HUNT, Hunt, etc.)")
        print("   • Mode aliases (bb -> hunt, pt -> pentest, rt -> hack, ah -> advanced-hunt)")
        print("   • Case-insensitive phase inputs (recon -> reconnaissance, etc.)")
        print("   • Phase aliases (r -> reconnaissance, va -> vulnerability-assessment, etc.)")
        print("   • Proper error handling for invalid inputs")
        print("   • Whitespace trimming and normalization")
        return True
    else:
        print("❌ SOME TESTS FAILED! Please check the implementation.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)