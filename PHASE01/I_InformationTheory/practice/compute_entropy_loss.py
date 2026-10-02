"""
Question
    A model outputs logits [5.0, 2.0, 0.5] for a sample with true class 1.
    Compute the cross-entropy loss by hand, then verify with your
    cross_entropy_loss function.
    What logits would give zero loss?
"""
import sys
sys.path.append(r"E:\ML\PHASE01\I_InformationTheory\core")

from cross_entropy_loss import cross_entropy_loss

if __name__=="__main__":
    model_outputs = [5.0, 2.0, 0.5] 
    true_class = 1
