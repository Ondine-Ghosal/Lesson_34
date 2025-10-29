def m_s_a(a1, a2):
    i = j = 0
    merged = []

    while i < len(a1) and j < len(a2):
        if a1[i] < a2[j]:
            merged.append(a1[i])
            i += 1
        else:
            merged.append(a2[j])
            j += 1

    merged.extend(a1[i:])
    merged.extend(a2[j:])

    return merged

a1 = [1, 3, 5, 7]
a2 = [2, 4, 6, 8]
print("Merged array:", m_s_a(a1, a2))

