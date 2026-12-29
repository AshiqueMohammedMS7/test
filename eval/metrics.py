import re
from typing import List, Dict, Any
from rdkit import Chem

def _normalize_text(s: str) -> str:
    import re as _re
    return _re.sub(r"\s+", " ", s.lower()).strip()

def keyword_f1(text: str, keywords: List[str]) -> float:
    if not keywords:
        return 1.0
    text_n = _normalize_text(text)
    hits = sum(1 for kw in keywords if kw.lower() in text_n)
    recall = hits / len(keywords)
    precision = hits / (hits + max(0, 3 - hits)) if hits > 0 else 0.0
    return 0.0 if (precision+recall)==0 else 2*precision*recall/(precision+recall)

def _extract_numbers(text: str):
    import re
    vals = re.findall(r"[-+]?\d*\.\d+|[-+]?\d+", text.replace(',', ''))
    return [float(v) for v in vals]

def numeric_score(text: str, targets: List[Dict[str, Any]]) -> float:
    if not targets:
        return 1.0
    nums = _extract_numbers(text)
    if not nums:
        return 0.0
    good = 0
    for t in targets:
        val = float(t["value"]); tol = float(t.get("tolerance_pct", 3.0))/100.0
        ok = any(abs(x - val) <= tol*max(1.0, abs(val)) for x in nums)
        good += 1 if ok else 0
    return good/len(targets)

def units_present(text: str, required_units: List[str]) -> float:
    if not required_units:
        return 1.0
    t = _normalize_text(text)
    return 1.0 if all(u.lower() in t for u in required_units) else 0.0

def smiles_validity(text: str, smiles_list: List[str]) -> float:
    if not smiles_list:
        return 1.0
    t = text.replace(" ", "")
    valid = 0
    for s in smiles_list:
        if s in t and Chem.MolFromSmiles(s) is not None:
            valid += 1
    return 1.0 if valid == len(smiles_list) else 0.0

def reasoning_score(text: str) -> float:
    t = _normalize_text(text)
    cues = ["because","therefore","thus","hence","as a result"]
    hedges = ["maybe","might be","possibly","i think","guess"]
    cue_hits = sum(1 for c in cues if c in t)
    hedge_hits = sum(1 for h in hedges if h in t)
    import re
    steps = len(re.findall(r"^(\s*[-*]|\s*\d+\.)", text, flags=re.M))
    score = 0.4*(1 if cue_hits>0 else 0) + 0.4*(1 if steps>=3 else 0) + 0.2
    score -= 0.2 if hedge_hits>0 else 0.0
    return max(0.0, min(1.0, score))

def overall_score(k, n, s, r, w=(0.35,0.35,0.1,0.2)) -> float:
    return 100.0*(w[0]*k + w[1]*n + w[2]*s + w[3]*r)
