"""
Question
    Compute the entropy of the English alphabet assuming uniform
    distribution (26 letters).
    Then estimate it using actual letter frequencies.
    Which is higher and why?
"""
import sys
sys.path.append(r"E:\ML\PHASE01\I_InformationTheory\core")

from entropy import entropy

if __name__ == "__main__":
    letter_freq = {
        'a': 8.167, 'b': 1.492, 'c': 2.782, 'd': 4.253, 'e': 12.702,
        'f': 2.228, 'g': 2.015, 'h': 6.094, 'i': 6.966, 'j': 0.153,
        'k': 0.772, 'l': 4.025, 'm': 2.406, 'n': 6.749, 'o': 7.507,
        'p': 1.929, 'q': 0.095, 'r': 5.987, 's': 6.327, 't': 9.056,
        'u': 2.758, 'v': 0.978, 'w': 2.360, 'x': 0.150, 'y': 1.974,
        'z': 0.074
        }
    
    uniform_probs = 26*[1/26]
    
    total = sum(letter_freq.values())
    actual_probs = [v/total for v in letter_freq.values()]
    actual_entropy = entropy(probs=actual_probs)
    
    print(f"Uniform entropy: {entropy(probs=uniform_probs)}")
    print(f"Actual Entropy: {entropy(probs=actual_probs)}")
