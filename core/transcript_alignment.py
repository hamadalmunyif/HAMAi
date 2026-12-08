"""Compare ASR tokens to owner-approved lyrics without modifying the source."""
import re
from difflib import SequenceMatcher
def normalize(s):
    return re.sub(r"[\u064b-\u065f\u0670]","",s).translate(str.maketrans("أإآى","اااي"))
def compare(reference, observed):
    a=normalize(reference).split()
    b=normalize(observed).split()
    return [{"operation":op,"reference":a[i:j],"observed":b[k:l]} for op,i,j,k,l in SequenceMatcher(None,a,b,autojunk=False).get_opcodes()]
