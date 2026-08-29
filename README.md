# Sliding Window

**O(n)**

The working code from the [@ByteAnimates](https://www.facebook.com/ByteAnimates) reel.

```bash
python3 sliding_window.py
python3 main.py
python3 test_sliding_window.py
```

No dependencies. Python 3.9+.

### `sliding_window.py`

```python
def max_sum(a, k):
    s = best = sum(a[:k])
    at = 0
    for i in range(k, len(a)):
        s += a[i] - a[i-k]
        if s > best:
            best, at = s, i-k+1
    return a[at:at+k]
```

### Files

| | |
| --- | --- |
| `main.py` | run this — the demo, with real inputs and the claims asserted |
| `sliding_window.py` | the reel snippet, generated from the episode |
| `test_sliding_window.py` | the properties, checked — they survive a rewrite |

---

The snippet above is generated from the video itself — what you read is byte-for-byte
what was typed on screen. A fix to it belongs in the episode, so open an issue and the
next reel carries it. Everything else here is hand-written and welcome as a pull request.
