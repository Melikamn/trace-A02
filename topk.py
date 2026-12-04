
def top_k(items, k):
    counts = {}

    # Count items while preserving their first appearance order.
    for item in items:
        counts[item] = counts.get(item, 0) + 1

    result = []
    used = set()

    # Select the most frequent remaining item.
    for _ in range(min(k, len(counts))):
        best_item = None
        best_count = -1

        for item, count in counts.items():
            if item not in used and count > best_count:
                best_item = item
                best_count = count

        if best_item is not None:
            result.append(best_item)
            used.add(best_item)

    return result


if __name__ == "__main__":
    items = ['moon', 'sun', 'moon', 'moon', 'moon', 'star']
    print(top_k(items, 2))

