def func(text):
    words = text.split()

    counts = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1

    print("1):", len(counts))

    max_len = max(len(w) for w in counts)
    longest = sorted([w for w in counts if len(w) == max_len])
    print("2):", ", ".join(longest))

    max_count = max(counts.values())
    most_freq = sorted([w for w in counts if counts[w] == max_count])
    print("3):", ", ".join(most_freq))

    min_count = min(counts.values())
    rarest = sorted([w for w in counts if counts[w] == min_count])
    print("4)", ", ".join(rarest))

    result = sorted(counts.items(), key=lambda x: (-x[1], x[0]))
    print("5):")
    for word, cnt in result:
        print(f"{word} — {cnt}")


print(func(input()))