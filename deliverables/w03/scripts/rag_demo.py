#!/usr/bin/env python3
"""W3 · 最小 RAG 检索 demo（纯 numpy 版）。

为什么不是 chromadb + sentence-transformers：
  这台电脑开启了 Windows 应用控制策略（Smart App Control），
  实测会拦截 torch / onnxruntime / chroma-hnswlib 等未签名二进制
  （WinError 4551「应用程序控制策略已阻止此文件」）。
  所以这里用 TF-IDF + SVD(LSA) 做向量化，只用 numpy，零编译依赖，
  但「文本 → 向量 → 存库 → 余弦检索」四步一步不少。

用法：
    python deliverables/w03/scripts/rag_demo.py --build
    python deliverables/w03/scripts/rag_demo.py --query "监管不确定性如何影响银行风险承担？"
    python deliverables/w03/scripts/rag_demo.py            # 交互式
"""

import argparse
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stdin, "reconfigure"):
    sys.stdin.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
W03 = HERE.parent
CORPUS = W03 / "data" / "corpus.json"
DB_DIR = W03 / "rag_db"
DIMS = 100          # SVD 降到 100 维
MIN_DF = 2          # 至少出现在 2 篇里才进词表

STOP = set("""a an the and or of to in on for with by from as at is are was were be been
this that these those we our it its their they them not no but if then than also such can
may might could would should do does did have has had more most less least between among
using used use study paper results show shows find finds based data approach model models
""".split())


def tokenize(text):
    """英文摘要：小写、按非字母数字切分、去停用词、保留长度>2 的词。"""
    return [w for w in re.findall(r"[a-z][a-z\-]{2,}", text.lower()) if w not in STOP]


def build_index():
    docs = json.loads(CORPUS.read_text(encoding="utf-8"))
    if not docs:
        raise SystemExit(f"语料为空：{CORPUS}")

    tokenized = [tokenize(d["text"] + " " + d["title"]) for d in docs]

    # 词表：统计 document frequency
    df = {}
    for toks in tokenized:
        for w in set(toks):
            df[w] = df.get(w, 0) + 1
    vocab = {w: i for i, w in enumerate(sorted(w for w, c in df.items() if c >= MIN_DF))}
    if not vocab:
        raise SystemExit("词表为空，检查语料")

    n_docs, n_words = len(docs), len(vocab)
    counts = np.zeros((n_docs, n_words), dtype=np.float64)
    for i, toks in enumerate(tokenized):
        for w in toks:
            j = vocab.get(w)
            if j is not None:
                counts[i, j] += 1.0

    idf = np.log((1 + n_docs) / (1 + np.array([df[w] for w in vocab]))) + 1.0
    tf = 1.0 + np.log(np.maximum(counts, 1e-12))       # 次线性 tf
    tf[counts == 0] = 0.0
    X = tf * idf                                       # 文档-词矩阵

    # 按行做 L2 归一化后再 SVD
    norms = np.linalg.norm(X, axis=1, keepdims=True)
    Xn = X / np.where(norms == 0, 1, norms)
    k = min(DIMS, min(X.shape))
    U, S, Vt = np.linalg.svd(Xn, full_matrices=False)
    doc_vecs = U[:, :k] * S[:k]
    # 再归一化，余弦相似度 = 点积
    doc_vecs /= np.where(np.linalg.norm(doc_vecs, axis=1, keepdims=True) == 0, 1,
                         np.linalg.norm(doc_vecs, axis=1, keepdims=True))

    DB_DIR.mkdir(parents=True, exist_ok=True)
    np.savez(DB_DIR / "index.npz", doc_vecs=doc_vecs, Vt=Vt[:k], idf=idf)
    (DB_DIR / "vocab.json").write_text(json.dumps(vocab, ensure_ascii=False), encoding="utf-8")
    (DB_DIR / "docs.json").write_text(json.dumps(docs, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"建库完成：{n_docs} 篇 × {n_words} 词 → {k} 维向量，存到 {DB_DIR}")


def load_index():
    if not (DB_DIR / "index.npz").exists():
        raise SystemExit("还没有向量库，先运行：python rag_demo.py --build")
    idx = np.load(DB_DIR / "index.npz")
    vocab = json.loads((DB_DIR / "vocab.json").read_text(encoding="utf-8"))
    docs = json.loads((DB_DIR / "docs.json").read_text(encoding="utf-8"))
    return idx["doc_vecs"], idx["Vt"], idx["idf"], vocab, docs


def encode_query(query, Vt, idf, vocab):
    """把问题投影到同一向量空间。"""
    toks = tokenize(query)
    vec = np.zeros(len(vocab))
    for w in toks:
        j = vocab.get(w)
        if j is not None:
            vec[j] += 1.0
    if vec.sum() == 0:
        return None
    vec = (1.0 + np.log(np.maximum(vec, 1e-12))) * idf
    vec[vec < 0] = 0
    v = vec @ Vt.T
    n = np.linalg.norm(v)
    return v / n if n else None


def search(query, top=3):
    doc_vecs, Vt, idf, vocab, docs = load_index()
    qv = encode_query(query, Vt, idf, vocab)
    print(f"\n语义检索：「{query}」")
    if qv is None:
        print("  查询词都不在词表里（换更学术的表达试试）")
    else:
        sims = doc_vecs @ qv
        order = np.argsort(-sims)[:top]
        for rank, i in enumerate(order, 1):
            d = docs[i]
            print(f"\n  [{rank}] 相似度 {sims[i]:.4f} · {d['year']} · {d['label']}")
            print(f"      {d['title'][:90]}")
            print(f"      {d['authors'][:70]}")
            print(f"      {d['text'][:120]}…")

    low = query.lower()
    hits = [d for d in docs if low in (d["text"] + " " + d["title"]).lower()]
    print(f"\n  字面包含「{query}」：{len(hits)} 条")
    for d in hits[:top]:
        print(f"      - {d['year']} {d['title'][:80]}")
    if not hits:
        print("      （无——整句问题不会原样出现在摘要里，语义检索照样能按概念找到）")


def main():
    ap = argparse.ArgumentParser(description="最小 RAG 检索 demo（numpy 版）")
    ap.add_argument("--build", action="store_true", help="建库")
    ap.add_argument("--query", help="单次检索的问题")
    ap.add_argument("--top", type=int, default=3)
    args = ap.parse_args()

    if args.build:
        build_index()
        if not args.query:
            return

    if args.query:
        search(args.query, args.top)
        return

    print("交互式检索：第一次回车 = 默认问题，之后再回车 = 退出。")
    first = True
    while True:
        hint = "回车=默认问题" if first else "回车=退出"
        q = input(f"检索问题（{hint}）：").strip()
        if not q:
            if first:
                q = "regulatory uncertainty and bank risk taking"
            else:
                break
        first = False
        search(q, args.top)


if __name__ == "__main__":
    main()
